import glob
import os
import time
import cv2
import numpy as np

# =====================================================================
# KONFIGURASI KALIBRASI
# =====================================================================
PORT_KAMERA = 1
FILENAME_OUTPUT = "kamera.npz"
FOLDER_SAMPEL = "sampel_kalibrasi"

# Jumlah titik sudut DALAM papan catur (kolom, baris)
# Papan catur 10x7 kotak memiliki 9x6 sudut dalam
CHESSBOARD_SIZE = (9, 6)
UKURAN_KOTAK_MM = 25.0
MIN_SAMPEL = 15


def hitung_dan_simpan_kalibrasi(objpoints, imgpoints, ukuran_gambar, frame_contoh=None):
    """Menghitung matriks K & dist, menyimpannya ke kamera.npz, dan menampilkan perbandingan."""
    print("\nSedang menghitung parameter kalibrasi kamera, mohon tunggu...")
    ret_cal, K, dist, rvecs, tvecs = cv2.calibrateCamera(
        objpoints, imgpoints, ukuran_gambar, None, None
    )

    # Hitung rata-rata reprojection error (aman untuk OpenCV 5.1.0)
    total_error = 0.0
    for i in range(len(objpoints)):
        imgpoints2, _ = cv2.projectPoints(objpoints[i], rvecs[i], tvecs[i], K, dist)
        p1 = np.asarray(imgpoints[i], dtype=np.float32).reshape(-1, 2)
        p2 = np.asarray(imgpoints2, dtype=np.float32).reshape(-1, 2)
        error = cv2.norm(p1, p2, cv2.NORM_L2) / len(p2)
        total_error += error
    mean_error = total_error / len(objpoints)

    # Simpan ke kamera.npz
    np.savez(FILENAME_OUTPUT, K=K, dist=dist)
    print("=== KALIBRASI BERHASIL ===")
    print(f"File tersimpan     : {os.path.abspath(FILENAME_OUTPUT)}")
    print(f"RMS Error (OpenCV) : {ret_cal:.4f} piksel")
    print(f"Mean Error         : {mean_error:.4f} piksel (ideal < 0.50)")
    print(f"Matriks Kamera (K) :\n{K}")
    print(f"Koefisien Distorsi :\n{dist}\n")

    if frame_contoh is not None:
        hasil_undist = cv2.undistort(frame_contoh, K, dist)
        perbandingan = np.hstack((frame_contoh, hasil_undist))
        h_p, w_p = perbandingan.shape[:2]
        if w_p > 1280:
            skala = 1280 / w_p
            perbandingan = cv2.resize(perbandingan, (int(w_p * skala), int(h_p * skala)))

        cv2.imshow("Kiri: Asli | Kanan: Hasil Lurus (Tekan tombol apa saja)", perbandingan)
        cv2.waitKey(0)
        cv2.destroyWindow("Kiri: Asli | Kanan: Hasil Lurus (Tekan tombol apa saja)")


def proses_dari_folder(objp, criteria):
    """Membaca semua gambar di FOLDER_SAMPEL dan menghitung ulang kalibrasi."""
    daftar_file = sorted(glob.glob(os.path.join(FOLDER_SAMPEL, "*.png")))
    if len(daftar_file) < 5:
        print(f"Gagal: Hanya ditemukan {len(daftar_file)} gambar di '{FOLDER_SAMPEL}/' (minimal 5).")
        return

    objpoints = []
    imgpoints = []
    ukuran_gambar = None
    frame_terakhir = None

    print(f"Memproses {len(daftar_file)} gambar dari '{FOLDER_SAMPEL}/'...")
    for path in daftar_file:
        img = cv2.imread(path)
        if img is None:
            continue
        if ukuran_gambar is None:
            ukuran_gambar = (img.shape[1], img.shape[0])

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        found, corners = cv2.findChessboardCorners(
            gray,
            CHESSBOARD_SIZE,
            cv2.CALIB_CB_ADAPTIVE_THRESH + cv2.CALIB_CB_FAST_CHECK + cv2.CALIB_CB_NORMALIZE_IMAGE,
        )
        if found:
            corners_halus = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
            objpoints.append(objp)
            imgpoints.append(corners_halus)
            frame_terakhir = img
            print(f"  [OK] {os.path.basename(path)}")
        else:
            print(f"  [SKIP] Sudut tidak terbaca di {os.path.basename(path)}")

    if len(objpoints) >= 5:
        hitung_dan_simpan_kalibrasi(objpoints, imgpoints, ukuran_gambar, frame_terakhir)
    else:
        print("Gagal: Sampel valid kurang dari 5 gambar.")


def main():
    os.makedirs(FOLDER_SAMPEL, exist_ok=True)

    objp = np.zeros((CHESSBOARD_SIZE[0] * CHESSBOARD_SIZE[1], 3), np.float32)
    objp[:, :2] = np.mgrid[0 : CHESSBOARD_SIZE[0], 0 : CHESSBOARD_SIZE[1]].T.reshape(-1, 2)
    objp *= UKURAN_KOTAK_MM

    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)

    print("=== PANDUAN KALIBRASI KAMERA ===")
    print(f"Folder sampel: '{FOLDER_SAMPEL}/'")
    print("Kontrol Keyboard:")
    print("  [SPASI] : Ambil foto sampel & simpan ke folder")
    print("  [C]     : Hitung kalibrasi dari sampel yang baru diambil")
    print("  [R]     : Hitung ulang kalibrasi dari semua foto di folder 'sampel_kalibrasi/'")
    print("  [Q/ESC] : Keluar\n")

    cap = cv2.VideoCapture(PORT_KAMERA)
    if not cap.isOpened():
        print(f"Info: Kamera port {PORT_KAMERA} tidak aktif. Mencoba hitung dari folder sampel...")
        proses_dari_folder(objp, criteria)
        return

    objpoints = []
    imgpoints = []
    ukuran_gambar = None

    while True:
        ret, frame = cap.read()
        if not ret or frame is None:
            continue

        if ukuran_gambar is None:
            ukuran_gambar = (frame.shape[1], frame.shape[0])

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        tampilan = frame.copy()

        found, corners = cv2.findChessboardCorners(
            gray,
            CHESSBOARD_SIZE,
            cv2.CALIB_CB_ADAPTIVE_THRESH + cv2.CALIB_CB_FAST_CHECK + cv2.CALIB_CB_NORMALIZE_IMAGE,
        )

        if found:
            corners_halus = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
            cv2.drawChessboardCorners(tampilan, CHESSBOARD_SIZE, corners_halus, found)
            status_teks = "SIAP! Tekan [SPASI] untuk simpan foto"
            warna_status = (0, 255, 0)
        else:
            status_teks = "Arahkan papan catur hingga terdeteksi"
            warna_status = (0, 0, 255)

        cv2.putText(
            tampilan,
            f"Sampel sesi ini: {len(objpoints)} / {MIN_SAMPEL}",
            (15, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 0),
            2,
        )
        cv2.putText(
            tampilan,
            status_teks,
            (15, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            warna_status,
            2,
        )

        cv2.imshow("Kalibrasi Kamera", tampilan)
        key = cv2.waitKey(1) & 0xFF

        if key == ord("q") or key == 27:
            break

        elif key == ord(" ") and found:
            objpoints.append(objp)
            imgpoints.append(corners_halus)

            # Simpan frame mentah (tanpa garis coretan) ke folder sampel_kalibrasi
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            nama_file = os.path.join(FOLDER_SAMPEL, f"sampel_{len(objpoints):02d}_{timestamp}.png")
            cv2.imwrite(nama_file, frame)
            print(f"[+] Sampel ke-{len(objpoints)} disimpan: {nama_file}")

            # Efek kedip singkat
            cv2.imshow("Kalibrasi Kamera", 255 - tampilan)
            cv2.waitKey(80)

        elif key == ord("c"):
            if len(objpoints) < 5:
                print("Peringatan: Ambil minimal 5 sampel (disarankan 15+) terlebih dahulu!")
                continue
            hitung_dan_simpan_kalibrasi(objpoints, imgpoints, ukuran_gambar, frame)

        elif key == ord("r"):
            proses_dari_folder(objp, criteria)

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
