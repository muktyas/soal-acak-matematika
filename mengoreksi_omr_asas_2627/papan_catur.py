import cv2
import numpy as np

# =====================================================================
# KONFIGURASI PAPAN CATUR KALIBRASI (10x7 KOTAK = 9x6 SUDUT DALAM)
# =====================================================================
JUMLAH_KOLOM_KOTAK = 10  # menghasilkan 9 sudut dalam horizontal
JUMLAH_BARIS_KOTAK = 7   # menghasilkan 6 sudut dalam vertikal
UKURAN_KOTAK_PX = 250    # 250 px per kotak (resolusi tinggi, tajam saat dicetak)
MARGIN_PUTIH_PX = 150    # tepi putih di sekeliling papan agar sudut luar mudah terbaca

NAMA_FILE_OUTPUT = "papan_catur_9x6.png"


def buat_papan_catur():
    lebar_papan = JUMLAH_KOLOM_KOTAK * UKURAN_KOTAK_PX
    tinggi_papan = JUMLAH_BARIS_KOTAK * UKURAN_KOTAK_PX

    # Buat kanvas putih penuh (termasuk margin luar)
    total_w = lebar_papan + 2 * MARGIN_PUTIH_PX
    total_h = tinggi_papan + 2 * MARGIN_PUTIH_PX
    kanvas = np.full((total_h, total_w), 255, dtype=np.uint8)

    # Gambar kotak-kotak hitam berselang-seling
    for baris in range(JUMLAH_BARIS_KOTAK):
        for kolom in range(JUMLAH_KOLOM_KOTAK):
            if (baris + kolom) % 2 == 0:
                x1 = MARGIN_PUTIH_PX + kolom * UKURAN_KOTAK_PX
                y1 = MARGIN_PUTIH_PX + baris * UKURAN_KOTAK_PX
                x2 = x1 + UKURAN_KOTAK_PX
                y2 = y1 + UKURAN_KOTAK_PX
                kanvas[y1:y2, x1:x2] = 0

    cv2.imwrite(NAMA_FILE_OUTPUT, kanvas)
    print(f"Berhasil membuat '{NAMA_FILE_OUTPUT}' ({total_w} x {total_h} piksel).")
    print(f"Spesifikasi: {JUMLAH_KOLOM_KOTAK}x{JUMLAH_BARIS_KOTAK} kotak -> {JUMLAH_KOLOM_KOTAK - 1}x{JUMLAH_BARIS_KOTAK - 1} sudut dalam.")

    # Tampilkan pratinjau ukuran layar
    preview = cv2.resize(kanvas, (800, int(800 * total_h / total_w)))
    cv2.imshow("Pratinjau Papan Catur 9x6", preview)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    buat_papan_catur()
