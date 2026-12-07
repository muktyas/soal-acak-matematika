import csv
import json
import os
import re
import shutil
import time
import cv2
import cv2.aruco as aruco
import numpy as np

# =====================================================================
# KONFIGURASI DEFAULT ASAS
# =====================================================================
JUMLAH_SOAL = 50
OPSI = "ABCDE"
FILENAME_KUNCI = "kunci_kode_12.txt"
FILENAME_SISWA = "kode_siswa.csv"
FILENAME_KALIBRASI = "kamera.npz"
FOLDER_BACKUP_CSV = "backup_csv"
KELAS_DEFAULT = "12DI2"

# Ukuran kanvas hasil perspektif (24 x 37 sel)
w, h = 24, 37
sel = 20
WARP_W = w * sel  # 480
WARP_H = h * sel  # 740

# Batas area crop jawaban dalam satuan sel
Y_SOAL_START, Y_SOAL_END = 6.85, 33.4
X_KOL1_START, X_KOL1_END = 4.7, 9.8
X_KOL2_START, X_KOL2_END = 12.0, 17.1

# Batas area crop Kode Siswa dalam satuan sel
Y_KODE_START, Y_KODE_END = 10.0, 20.5
X_KODE_START, X_KODE_END = 18.4, 21.4

# Koordinat pusat tiap gelembung jawaban
lebar_opsi = (X_KOL1_END - X_KOL1_START) / 5.0
tinggi_baris = (Y_SOAL_END - Y_SOAL_START) / 25.0

KOL1_X = np.linspace(
    (X_KOL1_START + lebar_opsi / 2) * sel,
    (X_KOL1_END - lebar_opsi / 2) * sel,
    5,
)
KOL2_X = np.linspace(
    (X_KOL2_START + lebar_opsi / 2) * sel,
    (X_KOL2_END - lebar_opsi / 2) * sel,
    5,
)
SOAL_Y = np.linspace(
    (Y_SOAL_START + tinggi_baris / 2) * sel,
    (Y_SOAL_END - tinggi_baris / 2) * sel,
    25,
)

# Koordinat pusat gelembung Kode Siswa (3 digit x 10 baris 0..9)
lebar_digit_kode = (X_KODE_END - X_KODE_START) / 3.0
tinggi_baris_kode = (Y_KODE_END - Y_KODE_START) / 10.0

KODE_SISWA_X = np.linspace(
    (X_KODE_START + lebar_digit_kode / 2) * sel,
    (X_KODE_END - lebar_digit_kode / 2) * sel,
    3,
)
KODE_SISWA_Y = np.linspace(
    (Y_KODE_START + tinggi_baris_kode / 2) * sel,
    (Y_KODE_END - tinggi_baris_kode / 2) * sel,
    10,
)

# Radius lingkaran & rasio batas arsiran
SAMPLE_RADIUS = 0.4 * sel
MIN_FILL_RATIO = 0.2


def bersihkan_nama_file(teks: str) -> str:
    """Membersihkan karakter tidak valid agar aman dijadikan nama file/folder."""
    bersih = re.sub(r'[\\/*?:"<>|]', "", teks).strip()
    return re.sub(r"\s+", "_", bersih)


def baca_kunci(filename: str) -> dict[int, list[int]]:
    """Membaca file kunci seperti kunci_kode_12.txt."""
    if not os.path.exists(filename):
        raise FileNotFoundError(
            f"File '{filename}' belum ditemukan. Letakkan di folder yang sama dengan skrip ini."
        )

    with open(filename, "r", encoding="utf-8") as f:
        raw = f.read().strip()

    normalized = raw.strip()
    if not normalized.startswith("{"):
        lines = [ln.strip().rstrip(",") for ln in normalized.splitlines() if ln.strip()]
        normalized = "{" + ", ".join(lines) + "}"

    parsed = json.loads(normalized)
    data_kunci: dict[int, list[int]] = {}
    for k, v in parsed.items():
        kode_int = int(str(k).strip())
        if not isinstance(v, list):
            raise ValueError(f"Kunci untuk kode soal {kode_int} harus berupa list.")
        data_kunci[kode_int] = [int(x) for x in v]

    return data_kunci


def baca_csv(filename: str) -> dict[str, list]:
    db: dict[str, list] = {}
    if not os.path.exists(filename):
        return db

    with open(filename, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for baris in reader:
            kode = (baris.get("KODESISWA") or baris.get("kode") or "").strip()
            if not kode:
                continue
            nama = (baris.get("NAMA") or baris.get("nama") or "").strip()
            kelas = (baris.get("KELAS") or baris.get("kelas") or "").strip()
            nilai_raw = (baris.get("NILAI") or baris.get("nilai") or "").strip()
            try:
                nilai = int(nilai_raw) if nilai_raw else None
            except ValueError:
                nilai = None
            db[kode] = [nama, kelas, nilai]
    return db


def tulis_csv_aman(db: dict[str, list], filename: str) -> bool:
    """Menyimpan CSV secara aman dengan backup ber-timestamp & atomic replace."""
    os.makedirs(FOLDER_BACKUP_CSV, exist_ok=True)
    tmp_file = filename + ".tmp"

    try:
        if os.path.exists(filename):
            shutil.copy2(filename, filename + ".bak")
            ts = time.strftime("%Y%m%d_%H%M%S")
            shutil.copy2(filename, os.path.join(FOLDER_BACKUP_CSV, f"kode_siswa_{ts}.csv"))

        with open(tmp_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["KELAS", "NAMA", "KODESISWA", "NILAI"])
            for kode, values in sorted(db.items()):
                nama, kelas, nilai = values
                writer.writerow([kelas, nama, kode, "" if nilai is None else nilai])
            f.flush()
            os.fsync(f.fileno())

        os.replace(tmp_file, filename)
        return True

    except PermissionError:
        print(f"[ERROR] Gagal menulis '{filename}'! Tutup dulu file CSV jika sedang terbuka.")
        if os.path.exists(tmp_file):
            os.remove(tmp_file)
        return False
    except Exception as e:
        print(f"[ERROR] Terjadi kesalahan saat menyimpan CSV: {e}")
        if os.path.exists(tmp_file):
            os.remove(tmp_file)
        return False


def deteksi_aruco(gb_bgr: np.ndarray):
    """Mendeteksi 4 marker sudut (ID 0..3) dan marker kode soal (ID >= 4)."""
    dict4 = aruco.getPredefinedDictionary(aruco.DICT_4X4_100)
    detector = aruco.ArucoDetector(dict4)
    gray = cv2.cvtColor(gb_bgr, cv2.COLOR_BGR2GRAY)
    pojoks, ids, _ = detector.detectMarkers(gray)

    if ids is None:
        return None, None

    ids_flat = ids.flatten().tolist()
    if not all(i in ids_flat for i in range(4)):
        return None, None

    kode_soal_list = [i for i in ids_flat if i >= 4]
    if not kode_soal_list:
        return None, None

    aruco.drawDetectedMarkers(gb_bgr, pojoks, ids)

    marker = {id_: c[0] for c, id_ in zip(pojoks, ids_flat)}
    titik_asal = np.float32([
        marker[0][0],
        marker[1][1],
        marker[3][3],
        marker[2][2],
    ])

    return int(kode_soal_list[0]), titik_asal


def tegakkan(gb: np.ndarray, titik_asal: np.ndarray, w: int = WARP_W, h: int = WARP_H) -> np.ndarray:
    tujuan = np.float32([
        [0, 0],
        [w, 0],
        [0, h],
        [w, h],
    ])
    M = cv2.getPerspectiveTransform(titik_asal, tujuan)
    return cv2.warpPerspective(gb, M, (w, h))


def gambar_grid(gb: np.ndarray, ukuran_sel: float = sel) -> np.ndarray:
    """Menggambar garis grid satuan sel dan indeks koordinat pada salinan gambar bersih."""
    hasil = gb.copy()
    h_img, w_img = hasil.shape[:2]

    for col in range(int(w_img // ukuran_sel) + 1):
        x = int(round(col * ukuran_sel))
        warna = (0, 255, 0) if col % 5 == 0 else (190, 190, 190)
        tebal = 2 if col % 5 == 0 else 1
        cv2.line(hasil, (x, 0), (x, h_img), warna, tebal)
        cv2.putText(hasil, str(col), (x + 2, 13), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 0, 255), 1)

    for row in range(int(h_img // ukuran_sel) + 1):
        y = int(round(row * ukuran_sel))
        warna = (0, 255, 0) if row % 5 == 0 else (190, 190, 190)
        tebal = 2 if row % 5 == 0 else 1
        cv2.line(hasil, (0, y), (w_img, y), warna, tebal)
        cv2.putText(hasil, str(row), (2, y - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (255, 0, 0), 1)

    return hasil


def deteksi_kode_peserta(gb: np.ndarray, rasio_batas: float = MIN_FILL_RATIO) -> tuple[str, list[list[int]]]:
    """
    Membaca 3 digit kode peserta dari potongan area kode siswa.
    Mengembalikan (string_kode, list_digit_per_kolom) agar visualisasi titik selalu akurat.
    """
    h_total, w_total = gb.shape
    luas_kotak = (h_total / 10.0) * (w_total / 3.0)
    batas = int(luas_kotak * rasio_batas)

    digits = np.array_split(gb, 3, axis=1)
    kode_bersih = ""
    hasil_per_kolom: list[list[int]] = []

    for digit in digits:
        angka = np.array_split(digit, 10, axis=0)
        hitungan = [cv2.countNonZero(a) for a in angka]
        max_px = max(hitungan)

        if max_px >= batas:
            terbaik = int(np.argmax(hitungan))
            kode_bersih += str(terbaik)
            hasil_per_kolom.append([terbaik])
        else:
            kode_bersih += "?"
            hasil_per_kolom.append([])

    return kode_bersih, hasil_per_kolom


def deteksi_jawaban_50(
    gb: np.ndarray,
    kode_soal: int | None,
    data_kunci: dict[int, list[int]],
    rasio_batas: float = MIN_FILL_RATIO,
):
    """Memecah gambar gabungan 50 soal menjadi grid 50x5 dan mencocokkan dengan kunci."""
    h_total, w_total = gb.shape
    luas_kotak = (h_total / 50.0) * (w_total / 5.0)
    batas = int(luas_kotak * rasio_batas)

    soal_soal = np.array_split(gb, 50, axis=0)
    jawaban: list[str] = []
    coretan = []

    for soal in soal_soal:
        abc = np.array_split(soal, 5, axis=1)
        coretan.append([cv2.countNonZero(a) for a in abc])

    for baris_coretan in coretan:
        dipilih = ""
        for idx_opsi in range(5):
            if baris_coretan[idx_opsi] >= batas:
                dipilih += OPSI[idx_opsi]
        jawaban.append(dipilih)

    if kode_soal not in data_kunci:
        return jawaban, "", [], coretan

    current_kunci = data_kunci[kode_soal]
    n_evaluasi = min(JUMLAH_SOAL, len(current_kunci))
    kunci_huruf = [OPSI[i] for i in current_kunci[:n_evaluasi]]

    nilai_list = [
        1 if (len(jawaban[i]) == 1 and jawaban[i] == kunci_huruf[i]) else 0
        for i in range(n_evaluasi)
    ]

    skor = sum(nilai_list)
    nilai_akhir = round((skor / n_evaluasi) * 100) if n_evaluasi > 0 else 0

    yang_salah = [
        (i + 1, kunci_huruf[i])
        for i, val in enumerate(nilai_list)
        if val == 0
    ]

    return jawaban, str(nilai_akhir), yang_salah, coretan


def dapatkan_koordinat_opsi(no_soal: int, huruf_opsi: str) -> tuple[int, int]:
    """Mengembalikan koordinat pusat (x, y) untuk nomor soal (1..50) dan opsi ('A'..'E')."""
    idx_opsi = OPSI.index(huruf_opsi)
    if no_soal <= 25:
        kx = KOL1_X[idx_opsi]
        ky = SOAL_Y[no_soal - 1]
    else:
        kx = KOL2_X[idx_opsi]
        ky = SOAL_Y[no_soal - 26]
    return int(round(kx)), int(round(ky))


def dapatkan_koordinat_kode(idx_kolom: int, angka: int) -> tuple[int, int]:
    """Mengembalikan koordinat pusat (x, y) untuk kolom digit kode siswa (0..2) dan angka (0..9)."""
    kx = KODE_SISWA_X[idx_kolom]
    ky = KODE_SISWA_Y[angka]
    return int(round(kx)), int(round(ky))


def main():
    db_peserta = baca_csv(FILENAME_SISWA)
    data_kunci = baca_kunci(FILENAME_KUNCI)
    print(f"Info: Memuat {len(db_peserta)} data siswa dari '{FILENAME_SISWA}'.")

    use_undistort = os.path.exists(FILENAME_KALIBRASI)
    if use_undistort:
        calib = np.load(FILENAME_KALIBRASI)
        K, dist = calib["K"], calib["dist"]
        print(f"Info: Kalibrasi kamera dimuat dari '{FILENAME_KALIBRASI}'.")
    else:
        K = dist = None
        print(f"Info: '{FILENAME_KALIBRASI}' tidak ditemukan, lanjut tanpa undistort.")

    port = 1
    video = cv2.VideoCapture(port)
    if not video.isOpened():
        print(f"Error: Kamera port {port} tidak dapat dibuka.")
        return

    print("Kontrol: [S] / [SPASI] Simpan hasil & update CSV | [G] Update grid | [Q/ESC] Keluar")
    new_K = None
    sudah_simpan_grid = False

    while True:
        ret, frame = video.read()
        if not ret or frame is None:
            continue

        if use_undistort:
            if new_K is None:
                h_f, w_f = frame.shape[:2]
                new_K, _ = cv2.getOptimalNewCameraMatrix(K, dist, (w_f, h_f), 0, (w_f, h_f))
            gb_undist = cv2.undistort(frame, K, dist, None, new_K)
        else:
            gb_undist = frame.copy()

        gb_deteksi = gb_undist.copy()
        kode_soal, titik_asal = deteksi_aruco(gb_deteksi)

        if titik_asal is not None:
            tegak_gray = tegakkan(
                cv2.cvtColor(gb_undist, cv2.COLOR_BGR2GRAY),
                titik_asal,
                WARP_W,
                WARP_H,
            )
            gb_output = tegakkan(gb_undist, titik_asal, WARP_W, WARP_H)

            gb_output_grid = gambar_grid(gb_output, sel)
            if not sudah_simpan_grid:
                cv2.imwrite("gb_output_grid.png", gb_output_grid)
                print("[+] Tersimpan otomatis: gb_output_grid.png")
                sudah_simpan_grid = True

            th_inv = cv2.adaptiveThreshold(
                tegak_gray,
                255,
                cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY_INV,
                151,
                35,
            )

            # 1. Deteksi kode siswa & gambar titik BIRU di tengah digit terdeteksi
            gb_kode_siswa = th_inv[
                int(Y_KODE_START * sel) : int(Y_KODE_END * sel),
                int(X_KODE_START * sel) : int(X_KODE_END * sel),
            ]
            kode_peserta, digit_kode_terdeteksi = deteksi_kode_peserta(gb_kode_siswa, MIN_FILL_RATIO)

            for idx_kolom, daftar_angka in enumerate(digit_kode_terdeteksi):
                for angka_val in daftar_angka:
                    kx_kode, ky_kode = dapatkan_koordinat_kode(idx_kolom, angka_val)
                    cv2.circle(
                        gb_output,
                        (kx_kode, ky_kode),
                        max(4, int(SAMPLE_RADIUS * 0.45)) + 1,
                        (255, 255, 255),
                        1,
                    )
                    cv2.circle(
                        gb_output,
                        (kx_kode, ky_kode),
                        max(4, int(SAMPLE_RADIUS * 0.45)),
                        (255, 0, 0),  # Biru (BGR)
                        -1,
                    )

            if kode_peserta in db_peserta:
                nama_peserta = db_peserta[kode_peserta][0]
                kelas_peserta = db_peserta[kode_peserta][1] or KELAS_DEFAULT
            else:
                nama_peserta = "NAMA TIDAK DITEMUKAN"
                kelas_peserta = KELAS_DEFAULT

            # 2. Potong area jawaban 1-25 dan 26-50 lalu gabungkan vertikal
            gb_pg_1 = th_inv[
                int(Y_SOAL_START * sel) : int(Y_SOAL_END * sel),
                int(X_KOL1_START * sel) : int(X_KOL1_END * sel),
            ]
            gb_pg_2 = th_inv[
                int(Y_SOAL_START * sel) : int(Y_SOAL_END * sel),
                int(X_KOL2_START * sel) : int(X_KOL2_END * sel),
            ]
            gb_pg = np.vstack((gb_pg_1, gb_pg_2))

            jawaban, nilai_str, yang_salah, _ = deteksi_jawaban_50(
                gb_pg, kode_soal, data_kunci, rasio_batas=MIN_FILL_RATIO
            )

            # 3. Gambar titik KUNING pada jawaban pilihan siswa
            for i in range(min(JUMLAH_SOAL, len(jawaban))):
                no_soal = i + 1
                for huruf_pilih in jawaban[i]:
                    kx_pilih, ky_pilih = dapatkan_koordinat_opsi(no_soal, huruf_pilih)
                    cv2.circle(
                        gb_output,
                        (kx_pilih, ky_pilih),
                        max(4, int(SAMPLE_RADIUS * 0.45)) + 1,
                        (0, 0, 0),
                        1,
                    )
                    cv2.circle(
                        gb_output,
                        (kx_pilih, ky_pilih),
                        max(4, int(SAMPLE_RADIUS * 0.45)),
                        (0, 255, 255),  # Kuning (BGR)
                        -1,
                    )

            # Tampilkan identifikasi peserta
            cv2.putText(
                gb_output,
                f"Kode: {kode_peserta} | {nama_peserta} | {kelas_peserta}",
                (int(3.5 * sel), int(2.5 * sel)),
                cv2.FONT_HERSHEY_COMPLEX,
                0.45,
                (0, 50, 60),
                1,
            )

            if nilai_str != "":
                current_kunci = data_kunci[kode_soal]
                n_evaluasi = min(JUMLAH_SOAL, len(current_kunci))

                for i in range(n_evaluasi):
                    no_soal = i + 1
                    huruf_kunci = OPSI[current_kunci[i]]
                    kx_benar, ky_benar = dapatkan_koordinat_opsi(no_soal, huruf_kunci)
                    cv2.circle(
                        gb_output,
                        (kx_benar, ky_benar),
                        int(SAMPLE_RADIUS),
                        (255, 0, 0),  # Lingkaran BIRU pada jawaban benar
                        2,
                    )

                cv2.putText(
                    gb_output,
                    nilai_str,
                    (int(18.5 * sel), int(5.5 * sel)),
                    cv2.FONT_HERSHEY_COMPLEX,
                    1.2,
                    (255, 0, 0),
                    2,
                )

                # Tampilkan daftar nomor salah dalam 2 baris di bagian bawah
                daftar_salah_no = [no for no, _ in yang_salah]
                jumlah_salah = len(daftar_salah_no)

                baris1_teks = f"Salah ({jumlah_salah}): {daftar_salah_no[:13]}"
                cv2.putText(
                    gb_output,
                    baris1_teks,
                    (int(3.2 * sel), int(34.8 * sel)),
                    cv2.FONT_HERSHEY_COMPLEX,
                    0.38,
                    (0, 0, 255),
                    1,
                )

                if jumlah_salah > 13:
                    sisa_salah = daftar_salah_no[13:30]
                    teks_lanjutan = str(sisa_salah)
                    if jumlah_salah > 30:
                        teks_lanjutan = teks_lanjutan[:-1] + ", ...]"
                    cv2.putText(
                        gb_output,
                        teks_lanjutan,
                        (int(3.2 * sel), int(35.8 * sel)),
                        cv2.FONT_HERSHEY_COMPLEX,
                        0.38,
                        (0, 0, 255),
                        1,
                    )
            else:
                cv2.putText(
                    gb_output,
                    f"Kode soal {kode_soal} tidak ada di {FILENAME_KUNCI}",
                    (int(3.2 * sel), int(35.2 * sel)),
                    cv2.FONT_HERSHEY_COMPLEX,
                    0.45,
                    (0, 0, 255),
                    1,
                )
        else:
            # Placeholder panel kanan saat LJK belum terdeteksi
            gb_output = np.full((WARP_H, WARP_W, 3), 40, dtype=np.uint8)
            cv2.putText(
                gb_output,
                "Arahkan LJK ke Kamera...",
                (65, WARP_H // 2),
                cv2.FONT_HERSHEY_COMPLEX,
                0.75,
                (200, 200, 200),
                1,
            )

        # Gabungkan tampilan kamera (kiri) dan hasil koreksi (kanan) dalam satu jendela
        h_cam, w_cam = gb_deteksi.shape[:2]
        lebar_kiri = int(round(w_cam * (WARP_H / h_cam)))
        gb_kiri = cv2.resize(gb_deteksi, (lebar_kiri, WARP_H))
        tampilan_gabungan = np.hstack((gb_kiri, gb_output))

        cv2.imshow("Koreksi LJK ASAS (Kiri: Kamera | Kanan: Hasil)", tampilan_gabungan)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q") or key == 27:
            break
        elif key == ord("g") and titik_asal is not None:
            cv2.imwrite("gb_output_grid.png", gb_output_grid)
            print("[+] Grid bersih diperbarui: gb_output_grid.png")
        elif key in (ord("s"), ord(" ")) and titik_asal is not None:
            folder_kelas = bersihkan_nama_file(kelas_peserta) or KELAS_DEFAULT
            os.makedirs(folder_kelas, exist_ok=True)

            kode_aman = bersihkan_nama_file(kode_peserta)
            nama_aman = bersihkan_nama_file(nama_peserta)
            nilai_aman = nilai_str if nilai_str != "" else "TANPA_NILAI"
            nama_file_gb = os.path.join(folder_kelas, f"{kode_aman}_{nama_aman}_{nilai_aman}.png")

            cv2.imwrite(nama_file_gb, gb_output)
            print(f"[+] Gambar tersimpan: {nama_file_gb}")

            if kode_peserta in db_peserta and nilai_str != "":
                db_peserta[kode_peserta][2] = int(nilai_str)
                if tulis_csv_aman(db_peserta, FILENAME_SISWA):
                    print(f"[+] CSV diperbarui & di-backup: {kode_peserta} ({nama_peserta}) -> {nilai_str}")
            elif kode_peserta not in db_peserta:
                print(f"[!] Peringatan: Kode '{kode_peserta}' tidak ditemukan di CSV, nilai tidak ditulis ke CSV.")

            cv2.imshow("Koreksi LJK ASAS (Kiri: Kamera | Kanan: Hasil)", 255 - tampilan_gabungan)
            cv2.waitKey(80)

    video.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
