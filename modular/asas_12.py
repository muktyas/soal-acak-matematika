import numpy as np
import sympy as sp
from asas import bangun_ujian, pg_acak, pg_sekitar, tulis

n_siswa = 3
n_soal = 2


def s1():
    a = np.random.randint(1, 10)
    b = np.random.randint(1, 10)
    soal = f'Hasil dari ${a} + {b}$ adalah...'
    pg, kunci = pg_sekitar(a + b)
    tulis(soal, pg, kunci)


def s2():
    x = sp.Symbol('x')
    c = np.random.randint(2, 6)
    f = c * x**2 + 3 * x
    df = sp.diff(f, x)
    soal = f'Turunan pertama dari $f(x) = {sp.latex(f)}$ adalah...'
    pengecoh = [
        f'${sp.latex(c * x + 3)}$',
        f'${sp.latex(2 * c * x)}$',
        f'${sp.latex(c * x**2 + 3)}$',
        f'${sp.latex(2 * c * x - 3)}$',
    ]
    pg, kunci = pg_acak(f'${sp.latex(df)}$', pengecoh)
    tulis(soal, pg, kunci)


if __name__ == '__main__':
    bangun_ujian(
        n_siswa=n_siswa,
        n_soal=n_soal,
        ruang_soal=globals(),
        prefix_output='12',
        mapel='Matematika Lanjut',
        hari_tanggal='Jumat/11 Desember 2026',
        kelas_guru='12 AE 1,2/Indra Bayu M.',
    )
