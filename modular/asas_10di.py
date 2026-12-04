import numpy as np
import sympy as sp
import random
from asas import bangun_ujian, pg_acak, pg_sekitar, tulis

n_siswa = 32
n_soal = 50


for i in range(1, n_soal + 1):
    exec(f'def s{i}(): pass')

x, m = sp.symbols('x m')


def format_hp(r1, r2):
  """Mengurutkan akar dan memformatnya sebagai himpunan penyelesaian LaTeX."""
  a, b = sorted([r1, r2])
  return f'$\\left\\{{{sp.latex(a)},\\; {sp.latex(b)}\\right\\}}$'


# 1. Pemfaktoran (koefisien x^2 = 1) -> x^2 - 9x + 18 = 0
def s1():
  while True:
    r1 = random.choice([i for i in range(-9, 10) if i != 0])
    r2 = random.choice([i for i in range(-9, 10) if i != 0 and i != r1])
    if abs(r1 + r2) <= 12 and abs(r1 * r2) <= 36:
      break

  pers = sp.expand((x - r1) * (x - r2))
  soal = (
      'Tentukan himpunan penyelesaian dari persamaan kuadrat'
      f' ${sp.latex(pers)} = 0$ dengan menggunakan metode'
      ' \\textbf{pemfaktoran}.'
  )

  kunci_str = format_hp(r1, r2)
  distraktor = [
      format_hp(-r1, -r2),
      format_hp(r1, -r2),
      format_hp(-r1, r2),
      format_hp(r1 + 1, r2 - 1),
      format_hp(r1 - 1, r2 + 1),
  ]

  pg_unik = [kunci_str]
  for d in distraktor:
    if d not in pg_unik:
      pg_unik.append(d)
    if len(pg_unik) == 5:
      break

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 2. Pemfaktoran (koefisien x^2 > 1) -> 3x^2 + 10x - 8 = 0
def s2():
  while True:
    a = random.choice([2, 3, 4, 5])
    p = random.choice([i for i in range(-7, 8) if i != 0 and sp.gcd(a, i) == 1])
    q = random.choice([i for i in range(-6, 7) if i != 0])
    r1 = sp.Rational(-p, a)
    r2 = sp.Rational(-q, 1)
    if r1 != r2:
      pers = sp.expand((a * x + p) * (x + q))
      if abs(pers.coeff(x, 1)) <= 18 and abs(pers.subs(x, 0)) <= 24:
        break

  soal = (
      'Tentukan himpunan penyelesaian dari persamaan kuadrat'
      f' ${sp.latex(pers)} = 0$ dengan menggunakan metode'
      ' \\textbf{pemfaktoran}.'
  )

  kunci_str = format_hp(r1, r2)
  distraktor = [
      format_hp(-r1, -r2),
      format_hp(sp.Rational(p, a), r2),
      format_hp(r1, -r2),
      format_hp(sp.Rational(-q, a), -p),
      format_hp(sp.Rational(q, a), p),
  ]

  pg_unik = [kunci_str]
  for d in distraktor:
    if d not in pg_unik:
      pg_unik.append(d)
    if len(pg_unik) == 5:
      break

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 3. Melengkapkan kuadrat sempurna (a = 1, b genap) -> x^2 - 8x + 7 = 0
def s3():
  while True:
    # r1 dan r2 memiliki paritas sama agar b = -(r1+r2) selalu genap
    h = random.choice([i for i in range(-6, 7) if i != 0])
    d = random.choice([1, 2, 3, 4, 5])
    r1, r2 = h - d, h + d
    if r1 != 0 and r2 != 0:
      break

  pers = sp.expand((x - r1) * (x - r2))
  soal = (
      f'Selesaikan persamaan kuadrat ${sp.latex(pers)} = 0$ dengan cara'
      ' \\textbf{melengkapkan kuadrat sempurna}.'
  )

  kunci_str = format_hp(r1, r2)
  distraktor = [
      format_hp(-r1, -r2),
      format_hp(r1, -r2),
      format_hp(-r1, r2),
      format_hp(h - d - 1, h + d + 1),
  ]

  pg_unik = [kunci_str]
  for d_opt in distraktor:
    if d_opt not in pg_unik:
      pg_unik.append(d_opt)
    if len(pg_unik) == 5:
      break

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 4. Melengkapkan kuadrat sempurna (a > 1, habis dibagi a dan b/a genap) -> 2x^2 + 12x - 14 = 0
def s4():
  while True:
    a = random.choice([2, 3, 4])
    h = random.choice([i for i in range(-5, 6) if i != 0])
    d = random.choice([1, 2, 3, 4])
    r1, r2 = h - d, h + d
    if r1 != 0 and r2 != 0:
      pers = sp.expand(a * (x - r1) * (x - r2))
      if abs(pers.subs(x, 0)) <= 45:
        break

  soal = (
      'Gunakan metode \\textbf{melengkapkan kuadrat sempurna} untuk'
      f' menentukan akar-akar dari persamaan ${sp.latex(pers)} = 0$.'
  )

  kunci_str = format_hp(r1, r2)
  distraktor = [
      format_hp(-r1, -r2),
      format_hp(r1, -r2),
      format_hp(-r1, r2),
      format_hp(a * r1, a * r2),
  ]

  pg_unik = [kunci_str]
  for d_opt in distraktor:
    if d_opt not in pg_unik:
      pg_unik.append(d_opt)
    if len(pg_unik) == 5:
      break

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 5. Rumus abc (hasil rasional) -> 2x^2 - 5x - 12 = 0
def s5():
  while True:
    a = random.choice([2, 3, 4, 5])
    p = random.choice([i for i in range(-7, 8) if i != 0 and sp.gcd(a, i) == 1])
    q = random.choice([i for i in range(-6, 7) if i != 0])
    r1 = sp.Rational(-p, a)
    r2 = sp.Rational(-q, 1)
    if r1 != r2:
      pers = sp.expand((a * x + p) * (x + q))
      if abs(pers.coeff(x, 1)) <= 16 and abs(pers.subs(x, 0)) <= 24:
        break

  soal = (
      f'Tentukan akar-akar persamaan kuadrat ${sp.latex(pers)} = 0$ dengan'
      ' menggunakan \\textbf{rumus kuadratik (rumus abc)}.'
  )

  kunci_str = format_hp(r1, r2)
  distraktor = [
      format_hp(-r1, -r2),
      format_hp(sp.Rational(p, a), r2),
      format_hp(r1, -r2),
      format_hp(sp.Rational(-p, 2 * a), sp.Rational(-q, 2)),
  ]

  pg_unik = [kunci_str]
  for d_opt in distraktor:
    if d_opt not in pg_unik:
      pg_unik.append(d_opt)
    if len(pg_unik) == 5:
      break

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 6. Rumus abc (bentuk akar sederhana) -> 3x^2 - 4x - 2 = 0
def s6():
  while True:
    a = random.choice([2, 3, 4, 5])
    b = random.choice([i for i in range(-8, 9) if i != 0])
    c = random.choice([i for i in range(-6, 7) if i != 0])
    D = b**2 - 4 * a * c
    # D positif, bukan kuadrat sempurna, dan masih punya faktor kuadrat atau bersih disederhanakan
    if 8 <= D <= 80 and not sp.sqrt(D).is_integer:
      # Pastikan koefisien tidak punya FPB > 1 agar persamaan primitif
      if sp.gcd(sp.gcd(abs(a), abs(b)), abs(c)) == 1:
        break

  pers = a * x**2 + b * x + c
  soal = (
      'Dengan menggunakan \\textbf{rumus abc}, tentukan nilai $x$ yang'
      f' memenuhi persamaan ${sp.latex(pers)} = 0$ dalam bentuk akar paling'
      ' sederhana.'
  )

  akar_plus = sp.simplify((-b + sp.sqrt(D)) / (2 * a))
  akar_min = sp.simplify((-b - sp.sqrt(D)) / (2 * a))
  kunci_str = f'${sp.latex(akar_min)}$ atau ${sp.latex(akar_plus)}$'

  # Pengecoh umum: lupa minus pada b, penyebut a (bukan 2a), salah tanda di dalam diskriminan
  D_salah = abs(b**2 + 4 * a * c)
  if sp.sqrt(D_salah).is_integer or D_salah == D:
    D_salah = D + 4

  kandidat_pg = [
      kunci_str,
      (
          f'${sp.latex(sp.simplify((b - sp.sqrt(D)) / (2 * a)))}$ atau'
          f' ${sp.latex(sp.simplify((b + sp.sqrt(D)) / (2 * a)))}$'
      ),
      (
          f'${sp.latex(sp.simplify((-b - sp.sqrt(D)) / a))}$ atau'
          f' ${sp.latex(sp.simplify((-b + sp.sqrt(D)) / a))}$'
      ),
      (
          f'${sp.latex(sp.simplify((b - sp.sqrt(D)) / a))}$ atau'
          f' ${sp.latex(sp.simplify((b + sp.sqrt(D)) / a))}$'
      ),
      (
          f'${sp.latex(sp.simplify((-b - sp.sqrt(D_salah)) / (2 * a)))}$ atau'
          f' ${sp.latex(sp.simplify((-b + sp.sqrt(D_salah)) / (2 * a)))}$'
      ),
  ]

  pg_unik = []
  for item in kandidat_pg:
    if item not in pg_unik:
      pg_unik.append(item)

  # Cadangan jika terjadi duplikasi penyederhanaan
  offset = 1
  while len(pg_unik) < 5:
    cadangan = (
        f'${sp.latex(sp.simplify((-b - sp.sqrt(D)) / (2 * a)) - offset)}$ atau'
        f' ${sp.latex(sp.simplify((-b + sp.sqrt(D)) / (2 * a)) + offset)}$'
    )
    if cadangan not in pg_unik:
      pg_unik.append(cadangan)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 7. Diskriminan akar kembar -> x^2 + (m - 2)x + 9 = 0
def s7():
  # Pilih akar kembar r, sehingga persamaan adalah a(x - r)^2 = ax^2 - 2arx + ar^2
  a = random.choice([1, 1, 2])  # Lebih sering a = 1 agar mirip contoh
  r = random.choice([i for i in range(-6, 7) if i != 0])
  k = random.choice([i for i in range(-6, 7) if i != 0])

  # Koefisien tengah b = m + k, harus sama dengan -2*a*r atau +2*a*r
  # Syarat D = 0 -> (m + k)^2 - 4*a*(a*r^2) = 0 -> m + k = +- 2*a*|r|
  target = 2 * a * abs(r)
  m1 = -k - target
  m2 = -k + target
  c = a * (r**2)

  b_expr = sp.latex(m + k)
  pers_str = (
      f'{"" if a == 1 else a}x^2 + ({b_expr})x + {c} = 0'
      if k > 0
      else f'{"" if a == 1 else a}x^2 + ({b_expr})x + {c} = 0'
  )

  soal = (
      f'Tentukan nilai $m$ agar persamaan kuadrat ${pers_str}$ memiliki dua'
      ' akar real yang kembar (sama).'
  )

  kunci_str = f'${m1}$ atau ${m2}$'
  kandidat_pg = [
      kunci_str,
      f'${-m1}$ atau ${-m2}$',
      f'${m1}$ atau ${-m1}$',
      f'${m2}$ atau ${-m2}$',
      f'${m1 - 2}$ atau ${m2 + 2}$',
  ]

  pg_unik = []
  for item in kandidat_pg:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cadangan = f'${m1 + offset}$ atau ${m2 - offset}$'
    if cadangan not in pg_unik:
      pg_unik.append(cadangan)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)




x, t = sp.symbols('x t')


def format_hp_set(vals):
  """Mengurutkan nilai unik dan memformatnya sebagai himpunan LaTeX."""
  urut = sorted(list(set(vals)))
  isi = ',\\; '.join(sp.latex(v) for v in urut)
  return f'$\\left\\{{{isi}\\right\\}}$'


# 8. Sumbu simetri, titik puncak, dan range fungsi kuadrat pada domain terbatas
def s8():
  while True:
    a = random.choice([1, -1])
    xp = random.choice([-3, -2, -1, 1, 2, 3])
    yp = random.choice([-6, -5, -4, -3, -2, 2, 3, 4, 5, 6])
    # Pastikan xp berada di dalam interval [d1, d2] dengan salah satu ujung lebih jauh dari xp
    jarak_kiri = random.choice([1, 2, 3, 4])
    jarak_kanan = random.choice(
        [j for j in [1, 2, 3, 4] if j != jarak_kiri]
    )
    d1 = xp - jarak_kiri
    d2 = xp + jarak_kanan

    f = sp.expand(a * (x - xp) ** 2 + yp)
    y_d1 = int(f.subs(x, d1))
    y_d2 = int(f.subs(x, d2))
    ymin = min(yp, y_d1, y_d2)
    ymax = max(yp, y_d1, y_d2)
    if abs(ymin) <= 25 and abs(ymax) <= 25:
      break

  soal = (
      f'Diketahui fungsi kuadrat $f(x) = {sp.latex(f)}$ dengan daerah asal'
      f' (domain) $D_f = \\{{x \\mid {d1} \\le x \\le {d2},\\; x \\in'
      ' \\mathbb{R}\\}$. Berturut-turut, persamaan sumbu simetri, koordinat'
      ' titik puncak, dan daerah hasil (\\textit{range}) dari fungsi tersebut'
      ' adalah \\dots'
  )

  def fmt_opt(s_sim, px, py, r_min, r_max):
    return (
        f'$x = {s_sim}$, $({px}, {py})$, dan $\\{{y \\mid {r_min} \\le y \\le'
        f' {r_max},\\; y \\in \\mathbb{{R}}\\}}$'
    )

  kunci_str = fmt_opt(xp, xp, yp, ymin, ymax)

  # Variasi kesalahan umum siswa: salah tanda sumbu simetri, range hanya memakai y_d1 dan y_d2 tanpa titik puncak
  y_ujung_min, y_ujung_max = sorted([y_d1, y_d2])
  kandidat = [
      kunci_str,
      fmt_opt(-xp, -xp, yp, ymin, ymax),
      fmt_opt(xp, xp, yp, y_ujung_min, y_ujung_max),
      fmt_opt(xp, xp, -yp, ymin, ymax),
      fmt_opt(-xp, xp, yp, ymin - 1, ymax + 1),
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = fmt_opt(xp, xp, yp, ymin - offset, ymax)
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 9. Nilai maksimum/minimum dan pembuatnya
def s9():
  while True:
    a = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
    xp = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
    yp = random.choice([-9, -7, -5, -3, -1, 1, 3, 5, 7, 9, 11])
    f = sp.expand(a * (x - xp) ** 2 + yp)
    if abs(f.coeff(x, 1)) <= 24 and abs(f.subs(x, 0)) <= 35:
      break

  jenis = 'maksimum' if a < 0 else 'minimum'
  soal = (
      f'Sebuah fungsi kuadrat dirumuskan oleh $f(x) = {sp.latex(f)}$. Nilai'
      f' {jenis} fungsi tersebut beserta pembuat nilai {jenis}nya'
      ' berturut-turut adalah \\dots'
  )

  kunci_str = f'${yp}$ dan $x = {xp}$'
  kandidat = [
      kunci_str,
      f'${xp}$ dan $x = {yp}$',
      f'${yp}$ dan $x = {-xp}$',
      f'${-yp}$ dan $x = {xp}$',
      f'${yp + 2 * abs(a)}$ dan $x = {xp}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 10. Menentukan fungsi kuadrat dari grafik (diketahui 2 titik potong sumbu-X dan titik potong sumbu-Y)
def s10():
  while True:
    x1 = random.choice([-3, -2, -1])
    x2 = random.choice([2, 3, 4])
    a = random.choice([-2, -1, 1, 2])
    y0 = a * (-x1) * (-x2)
    yp = int(a * ((x1 + x2) / 2 - x1) * ((x1 + x2) / 2 - x2))
    if abs(y0) <= 8 and abs(yp) <= 9 and y0 != 0:
      break

  f = sp.expand(a * (x - x1) * (x - x2))
  xmin_g = x1 - 2
  xmax_g = x2 + 2
  ymin_g = min(-2, y0 - 2, yp - 1)
  ymax_g = max(2, y0 + 2, yp + 1)

  # Cari domain kurva agar tidak keluar dari batas vertikal [ymin_g, ymax_g]
  dom_kiri = x1 - 0.55
  dom_kanan = x2 + 0.55

  pos_y0 = 'left' if y0 < 0 else 'above left'
  tikz = (
      '\\begin{center}\n'
      '\\begin{tikzpicture}[scale=0.52]\n'
      f'    \\draw[step=1cm, gray!25, very thin] ({xmin_g},{ymin_g}) grid'
      f' ({xmax_g},{ymax_g});\n'
      f'    \\draw[->, thick] ({xmin_g},0) -- ({xmax_g + 0.3},0) node[right]'
      ' {\\small $X$};\n'
      f'    \\draw[->, thick] (0,{ymin_g}) -- (0,{ymax_g + 0.3}) node[above]'
      ' {\\small $Y$};\n'
      f'    \\draw[very thick, domain={dom_kiri}:{dom_kanan}, samples=100]'
      f' plot (\\x, {{{a}*(\\x - ({x1}))*(\\x - ({x2}))}});\n'
      f'    \\filldraw[black] ({x1},0) circle (3.5pt) node[above left]'
      f' {{\\small $({x1},0)$}};\n'
      f'    \\filldraw[black] ({x2},0) circle (3.5pt) node[above right]'
      f' {{\\small $({x2},0)$}};\n'
      f'    \\filldraw[black] (0,{y0}) circle (3.5pt) node[{pos_y0}]'
      f' {{\\small $(0,{y0})$}};\n'
      '    \\node[below left] at (0,0) {\\small $0$};\n'
      '\\end{tikzpicture}\n'
      '\\end{center}'
  )

  soal = (
      'Perhatikan gambar grafik fungsi kuadrat di bawah ini. Grafik memotong'
      f' sumbu-$X$ di titik $({x1}, 0)$ dan $({x2}, 0)$, serta melalui titik'
      f' $(0, {y0})$. Persamaan fungsi kuadrat tersebut adalah \\dots\n{tikz}'
  )

  kunci_str = f'$f(x) = {sp.latex(f)}$'
  kandidat = [
      kunci_str,
      f'$f(x) = {sp.latex(sp.expand(-a * (x - x1) * (x - x2)))}$',
      f'$f(x) = {sp.latex(sp.expand(a * (x + x1) * (x + x2)))}$',
      f'$f(x) = {sp.latex(sp.expand((x - x1) * (x - x2)))}$',
      f'$f(x) = {sp.latex(sp.expand(-1 * (x - x1) * (x - x2)))}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'$f(x) = {sp.latex(f + offset)}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 11. Menentukan fungsi kuadrat dari grafik (diketahui titik puncak dan titik potong sumbu-Y)
def s11():
  while True:
    xp = random.choice([-3, -2, 2, 3])
    yp = random.choice([-6, -5, -4, 4, 5, 6])
    a = random.choice([-1, 1])
    # Pastikan kurva mengarah ke sumbu-X agar visual proporsional
    if (a < 0 and yp > 0) or (a > 0 and yp < 0):
      y0 = a * (0 - xp) ** 2 + yp
      if abs(y0) <= 6 and y0 != 0:
        break

  f = sp.expand(a * (x - xp) ** 2 + yp)
  xmin_g = min(-2, xp - 3)
  xmax_g = max(2, xp + 3)
  ymin_g = min(-2, yp - 2, y0 - 2)
  ymax_g = max(2, yp + 2, y0 + 2)

  # Batasi domain kurva tepat di dalam kotak grid
  rentang_x = sp.sqrt(abs((ymax_g if a > 0 else ymin_g) - yp))
  r_num = float(rentang_x) - 0.15
  dom_kiri = round(xp - r_num, 2)
  dom_kanan = round(xp + r_num, 2)

  pos_puncak = 'above right' if a < 0 else 'below right'
  pos_y0 = 'left' if xp > 0 else 'right'

  tikz = (
      '\\begin{center}\n'
      '\\begin{tikzpicture}[scale=0.52]\n'
      f'    \\draw[step=1cm, gray!25, very thin] ({xmin_g},{ymin_g}) grid'
      f' ({xmax_g},{ymax_g});\n'
      f'    \\draw[->, thick] ({xmin_g},0) -- ({xmax_g + 0.3},0) node[right]'
      ' {\\small $X$};\n'
      f'    \\draw[->, thick] (0,{ymin_g}) -- (0,{ymax_g + 0.3}) node[above]'
      ' {\\small $Y$};\n'
      f'    \\draw[dashed, gray] ({xp},0) -- ({xp},{yp}) -- (0,{yp});\n'
      f'    \\draw[very thick, domain={dom_kiri}:{dom_kanan}, samples=100]'
      f' plot (\\x, {{{a}*(\\x - ({xp}))^2 + ({yp})}});\n'
      f'    \\filldraw[black] ({xp},{yp}) circle (3.5pt) node[{pos_puncak}]'
      f' {{\\small $({xp},{yp})$}};\n'
      f'    \\filldraw[black] (0,{y0}) circle (3.5pt) node[{pos_y0}]'
      f' {{\\small $(0,{y0})$}};\n'
      '    \\node[below left] at (0,0) {\\small $0$};\n'
      '\\end{tikzpicture}\n'
      '\\end{center}'
  )

  soal = (
      'Perhatikan grafik fungsi kuadrat berikut yang memiliki titik puncak di'
      f' $({xp}, {yp})$ dan memotong sumbu-$Y$ di titik $(0, {y0})$. Rumus'
      f' fungsi kuadratnya adalah \\dots\n{tikz}'
  )

  kunci_str = f'$f(x) = {sp.latex(f)}$'
  kandidat = [
      kunci_str,
      f'$f(x) = {sp.latex(sp.expand(a * (x + xp) ** 2 + yp))}$',
      f'$f(x) = {sp.latex(sp.expand(-a * (x - xp) ** 2 + yp))}$',
      f'$f(x) = {sp.latex(sp.expand(a * (x - xp) ** 2 - yp))}$',
      f'$f(x) = {sp.latex(sp.expand(2 * a * (x - xp) ** 2 + yp))}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 12. Memilih sketsa grafik fungsi kuadrat dari persamaan yang diberikan (opsi berupa TikZ)
def s12():
  while True:
    x1 = random.choice([-3, -2, -1])
    x2 = random.choice([2, 3, 4])
    if (x1 + x2) % 2 == 0:  # Agar titik puncak bulat
      xp = (x1 + x2) // 2
      yp = -(xp - x1) * (x2 - xp)
      y0 = x1 * x2
      if xp != 0 and abs(yp) <= 9 and abs(y0) <= 8:
        break

  f = sp.expand((x - x1) * (x - x2))
  soal = (
      f'Sketsa grafik fungsi kuadrat $f(x) = {sp.latex(f)}$ yang tepat pada'
      ' bidang koordinat Kartesius adalah \\dots'
  )

  def buat_tikz_opsi(a_val, r1_val, r2_val, y_int, px_val, py_val):
    dom_l = r1_val - 0.5
    dom_r = r2_val + 0.5
    pos_p = 'below' if a_val > 0 else 'above'
    pos_y = 'left' if y_int < 0 else 'above left'
    return (
        '\\begin{tikzpicture}[scale=0.35, baseline=(current bounding'
        ' box.center)]\n'
        '    \\draw[step=1cm, gray!25, very thin] (-4.5,-10) grid (5.5,10);\n'
        '    \\draw[->, thick] (-4.5,0) -- (5.8,0) node[right] {\\tiny $X$};\n'
        '    \\draw[->, thick] (0,-10) -- (0,10.3) node[above] {\\tiny $Y$};\n'
        f'    \\draw[very thick, domain={dom_l}:{dom_r}, samples=80] plot'
        f' (\\x, {{{a_val}*(\\x - ({r1_val}))*(\\x - ({r2_val}))}});\n'
        f'    \\filldraw[black] ({r1_val},0) circle (3pt) node[above left]'
        f' {{\\tiny $({r1_val},0)$}};\n'
        f'    \\filldraw[black] ({r2_val},0) circle (3pt) node[above right]'
        f' {{\\tiny $({r2_val},0)$}};\n'
        f'    \\filldraw[black] (0,{y_int}) circle (3pt) node[{pos_y}]'
        f' {{\\tiny $(0,{y_int})$}};\n'
        f'    \\filldraw[black] ({px_val},{py_val}) circle (3pt) node[{pos_p}]'
        f' {{\\tiny $({px_val},{py_val})$}};\n'
        '\\end{tikzpicture}'
    )

  kunci_str = buat_tikz_opsi(1, x1, x2, y0, xp, yp)
  # Pengecoh: salah tanda akar (-x2, -x1), terbuka ke bawah, salah y-intercept, atau salah koordinat puncak
  opsi_2 = buat_tikz_opsi(1, -x2, -x1, y0, -xp, yp)
  opsi_3 = buat_tikz_opsi(-1, x1, x2, -y0, xp, -yp)
  opsi_4 = buat_tikz_opsi(1, x1, x2, y0 + 2, xp, yp + 2)
  opsi_5 = buat_tikz_opsi(-1, -x2, -x1, -y0, -xp, -yp)

  pg_unik = [kunci_str, opsi_2, opsi_3, opsi_4, opsi_5]
  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 13. Persamaan fungsi kuadrat melalui 2 titik potong sumbu-X dan 1 titik sembarang
def s13():
  while True:
    x1 = random.choice([-4, -3, -2, -1])
    x2 = random.choice([1, 2, 3, 4, 5])
    if x1 + x2 != 0:
      a = random.choice([-3, -2, 2, 3])
      x3 = random.choice([i for i in range(-2, 4) if i != x1 and i != x2])
      y3 = a * (x3 - x1) * (x3 - x2)
      if abs(y3) <= 24:
        break

  f = sp.expand(a * (x - x1) * (x - x2))
  soal = (
      'Persamaan fungsi kuadrat yang grafiknya memotong sumbu-$X$ di titik'
      f' $({x1}, 0)$ dan $({x2}, 0)$ serta melalui titik $({x3}, {y3})$ adalah'
      ' \\dots'
  )

  kunci_str = f'$f(x) = {sp.latex(f)}$'
  kandidat = [
      kunci_str,
      f'$f(x) = {sp.latex(sp.expand(-a * (x - x1) * (x - x2)))}$',
      f'$f(x) = {sp.latex(sp.expand(a * (x + x1) * (x + x2)))}$',
      f'$f(x) = {sp.latex(sp.expand((x - x1) * (x - x2)))}$',
      f'$f(x) = {sp.latex(sp.expand(-1 * (x - x1) * (x - x2)))}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'$f(x) = {sp.latex(f + offset)}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 14. Persamaan fungsi kuadrat diketahui titik puncak dan 1 titik sembarang
def s14():
  while True:
    xp = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
    yp = random.choice([-6, -5, -4, -3, -2, 2, 3, 4, 5, 6])
    a = random.choice([-3, -2, 2, 3])
    dx = random.choice([-2, -1, 1, 2])
    x1 = xp + dx
    y1 = a * (dx**2) + yp
    if abs(y1) <= 25:
      break

  f = sp.expand(a * (x - xp) ** 2 + yp)
  soal = (
      f'Suatu parabola memiliki titik balik (titik puncak) di $({xp}, {yp})$'
      f' dan melalui titik $({x1}, {y1})$. Persamaan fungsi kuadrat dari'
      ' parabola tersebut dalam bentuk umum $f(x) = ax^2 + bx + c$ adalah'
      ' \\dots'
  )

  kunci_str = f'$f(x) = {sp.latex(f)}$'
  kandidat = [
      kunci_str,
      f'$f(x) = {sp.latex(sp.expand(a * (x + xp) ** 2 + yp))}$',
      f'$f(x) = {sp.latex(sp.expand(-a * (x - xp) ** 2 + yp))}$',
      f'$f(x) = {sp.latex(sp.expand(a * (x - xp) ** 2 - yp))}$',
      f'$f(x) = {sp.latex(sp.expand((x - xp) ** 2 + yp))}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 15. Operasi simetri akar (x1^2 + x2^2 dan 1/x1 + 1/x2)
def s15():
  while True:
    a = random.choice([1, 2, 3])
    b = random.choice([i for i in range(-8, 9) if i != 0])
    c = random.choice([i for i in range(-6, 7) if i != 0])
    # Pastikan akar-akarnya real (D > 0) dan bukan kuadrat sempurna agar tidak langsung difaktorkan
    D = b**2 - 4 * a * c
    if D > 0 and not sp.sqrt(D).is_integer:
      if sp.gcd(sp.gcd(abs(a), abs(b)), abs(c)) == 1:
        break

  pers = a * x**2 + b * x + c
  jumlah = sp.Rational(-b, a)
  kali = sp.Rational(c, a)

  kuadrat_jumlah = sp.simplify(jumlah**2 - 2 * kali)
  jumlah_kebalikan = sp.simplify(jumlah / kali)

  soal = (
      'Jika $x_1$ dan $x_2$ adalah akar-akar dari persamaan kuadrat'
      f' ${sp.latex(pers)} = 0$, maka nilai dari $x_1^2 + x_2^2$ dan'
      ' $\\dfrac{1}{x_1} + \\dfrac{1}{x_2}$ berturut-turut adalah \\dots'
  )

  kunci_str = f'${sp.latex(kuadrat_jumlah)}$ dan ${sp.latex(jumlah_kebalikan)}$'
  kandidat = [
      kunci_str,
      (
          f'${sp.latex(sp.simplify(jumlah**2 + 2 * kali))}$ dan'
          f' ${sp.latex(jumlah_kebalikan)}$'
      ),
      f'${sp.latex(kuadrat_jumlah)}$ dan ${sp.latex(-jumlah_kebalikan)}$',
      (
          f'${sp.latex(sp.simplify(jumlah**2))}$ dan'
          f' ${sp.latex(sp.simplify(1 / kali))}$'
      ),
      (
          f'${sp.latex(sp.simplify((-jumlah) ** 2 - 2 * kali))}$ dan'
          f' ${sp.latex(sp.simplify(kali / jumlah))}$'
      ),
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = (
        f'${sp.latex(kuadrat_jumlah + offset)}$ dan'
        f' ${sp.latex(jumlah_kebalikan)}$'
    )
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 16. Operasi simetri akar tingkat lanjut: (alpha - beta)^2 dan alpha^3 + beta^3
def s16():
  while True:
    b = random.choice([i for i in range(-6, 7) if i != 0])
    c = random.choice([i for i in range(-5, 6) if i != 0])
    D = b**2 - 4 * c
    if D > 0 and not sp.sqrt(D).is_integer:
      break

  pers = x**2 + b * x + c
  jumlah = -b
  kali = c

  selisih_kuadrat = jumlah**2 - 4 * kali
  jumlah_pangkat_tiga = jumlah**3 - 3 * kali * jumlah

  soal = (
      'Diketahui $\\alpha$ dan $\\beta$ adalah akar-akar persamaan kuadrat'
      f' ${sp.latex(pers)} = 0$. Nilai dari $(\\alpha - \\beta)^2$ dan'
      ' $\\alpha^3 + \\beta^3$ berturut-turut adalah \\dots'
  )

  kunci_str = f'${selisih_kuadrat}$ dan ${jumlah_pangkat_tiga}$'
  kandidat = [
      kunci_str,
      f'${jumlah**2 - 2 * kali}$ dan ${jumlah**3 + 3 * kali * jumlah}$',
      f'${selisih_kuadrat}$ dan ${jumlah**3 + 3 * kali * jumlah}$',
      f'${jumlah**2 + 4 * kali}$ dan ${jumlah_pangkat_tiga}$',
      f'${selisih_kuadrat}$ dan ${-jumlah_pangkat_tiga}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 2
  while len(pg_unik) < 5:
    cad = f'${selisih_kuadrat + offset}$ dan ${jumlah_pangkat_tiga}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 2

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 17. Menyusun persamaan kuadrat baru dengan akar (x1 + k) dan (x2 + k)
def s17():
  while True:
    b = random.choice([i for i in range(-7, 8) if i != 0])
    c = random.choice([i for i in range(-6, 9) if i != 0])
    k = random.choice([-4, -3, -2, 2, 3, 4])
    if b != k and c != 0:
      break

  pers_awal = x**2 + b * x + c
  # Invers substitusi: akar baru y = x + k -> x = y - k
  pers_baru = sp.expand((x - k) ** 2 + b * (x - k) + c)
  pers_salah_tanda = sp.expand((x + k) ** 2 + b * (x + k) + c)

  tanda_k = f'+ {k}' if k > 0 else f'- {abs(k)}'
  soal = (
      f'Persamaan kuadrat ${sp.latex(pers_awal)} = 0$ memiliki akar-akar $x_1$'
      ' dan $x_2$. Persamaan kuadrat baru yang akar-akarnya adalah $(x_1'
      f' {tanda_k})$ dan $(x_2 {tanda_k})$ adalah \\dots'
  )

  kunci_str = f'${sp.latex(pers_baru)} = 0$'
  kandidat = [
      kunci_str,
      f'${sp.latex(pers_salah_tanda)} = 0$',
      f'${sp.latex(x**2 + (b - k) * x + (c + k))} = 0$',
      f'${sp.latex(x**2 + (b + k) * x + (c - k))} = 0$',
      f'${sp.latex(sp.expand((x - k) ** 2 - b * (x - k) + c))} = 0$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 18. Menyusun persamaan kuadrat baru dengan akar k*p dan k*q
def s18():
  while True:
    a = random.choice([2, 3])
    b = random.choice([i for i in range(-7, 8) if i != 0])
    c = random.choice([i for i in range(-6, 7) if i != 0])
    k = random.choice([-3, -2, 2, 3])
    if sp.gcd(sp.gcd(abs(a), abs(b)), abs(c)) == 1:
      break

  pers_awal = a * x**2 + b * x + c
  # y = k*x -> x = y/k -> kalikan k^2: a*y^2 + k*b*y + k^2*c = 0, lalu sederhanakan FPB
  fpb = sp.gcd(sp.gcd(abs(a), abs(k * b)), abs((k**2) * c))
  a_b = a // fpb
  b_b = (k * b) // fpb
  c_b = ((k**2) * c) // fpb
  pers_baru = a_b * x**2 + b_b * x + c_b

  soal = (
      'Diketahui $p$ dan $q$ adalah akar-akar persamaan kuadrat'
      f' ${sp.latex(pers_awal)} = 0$. Persamaan kuadrat baru yang'
      f' akar-akarnya adalah ${k}p$ dan ${k}q$ adalah \\dots'
  )

  kunci_str = f'${sp.latex(pers_baru)} = 0$'
  kandidat = [
      kunci_str,
      f'${sp.latex(a * x**2 + k * b * x + k * c)} = 0$',
      f'${sp.latex(a * x**2 - k * b * x + (k**2) * c)} = 0$',
      f'${sp.latex((k**2) * a * x**2 + k * b * x + c)} = 0$',
      f'${sp.latex(a_b * x**2 + b_b * x - c_b)} = 0$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${sp.latex(pers_baru + offset)} = 0$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 19. Menyusun persamaan kuadrat baru dengan akar berkebalikan (1/x1 dan 1/x2)
def s19():
  while True:
    a = random.choice([1, 2, 3, 4])
    b = random.choice([i for i in range(-8, 9) if i != 0])
    c = random.choice([i for i in range(-7, 8) if i != 0 and abs(i) != a])
    if sp.gcd(sp.gcd(abs(a), abs(b)), abs(c)) == 1:
      break

  pers_awal = a * x**2 + b * x + c
  # Invers akar: c*x^2 + b*x + a = 0 (pastikan koefisien utama positif)
  if c < 0:
    pers_baru = -c * x**2 - b * x - a
    pers_salah_b = -c * x**2 + b * x - a
  else:
    pers_baru = c * x**2 + b * x + a
    pers_salah_b = c * x**2 - b * x + a

  soal = (
      'Jika $x_1$ dan $x_2$ merupakan akar-akar dari'
      f' ${sp.latex(pers_awal)} = 0$, maka persamaan kuadrat baru yang'
      ' akar-akarnya adalah $\\dfrac{1}{x_1}$ dan $\\dfrac{1}{x_2}$ adalah'
      ' \\dots'
  )

  kunci_str = f'${sp.latex(pers_baru)} = 0$'
  kandidat = [
      kunci_str,
      f'${sp.latex(pers_salah_b)} = 0$',
      f'${sp.latex(abs(c) * x**2 + b * x - a)} = 0$',
      f'${sp.latex(a * x**2 - b * x + c)} = 0$',
      f'${sp.latex(abs(b) * x**2 + c * x + a)} = 0$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# ~ # 20. Aplikasi dalam Trigonometri (persamaan kuadrat dalam sin x atau cos x)
# ~ def s20():
  # ~ fungsi_trig = random.choice(['sin', 'cos'])
  # ~ # Gunakan nilai istimewa untuk sin/cos: -1, -1/2, 0, 1/2, 1 (serta nilai luar [-1, 1] sebagai akar TM)
  # ~ nilai_istimewa = [
      # ~ sp.Rational(-1, 1),
      # ~ sp.Rational(-1, 2),
      # ~ sp.Rational(0, 1),
      # ~ sp.Rational(1, 2),
      # ~ sp.Rational(1, 1),
  # ~ ]
  # ~ nilai_luar = [
      # ~ sp.Rational(-2, 1),
      # ~ sp.Rational(2, 1),
      # ~ sp.Rational(3, 2),
      # ~ sp.Rational(3, 1),
  # ~ ]

  # ~ if random.choice([True, False]):
    # ~ # Kasus 1: Kedua akar memenuhi [-1, 1], misal sin x = 1/2 dan sin x = 1
    # ~ r1, r2 = random.sample(nilai_istimewa, 2)
  # ~ else:
    # ~ # Kasus 2: Satu akar memenuhi [-1, 1], satu akar tidak memenuhi (TM)
    # ~ r1 = random.choice(nilai_istimewa)
    # ~ r2 = random.choice(nilai_luar)

  # ~ # Susun polinomial berkoefisien bulat
  # ~ u = sp.Symbol('u')
  # ~ poly = sp.expand((u - r1) * (u - r2))
  # ~ penyebut_lcm = sp.lcm([sp.fraction(coeff)[1] for coeff in poly.as_poly(u).all_coeffs()])
  # ~ poly_bulat = sp.expand(poly * penyebut_lcm)
  # ~ if poly_bulat.coeff(u, 2) < 0:
    # ~ poly_bulat = -poly_bulat

  # ~ a_c = int(poly_bulat.coeff(u, 2))
  # ~ b_c = int(poly_bulat.coeff(u, 1))
  # ~ c_c = int(poly_bulat.subs(u, 0))

  # ~ def fmt_trig_pers(a_v, b_v, c_v, fn):
    # ~ s = f'{"" if a_v == 1 else a_v}\\{fn}^2 x'
    # ~ if b_v != 0:
      # ~ tanda_b = '+' if b_v > 0 else '-'
      # ~ koef_b = '' if abs(b_v) == 1 else str(abs(b_v))
      # ~ s += f' {tanda_b} {koef_b}\\{fn} x'
    # ~ if c_v != 0:
      # ~ tanda_c = '+' if c_v > 0 else '-'
      # ~ s += f' {tanda_c} {abs(c_v)}'
    # ~ return s + ' = 0'

  # ~ # Cari sudut dalam [0, 360] derajat
  # ~ sudut_map_sin = {
      # ~ sp.Rational(-1, 1): [270],
      # ~ sp.Rational(-1, 2): [210, 330],
      # ~ sp.Rational(0, 1): [0, 180, 360],
      # ~ sp.Rational(1, 2): [30, 150],
      # ~ sp.Rational(1, 1): [90],
  # ~ }
  # ~ sudut_map_cos = {
      # ~ sp.Rational(-1, 1): [180],
      # ~ sp.Rational(-1, 2): [120, 240],
      # ~ sp.Rational(0, 1): [90, 270],
      # ~ sp.Rational(1, 2): [60, 300],
      # ~ sp.Rational(1, 1): [0, 360],
  # ~ }
  # ~ peta = sudut_map_sin if fungsi_trig == 'sin' else sudut_map_cos

  # ~ solusi_sudut = set()
  # ~ for r in [r1, r2]:
    # ~ if r in peta:
      # ~ solusi_sudut.update(peta[r])
  # ~ solusi_urut = sorted(list(solusi_sudut))

  # ~ def fmt_deg(lst):
    # ~ isi = ',\\; '.join(f'{d}^\\circ' for d in sorted(list(set(lst))))
    # ~ return f'$\\left\\{{{isi}\\right\\}}$'

  # ~ soal = (
      # ~ '\\textit{(Aplikasi dalam Trigonometri)} Himpunan penyelesaian dari'
      # ~ f' persamaan trigonometri ${fmt_trig_pers(a_c, b_c, c_c, fungsi_trig)}$'
      # ~ ' untuk interval $0^\\circ \\le x \\le 360^\\circ$ adalah \\dots'
  # ~ )

  # ~ kunci_str = fmt_deg(solusi_urut)
  # ~ kandidat = [
      # ~ kunci_str,
      # ~ fmt_deg([360 - d for d in solusi_urut if d != 0]),
      # ~ fmt_deg([d for d in [30, 60, 90, 120, 150] if d not in solusi_urut][:len(solusi_urut)]),
      # ~ fmt_deg(solusi_urut + [180]),
      # ~ fmt_deg(solusi_urut[:-1] if len(solusi_urut) > 1 else [45, 135]),
  # ~ ]

  # ~ pg_unik = []
  # ~ for item in kandidat:
    # ~ if item not in pg_unik:
      # ~ pg_unik.append(item)

  # ~ random.shuffle(pg_unik)
  # ~ kunci = pg_unik.index(kunci_str)
  # ~ tulis(soal, pg_unik, kunci)


# 20. Aplikasi dalam Eksponen: a^(2x) - B * a^x + C = 0
def s20():
  basis = random.choice([2, 3])
  p1, p2 = sorted(random.sample([0, 1, 2, 3], 2))
  u1 = basis**p1
  u2 = basis**p2
  B = u1 + u2
  C = u1 * u2

  soal = (
      '\\textit{(Aplikasi dalam Eksponen)} Nilai $x$ yang memenuhi persamaan'
      f' eksponensial ${basis}^{{2x}} - {B} \\cdot {basis}^x + {C} = 0$ adalah'
      ' \\dots'
  )

  kunci_str = f'${p1}$ atau ${p2}$'
  kandidat = [
      kunci_str,
      f'${u1}$ atau ${u2}$',
      f'${-p1}$ atau ${-p2}$',
      f'${p1 + 1}$ atau ${p2 + 1}$',
      f'${p1}$ atau ${u2}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 21. Aplikasi dalam Logaritma: (a log x)^2 - B * (a log x) + C = 0
def s21():
  basis = random.choice([2, 3])
  p1, p2 = sorted(random.sample([1, 2, 3], 2))
  B = p1 + p2
  C = p1 * p2
  x1 = basis**p1
  x2 = basis**p2

  soal = (
      '\\textit{(Aplikasi dalam Logaritma)} Himpunan penyelesaian dari'
      f' persamaan logaritma $\\left({{}}^{{{basis}}}\\log x\\right)^2 - {B}'
      f' \\cdot {{}}^{{{basis}}}\\log x + {C} = 0$ adalah \\dots'
  )

  kunci_str = format_hp_set([x1, x2])
  kandidat = [
      kunci_str,
      format_hp_set([p1, p2]),
      format_hp_set([basis * p1, basis * p2]),
      format_hp_set([x1, p2]),
      format_hp_set([sp.Rational(1, x1), sp.Rational(1, x2)]),
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 22. Aplikasi Sehari-hari: Gerak vertikal peluru h(t) = v0*t - a*t^2
def s22():
  a = random.choice([5, 5, 4])  # Umumnya g/2 = 5 m/s^2
  t_puncak = random.choice([3, 4, 5, 6, 7])
  v0 = 2 * a * t_puncak
  h_maks = a * (t_puncak**2)
  t_tanah = 2 * t_puncak

  soal = (
      '\\textit{(Aplikasi Sehari-hari)} Sebuah peluru ditembakkan vertikal ke'
      ' atas. Tinggi peluru $h$ (dalam meter) setelah $t$ detik dirumuskan oleh'
      f' $h(t) = {v0}t - {a}t^2$. Tinggi maksimum yang dapat dicapai peluru dan'
      ' waktu yang dibutuhkan peluru untuk kembali menyentuh tanah'
      ' berturut-turut adalah \\dots'
  )

  kunci_str = f'${h_maks}\\text{{ meter}}$ dan ${t_tanah}\\text{{ detik}}$'
  kandidat = [
      kunci_str,
      f'${h_maks}\\text{{ meter}}$ dan ${t_puncak}\\text{{ detik}}$',
      f'${v0 * t_tanah}\\text{{ meter}}$ dan ${t_tanah}\\text{{ detik}}$',
      f'${h_maks // 2}\\text{{ meter}}$ dan ${t_tanah}\\text{{ detik}}$',
      f'${h_maks}\\text{{ meter}}$ dan ${t_tanah + 2}\\text{{ detik}}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 23. Aplikasi Sehari-hari: Luas maksimum kebun di tepi sungai (3 sisi berpagar)
def s23():
  # Misal lebar = x (2 sisi), panjang sejajar sungai = L - 2x.
  # Maksimum saat 2x = L/2 -> x = L/4, panjang = L/2, Luas maks = L^2 / 8.
  # Pilih L kelipatan 4 agar hasil selalu bilangan bulat bersih.
  lebar_opt = random.choice([8, 10, 12, 14, 15, 16, 18, 20])
  L = 4 * lebar_opt
  panjang_opt = 2 * lebar_opt
  luas_maks = lebar_opt * panjang_opt

  soal = (
      '\\textit{(Aplikasi Sehari-hari)} Pak Budi memiliki kawat berduri'
      f' sepanjang ${L}\\text{{ meter}}$ yang akan digunakan untuk memagari'
      ' kebun berbentuk persegi panjang di tepi sungai, sehingga sisi yang'
      ' berbatasan langsung dengan sungai tidak memerlukan kawat. Luas'
      ' maksimum kebun yang dapat dipagari oleh Pak Budi adalah \\dots'
  )

  # Pengecoh umum: siswa menganggap 4 sisi berpagar (L/4)^2, atau keliru membagi 3 sisi (L/3)^2
  luas_4_sisi = (L // 4) ** 2
  luas_salah_bagi = lebar_opt * (L - lebar_opt)

  kunci_str = f'${luas_maks}\\text{{ m}}^2$'
  kandidat = [
      kunci_str,
      f'${luas_4_sisi}\\text{{ m}}^2$',
      f'${luas_salah_bagi}\\text{{ m}}^2$',
      f'${luas_maks + 20}\\text{{ m}}^2$',
      f'${luas_maks - 20}\\text{{ m}}^2$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)



# 24. Empat suku pertama dari penjabaran (a + b*x)^n dalam pangkat x yang naik
def s24():
  a = random.choice([1, 1, 2])
  b = random.choice([-3, -2, 2, 3])
  n = random.choice([5, 6, 7])

  # Hitung 4 koefisien pertama: c_0, c_1, c_2, c_3
  coeffs = [int(sp.binomial(n, k) * (a ** (n - k)) * (b**k)) for k in range(4)]

  def fmt_poly_naik(c_list):
    parts = []
    for k, val in enumerate(c_list):
      if val == 0:
        continue
      var_str = '' if k == 0 else ('x' if k == 1 else f'x^{k}')
      abs_v = abs(val)
      coeff_str = (
          str(abs_v) if (k == 0 or abs_v != 1) else ''
      )
      if k == 0:
        parts.append(f'{val}')
      else:
        tanda = '+' if val > 0 else '-'
        parts.append(f'{tanda} {coeff_str}{var_str}')
    return f'${" ".join(parts)}$'

  b_tanda = f'+ {b}x' if b > 0 else f'- {abs(b)}x'
  soal = (
      f'Empat suku pertama dari penjabaran $({a} {b_tanda})^{n}$ dalam pangkat'
      ' $x$ yang naik adalah \\dots'
  )

  kunci_str = fmt_poly_naik(coeffs)
  # Pengecoh: salah tanda selang-seling, lupa memangkatkan b, lupa koefisien binomial, atau salah pangkat a
  c_salah_tanda = [coeffs[0], -coeffs[1], coeffs[2], -coeffs[3]]
  c_lupa_pangkat_b = [
      int(sp.binomial(n, k) * (a ** (n - k)) * (b if k > 0 else 1))
      for k in range(4)
  ]
  c_lupa_kombinasi = [int((a ** (n - k)) * (b**k)) for k in range(4)]
  c_geser_pangkat = [
      coeffs[0],
      coeffs[1],
      coeffs[2] // 2 if coeffs[2] % 2 == 0 else coeffs[2] + b,
      coeffs[3],
  ]

  kandidat = [
      kunci_str,
      fmt_poly_naik(c_salah_tanda),
      fmt_poly_naik(c_lupa_pangkat_b),
      fmt_poly_naik(c_lupa_kombinasi),
      fmt_poly_naik(c_geser_pangkat),
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = fmt_poly_naik([coeffs[0], coeffs[1], coeffs[2], coeffs[3] + offset * b])
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 25. Suku konstan pada penjabaran (x^p + c / x^q)^n
def s25():
  # Pilih p dan q sehingga n = k*(p + q) dengan r = k*p bulat dan angka tidak terlalu besar
  konfigurasi = [
      (2, 1, 6, 4),   # (x^2 +- c/x)^6 -> r = 4, C(6,4) = 15
      (2, 1, 9, 6),   # (x^2 +- c/x)^9 -> r = 6, C(9,6) = 84
      (1, 2, 6, 2),   # (x +- c/x^2)^6 -> r = 2, C(6,2) = 15
      (1, 2, 9, 3),   # (x +- c/x^2)^9 -> r = 3, C(9,3) = 84
      (3, 1, 8, 6),   # (x^3 +- c/x)^8 -> r = 6, C(8,6) = 28
      (1, 3, 8, 2),   # (x +- c/x^3)^8 -> r = 2, C(8,2) = 28
  ]
  p, q, n, r = random.choice(konfigurasi)
  # Batasi |c| = 1 atau 2 (khususnya |c| = 1 jika r >= 5 agar hasil < 1000)
  c = random.choice([-1, 1]) if r >= 4 else random.choice([-2, -1, 1, 2])

  konstanta = int(sp.binomial(n, r) * (c**r))
  suku1 = 'x' if p == 1 else f'x^{p}'
  penyebut = 'x' if q == 1 else f'x^{q}'
  tanda_c = '+' if c > 0 else '-'
  suku2 = f'\\dfrac{{{abs(c)}}}{{{penyebut}}}'

  soal = (
      f'Pada penjabaran $\\left({suku1} {tanda_c} {suku2}\\right)^{{{n}}}$,'
      ' suku yang tidak mengandung variabel $x$ (suku konstan) adalah \\dots'
  )

  # Pengecoh: salah tanda (-konstanta), indeks r tertukar (n - r), atau hanya C(n, r)
  salah_r = n - r
  konstanta_salah_r = int(sp.binomial(n, salah_r) * (c**salah_r))
  kombinasi_saja = int(sp.binomial(n, r))

  kunci_str = f'${konstanta}$'
  kandidat = [
      kunci_str,
      f'${-konstanta}$',
      f'${konstanta_salah_r}$',
      f'${-konstanta_salah_r}$',
      f'${kombinasi_saja}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${konstanta + offset * kombinasi_saja}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 26. Koefisien x^k pada penjabaran binomial (a + b*x)^n (k diacak 1, 2, 3, atau 4)
def s26():
  n = random.choice([5, 6])
  k = random.choice([1, 2, 3, 4])
  a = random.choice([2, 3, 4])
  b = random.choice([-3, -2, 2, 3])

  koef = int(sp.binomial(n, k) * (a ** (n - k)) * (b**k))
  var_target = 'x' if k == 1 else f'x^{k}'
  b_tanda = f'+ {b}x' if b > 0 else f'- {abs(b)}x'

  soal = (
      f'Koefisien dari ${var_target}$ pada penjabaran binomial'
      f' $({a} {b_tanda})^{n}$ adalah \\dots'
  )

  # Pengecoh: tertukar pangkat a^k * b^(n-k), salah tanda, lupa C(n,k), atau salah indeks k+-1
  tertukar = int(sp.binomial(n, k) * (a**k) * (b ** (n - k)))
  tanpa_kombinasi = int((a ** (n - k)) * (b**k))
  k_lain = k + 1 if k < n else k - 1
  salah_indeks = int(sp.binomial(n, k_lain) * (a ** (n - k_lain)) * (b**k_lain))

  kunci_str = f'${koef}$'
  kandidat = [
      kunci_str,
      f'${-koef}$',
      f'${tertukar}$',
      f'${tanpa_kombinasi}$',
      f'${salah_indeks}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${koef + offset * abs(a * b)}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 27. Koefisien x^k pada perkalian (p + q*x)(a + b*x)^n
def s27():
  n = random.choice([3, 4, 5])
  k = random.choice([2, 3])
  p = random.choice([1, 2, 3])
  q = random.choice([-3, -2, 2, 3])
  a = random.choice([1, 2, 3])
  b = random.choice([-2, -1, 1, 2])
  # Hindari kasus koefisien menjadi 0 atau terlalu sepele
  while a == 1 and abs(b) == 1 and n == 3:
    a = random.choice([2, 3])

  poly = sp.expand((p + q * x) * (a + b * x) ** n)
  koef = int(poly.coeff(x, k))
  while koef == 0:
    q = random.choice([-3, -2, 2, 3])
    poly = sp.expand((p + q * x) * (a + b * x) ** n)
    koef = int(poly.coeff(x, k))

  # Komponen parsial sebagai distraktor alami: hanya p * [x^k](a+bx)^n atau salah tanda q
  suku_p = int(p * sp.binomial(n, k) * (a ** (n - k)) * (b**k))
  suku_q = int(q * sp.binomial(n, k - 1) * (a ** (n - k + 1)) * (b ** (k - 1)))
  koef_salah_tanda_q = suku_p - suku_q

  q_tanda = f'+ {q}x' if q > 0 else f'- {abs(q)}x'
  b_tanda = (
      ('+ x' if b == 1 else f'+ {b}x')
      if b > 0
      else ('- x' if b == -1 else f'- {abs(b)}x')
  )

  soal = (
      f'Koefisien dari $x^{k}$ pada penjabaran perkalian'
      f' $$({p} {q_tanda})({a} {b_tanda})^{n}$$ adalah \\dots'
  )

  kunci_str = f'${koef}$'
  kandidat = [
      kunci_str,
      f'${-koef}$',
      f'${koef_salah_tanda_q}$',
      f'${suku_p}$',
      f'${suku_q}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${koef + offset * p * a}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 28. Koefisien x^2 pada hasil penjabaran (a + b*x)^m * (c + d*x)^n
def s28():
  while True:
    m = random.choice([4, 5])
    n = random.choice([3, 4])
    a = random.choice([1, 2])
    b = random.choice([-2, -1, 1, 2])
    c = random.choice([1, 2])
    d = random.choice([-3, -2, 2, 3])
    # Pastikan tidak sama-sama 1 dan tidak membentuk selisih kuadrat simetris yang koefisien x^2-nya 0
    if not (a == c and b == -d and m == n):
      poly = sp.expand((a + b * x) ** m * (c + d * x) ** n)
      koef = int(poly.coeff(x, 2))
      if koef != 0 and abs(koef) <= 450:
        break

  # Tiga suku perkalian untuk x^2: (k2_1 * k0_2) + (k1_1 * k1_2) + (k0_1 * k2_2)
  k0_1 = int(a**m)
  k1_1 = int(m * (a ** (m - 1)) * b)
  k2_1 = int(sp.binomial(m, 2) * (a ** (m - 2)) * (b**2))

  k0_2 = int(c**n)
  k1_2 = int(n * (c ** (n - 1)) * d)
  k2_2 = int(sp.binomial(n, 2) * (c ** (n - 2)) * (d**2))

  # Kesalahan umum siswa: hanya mengalikan ujung-ujungnya (tanpa suku silang k1_1 * k1_2)
  tanpa_silang = k2_1 * k0_2 + k0_1 * k2_2
  salah_tanda_silang = k2_1 * k0_2 - k1_1 * k1_2 + k0_1 * k2_2

  def fmt_bin(konst, koef_x, pangkat):
    kx = (
        ('+ x' if koef_x == 1 else f'+ {koef_x}x')
        if koef_x > 0
        else ('- x' if koef_x == -1 else f'- {abs(koef_x)}x')
    )
    return f'({konst} {kx})^{pangkat}'

  soal = (
      'Koefisien dari $x^2$ pada hasil penjabaran'
      f' $${fmt_bin(a, b, m)}{fmt_bin(c, d, n)}$$ adalah \\dots'
  )

  kunci_str = f'${koef}$'
  kandidat = [
      kunci_str,
      f'${-koef}$',
      f'${tanpa_silang}$',
      f'${salah_tanda_silang}$',
      f'${k1_1 * k1_2}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${koef + offset * (a * c)}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)



# 29. Koefisien x^k pada ekspansi (x^p + c / x^q)^n -> contoh: (x^3 + 2/x^2)^5, cari x^5
def s29():
  # Format tuple: (p, q, n, r) sehingga pangkat x adalah k = p*(n - r) - q*r >= 1
  konfigurasi = [
      (3, 2, 5, 2),   # x^(9 - 4) = x^5, C(5,2) = 10
      (3, 2, 5, 1),   # x^(12 - 2) = x^10, C(5,1) = 5
      (3, 1, 5, 2),   # x^(9 - 2) = x^7, C(5,2) = 10
      (3, 1, 6, 3),   # x^(9 - 3) = x^6, C(6,3) = 20
      (2, 1, 6, 2),   # x^(8 - 2) = x^6, C(6,2) = 15
      (2, 1, 7, 3),   # x^(8 - 3) = x^5, C(7,3) = 35
      (2, 3, 6, 1),   # x^(10 - 3) = x^7, C(6,1) = 6
      (3, 2, 6, 2),   # x^(12 - 4) = x^8, C(6,2) = 15
  ]
  p, q, n, r = random.choice(konfigurasi)
  k_target = p * (n - r) - q * r

  # Jika r >= 3, batasi |c| <= 2 agar angka akhir tidak terlalu besar
  if r >= 3:
    c = random.choice([-2, -1, 1, 2])
  else:
    c = random.choice([-3, -2, -1, 1, 2, 3])

  koef = int(sp.binomial(n, r) * (c**r))
  kombinasi_saja = int(sp.binomial(n, r))
  salah_r = n - r
  koef_salah_r = int(sp.binomial(n, salah_r) * (c**salah_r))

  suku1 = 'x' if p == 1 else f'x^{p}'
  penyebut = 'x' if q == 1 else f'x^{q}'
  tanda_c = '+' if c > 0 else '-'
  suku2 = f'\\dfrac{{{abs(c)}}}{{{penyebut}}}'
  var_target = 'x' if k_target == 1 else f'x^{{{k_target}}}'

  soal = (
      f'Tentukan koefisien ${var_target}$ pada ekspansi'
      f' $$\\left({suku1} {tanda_c} {suku2}\\right)^{{{n}}}.$$'
  )

  kunci_str = f'${koef}$'
  kandidat = [
      kunci_str,
      f'${-koef}$',
      f'${kombinasi_saja}$',
      f'${koef_salah_r}$',
      f'${int(kombinasi_saja * c)}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${koef + offset * kombinasi_saja}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 30. Koefisien dari x^p * y^q pada penjabaran (a*x + b*y)^n -> contoh: x^8 y^5 pada (x - 2y)^13
def s30():
  while True:
    n = random.choice([8, 9, 10, 11, 12, 13])
    # Pilih pangkat y (yaitu r) kecil (2..5) agar pangkat dari b tidak terlalu besar
    r = random.choice([2, 3, 4, 5])
    deg_x = n - r
    if deg_x != r and deg_x >= 2:
      a = random.choice([1, 1, 2])
      # Jika r >= 4 atau a == 2, batasi |b| <= 2 supaya hasil tetap terukur
      if r >= 4 or a == 2:
        b = random.choice([-2, -1, 1, 2])
      else:
        b = random.choice([-3, -2, -1, 1, 2, 3])

      # Pastikan setidaknya salah satu koefisien bukan 1
      if abs(a) == 1 and abs(b) == 1:
        b = random.choice([-2, 2])

      koef = int(sp.binomial(n, r) * (a**deg_x) * (b**r))
      if abs(koef) <= 50000:
        break

  kombinasi_saja = int(sp.binomial(n, r))
  tertukar_pangkat = int(sp.binomial(n, r) * (a**r) * (b**deg_x))
  lupa_kombinasi = int((a**deg_x) * (b**r))

  suku_x = 'x' if a == 1 else f'{a}x'
  tanda_y = '+' if b > 0 else '-'
  suku_y = 'y' if abs(b) == 1 else f'{abs(b)}y'

  soal = (
      f'Tentukan koefisien dari $x^{{{deg_x}}}y^{{{r}}}$ pada penjabaran'
      f' $$({suku_x} {tanda_y} {suku_y})^{{{n}}}.$$'
  )

  kunci_str = f'${koef}$'
  kandidat = [
      kunci_str,
      f'${-koef}$',
      f'${kombinasi_saja}$',
      f'${tertukar_pangkat}$',
      f'${lupa_kombinasi}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${koef + offset * kombinasi_saja}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


n_sym = sp.Symbol('n')


# 31. Rumus suku ke-n (Un) dan nilai suku ke-k -> contoh: 5, 9, 13, 17, ..., U_25
def s31():
  a = random.choice([2, 3, 4, 5, 6, 7, 8, 9])
  b = random.choice([-6, -5, -4, -3, 3, 4, 5, 6, 7])
  k = random.choice([15, 20, 24, 25, 30])

  suku_awal = [a + i * b for i in range(4)]
  barisan_str = ', '.join(str(u) for u in suku_awal)

  un_expr = sp.expand(a + (n_sym - 1) * b)
  uk_val = int(un_expr.subs(n_sym, k))

  soal = (
      f'Diketahui barisan aritmatika ${barisan_str}, \\dots$ Rumus suku'
      f' ke-$n$ ($U_n$) dan nilai suku ke-${k}$ berturut-turut adalah \\dots'
  )

  kunci_str = f'${sp.latex(un_expr)}$ dan ${uk_val}$'
  # Pengecoh umum: lupa mengalikan -1 pada (n-1)b, atau menukar posisi a dan b pada rumus Un
  un_salah_konst = sp.expand(b * n_sym + a)
  un_salah_tanda = sp.expand(b * n_sym - (a - b))
  un_tukar = sp.expand(a * n_sym + b)

  kandidat = [
      kunci_str,
      f'${sp.latex(un_salah_konst)}$ dan ${int(un_salah_konst.subs(n_sym, k))}$',
      f'${sp.latex(un_salah_tanda)}$ dan ${uk_val - b}$',
      f'${sp.latex(un_tukar)}$ dan ${uk_val + b}$',
      f'${sp.latex(un_expr)}$ dan ${uk_val + b}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${sp.latex(un_expr)}$ dan ${uk_val - offset * abs(b)}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 32. Diketahui U_p dan U_q, tentukan a, b, dan U_r -> contoh: U_4 = 19, U_10 = 49, cari a, b, U_20
def s32():
  a = random.choice([2, 3, 4, 5, 6, 7, 8])
  b = random.choice([-5, -4, -3, 3, 4, 5, 6])
  p = random.choice([3, 4, 5])
  q = random.choice([8, 9, 10, 11, 12])
  r = random.choice([15, 18, 20, 22, 25])

  up = a + (p - 1) * b
  uq = a + (q - 1) * b
  ur = a + (r - 1) * b

  soal = (
      f'Dalam suatu barisan aritmatika, diketahui suku ke-${p}$ adalah ${up}$'
      f' dan suku ke-${q}$ adalah ${uq}$. Suku pertama ($a$), beda ($b$), dan'
      f' suku ke-${r}$ berturut-turut adalah \\dots'
  )

  kunci_str = f'${a}$, ${b}$, dan ${ur}$'
  # Pengecoh: a dan b tertukar, salah hitung b = (uq - up)/(q - p + 1), atau U_r memakai r*b bukan (r-1)*b
  kandidat = [
      kunci_str,
      f'${b}$, ${a}$, dan ${ur}$',
      f'${a - b}$, ${b}$, dan ${ur + b}$',
      f'${a}$, ${b}$, dan ${ur + b}$',
      f'${a}$, ${-b}$, dan ${a - (r - 1) * b}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${a}$, ${b}$, dan ${ur - offset * abs(b)}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 33. Jumlah n suku pertama (S_n) deret aritmatika -> contoh: S_20 dari 3 + 7 + 11 + 15 + ...
def s33():
  a = random.choice([2, 3, 4, 5, 6, 7, 8])
  b = random.choice([3, 4, 5, 6, 7])
  n_val = random.choice([16, 18, 20, 22, 24, 25])

  suku_awal = [a + i * b for i in range(4)]
  deret_str = ' + '.join(str(u) for u in suku_awal)

  sn = n_val * (2 * a + (n_val - 1) * b) // 2
  un_akhir = a + (n_val - 1) * b

  soal = (
      f'Jumlah ${n_val}$ suku pertama ($S_{{{n_val}}}$) dari deret aritmatika'
      f' ${deret_str} + \\dots$ adalah \\dots'
  )

  # Pengecoh umum: lupa membagi 2 pada rumus S_n, memakai a + (n-1)b alih-alih 2a + (n-1)b, atau memakai n*b
  kunci_str = f'${sn}$'
  kandidat = [
      kunci_str,
      f'${2 * sn}$',
      f'${n_val * (a + (n_val - 1) * b) // 2}$',
      f'${n_val * (2 * a + n_val * b) // 2}$',
      f'${un_akhir}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${sn + offset * n_val}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 34. Diketahui U_p dan (U_q + U_r), tentukan S_m -> contoh: U_3 = 14, U_2 + U_6 = 34, cari S_15
def s34():
  while True:
    a = random.choice([3, 4, 5, 6, 7, 8, 9])
    b = random.choice([2, 3, 4, 5])
    p = random.choice([3, 4, 5])
    q = random.choice([2, 3])
    r = random.choice([5, 6, 7, 8])
    # Pastikan dua persamaan tidak saling bergantung (2p != q + r)
    if 2 * p != q + r:
      m_val = random.choice([12, 14, 15, 16, 18, 20])
      # Pastikan S_m bilangan bulat
      if (m_val * (2 * a + (m_val - 1) * b)) % 2 == 0:
        break

  up = a + (p - 1) * b
  uq_plus_ur = (a + (q - 1) * b) + (a + (r - 1) * b)
  sm = m_val * (2 * a + (m_val - 1) * b) // 2

  soal = (
      f'Suatu deret aritmatika memiliki suku ke-${p}$ sama dengan ${up}$ dan'
      f' jumlah suku ke-${q}$ dan suku ke-${r}$ adalah ${uq_plus_ur}$. Jumlah'
      f' ${m_val}$ suku pertama deret tersebut adalah \\dots'
  )

  kunci_str = f'${sm}$'
  kandidat = [
      kunci_str,
      f'${2 * sm}$',
      f'${m_val * (a + (m_val - 1) * b) // 2}$',
      f'${m_val * (2 * a + m_val * b) // 2}$',
      f'${sm + m_val * b}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${sm - offset * m_val}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 35. Sisipan barisan aritmatika: beda baru dan jumlah seluruh bilangan
def s35():
  a = random.choice([4, 6, 8, 10, 12, 15])
  k_sisip = random.choice([5, 7, 9, 11, 14])
  b_baru = random.choice([3, 4, 5, 6])
  # b_baru = (U_akhir - a) / (k_sisip + 1) -> U_akhir = a + (k_sisip + 1) * b_baru
  u_akhir = a + (k_sisip + 1) * b_baru
  n_total = k_sisip + 2
  s_total = n_total * (a + u_akhir) // 2

  soal = (
      f'Di antara bilangan ${a}$ dan ${u_akhir}$ disisipkan ${k_sisip}$ buah'
      ' bilangan sehingga membentuk barisan aritmatika baru. Beda barisan yang'
      ' baru dan jumlah seluruh bilangan pada barisan tersebut berturut-turut'
      ' adalah \\dots'
  )

  # Pengecoh umum: jumlah seluruh suku dihitung hanya k_sisip (lupa +2 ujung), atau beda dibagi k_sisip (lupa +1)
  s_hanya_sisipan = k_sisip * (a + u_akhir) // 2
  b_salah = (u_akhir - a) // k_sisip if (u_akhir - a) % k_sisip == 0 else b_baru + 1

  kunci_str = f'${b_baru}$ dan ${s_total}$'
  kandidat = [
      kunci_str,
      f'${b_baru}$ dan ${s_hanya_sisipan}$',
      f'${b_salah}$ dan ${s_total}$',
      f'${b_baru + 1}$ dan ${s_hanya_sisipan}$',
      f'${b_baru}$ dan ${2 * s_total}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 36. Aplikasi barisan & deret aritmatika: tumpukan batu bata
def s36():
  selisih = random.choice([2, 3, 4])
  banyak_tumpukan = random.choice([7, 8, 9, 10, 11, 12])
  atas = random.choice([4, 5, 6, 7, 8])
  bawah = atas + (banyak_tumpukan - 1) * selisih
  kedua = bawah - selisih
  total_bata = banyak_tumpukan * (bawah + atas) // 2

  soal = (
      'Seorang pekerja menata batu bata dalam beberapa tumpukan. Tumpukan'
      f' paling bawah berisi ${bawah}$ batu bata, tumpukan di atasnya berisi'
      f' ${kedua}$ batu bata, dan seterusnya selalu berkurang ${selisih}$ batu'
      f' bata hingga tumpukan paling atas berisi ${atas}$ batu bata. Banyak'
      ' tumpukan batu bata dan total seluruh batu bata yang ditata'
      ' berturut-turut adalah \\dots'
  )

  # Pengecoh umum: banyak tumpukan = (bawah - atas)/selisih (lupa + 1)
  n_lupa_tambah_satu = banyak_tumpukan - 1
  total_salah_n = n_lupa_tambah_satu * (bawah + atas) // 2

  kunci_str = f'${banyak_tumpukan}$ tumpukan dan ${total_bata}$ batu bata'
  kandidat = [
      kunci_str,
      f'${n_lupa_tambah_satu}$ tumpukan dan ${total_bata}$ batu bata',
      f'${n_lupa_tambah_satu}$ tumpukan dan ${total_salah_n}$ batu bata',
      f'${banyak_tumpukan + 1}$ tumpukan dan ${total_bata + atas}$ batu bata',
      f'${banyak_tumpukan}$ tumpukan dan ${2 * total_bata}$ batu bata',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


import random
import sympy as sp


def fmt_ribuan(angka):
  """Memformat bilangan bulat dengan pemisah ribuan titik ala Indonesia."""
  return f'{int(angka):,}'.replace(',', '.')


# 37. Suku ke-k barisan geometri -> contoh: 3, 6, 12, 24, ..., U_9
def s37():
  r = random.choice([2, 3, -2])
  a = random.choice([2, 3, 4, 5, 6])
  k = random.choice([7, 8, 9]) if abs(r) == 2 else random.choice([6, 7])

  suku_awal = [a * (r**i) for i in range(4)]
  barisan_str = ', '.join(str(u) for u in suku_awal)

  uk = a * (r ** (k - 1))
  # Pengecoh: memakai r^k (lupa dikurangi 1), salah tanda jika r negatif, atau geser satu suku
  u_pangkat_k = a * (r**k)
  u_kurang_satu = a * (r ** (k - 2))

  soal = (
      f'Diketahui barisan geometri ${barisan_str}, \\dots$ Suku ke-${k}$ dari'
      ' barisan tersebut adalah \\dots'
  )

  kunci_str = f'${uk}$'
  kandidat = [
      kunci_str,
      f'${u_pangkat_k}$',
      f'${u_kurang_satu}$',
      f'${-uk}$',
      f'${uk + a * r}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${uk + offset * abs(a * r)}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 38. Diketahui U_p dan U_q, tentukan a, r, dan U_k -> contoh: U_2 = 12, U_5 = 324, cari a, r, U_7
def s38():
  r = random.choice([2, 3])
  a = random.choice([2, 3, 4, 5])
  p = random.choice([2, 3])
  selisih_idx = 3 if r == 2 else random.choice([2, 3])
  q = p + selisih_idx
  k = q + random.choice([1, 2])

  up = a * (r ** (p - 1))
  uq = a * (r ** (q - 1))
  uk = a * (r ** (k - 1))

  soal = (
      f'Suatu barisan geometri memiliki suku ke-${p}$ sama dengan ${up}$ dan'
      f' suku ke-${q}$ sama dengan ${uq}$. Suku pertama, rasio, dan suku'
      f' ke-${k}$ berturut-turut adalah \\dots'
  )

  kunci_str = f'${a}$, ${r}$, dan ${uk}$'
  # Pengecoh: a dan r tertukar, U_k memakai r^k bukan r^(k-1), atau a keliru dibagi r^p
  kandidat = [
      kunci_str,
      f'${r}$, ${a}$, dan ${uk}$',
      f'${a}$, ${r}$, dan ${uk * r}$',
      f'${a}$, ${r}$, dan ${uk // r}$',
      f'${a * r}$, ${r}$, dan ${uk * r}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 39. Jumlah n suku pertama (S_n) deret geometri (r > 1) -> contoh: S_6 dari 2 + 6 + 18 + 54 + ...
def s39():
  r = random.choice([2, 3])
  a = random.choice([2, 3, 4, 5])
  n_val = random.choice([6, 7, 8]) if r == 2 else random.choice([5, 6])

  suku_awal = [a * (r**i) for i in range(4)]
  deret_str = ' + '.join(str(u) for u in suku_awal)

  sn = a * (r**n_val - 1) // (r - 1)
  un_akhir = a * (r ** (n_val - 1))

  soal = (
      f'Jumlah ${n_val}$ suku pertama ($S_{{{n_val}}}$) dari deret geometri'
      f' ${deret_str} + \\dots$ adalah \\dots'
  )

  # Pengecoh: lupa membagi (r - 1), hanya menghitung suku ke-n, atau memakai r^(n-1) - 1
  kunci_str = f'${sn}$'
  kandidat = [
      kunci_str,
      f'${a * (r**n_val - 1)}$',
      f'${un_akhir}$',
      f'${a * (r ** (n_val - 1) - 1) // (r - 1)}$',
      f'${sn + a}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${sn + offset * a * r}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 40. Jumlah n suku pertama deret geometri (0 < r < 1) -> contoh: a = 64, r = 1/2, S_7
def s40():
  penyebut_r = random.choice([2, 2, 3])
  r = sp.Rational(1, penyebut_r)
  if penyebut_r == 2:
    n_val = random.choice([6, 7])
    # Pilih a kelipatan 2^(n_val - 1) agar hasil S_n bulat atau pecahan sederhana berpenyebut 2
    a = random.choice([2 ** (n_val - 1), 2**n_val])
  else:
    n_val = random.choice([4, 5])
    a = random.choice([3 ** (n_val - 1), 3**n_val])

  sn = sp.simplify(a * (1 - r**n_val) / (1 - r))
  # Pengecoh: tertukar (1 - r^n) dengan (r^n - 1) tanpa membalik penyebut, atau lupa membagi (1 - r)
  salah_tanpa_bagi = sp.simplify(a * (1 - r**n_val))
  salah_pangkat = sp.simplify(a * (1 - r ** (n_val - 1)) / (1 - r))
  s_tak_hingga = sp.simplify(a / (1 - r))

  soal = (
      f'Diketahui deret geometri dengan suku pertama ${a}$ dan rasio'
      f' ${sp.latex(r)}$. Jumlah ${n_val}$ suku pertama deret tersebut adalah'
      ' \\dots'
  )

  kunci_str = f'${sp.latex(sn)}$'
  kandidat = [
      kunci_str,
      f'${sp.latex(-sn)}$',
      f'${sp.latex(salah_tanpa_bagi)}$',
      f'${sp.latex(salah_pangkat)}$',
      f'${sp.latex(s_tak_hingga)}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${sp.latex(sn + offset)}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 41. Aplikasi deret geometri: potongan tali -> contoh: 5 bagian, terpendek 4 cm, terpanjang 64 cm
def s41():
  r = random.choice([2, 3])
  n_bagian = random.choice([5, 6]) if r == 2 else random.choice([4, 5])
  a = random.choice([2, 3, 4, 5])
  u_akhir = a * (r ** (n_bagian - 1))
  panjang_semula = a * (r**n_bagian - 1) // (r - 1)

  soal = (
      f'Seutas tali dipotong menjadi ${n_bagian}$ bagian sehingga panjang'
      ' potongan-potongannya membentuk barisan geometri. Jika panjang potongan'
      f' terpendek adalah ${a}\\text{{ cm}}$ dan potongan terpanjang adalah'
      f' ${u_akhir}\\text{{ cm}}$, panjang tali semula adalah \\dots'
  )

  # Pengecoh: memakai rumus deret aritmatika n*(a + Un)/2, atau lupa membagi (r - 1)
  salah_aritmatika = n_bagian * (a + u_akhir) // 2
  salah_tanpa_bagi = a * (r**n_bagian - 1)

  kunci_str = f'${panjang_semula}\\text{{ cm}}$'
  kandidat = [
      kunci_str,
      f'${salah_aritmatika}\\text{{ cm}}$',
      f'${salah_tanpa_bagi}\\text{{ cm}}$',
      f'${panjang_semula - a}\\text{{ cm}}$',
      f'${panjang_semula + u_akhir}\\text{{ cm}}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 42. Aplikasi pertumbuhan penduduk -> contoh: tahun 2020 = 200.000, naik 10%/tahun, tahun 2023
def s42():
  tahun_awal = random.choice([2024, 2025, 2026])
  selisih_tahun = random.choice([2, 3])
  tahun_akhir = tahun_awal + selisih_tahun

  persen = random.choice([10, 20])
  # Pilih P0 kelipatan 10.000 atau 100.000 agar hasil setelah dikali (1 + persen/100)^3 tetap bulat bersih
  p0 = random.choice([100000, 200000, 300000, 400000, 500000])

  faktor = sp.Rational(100 + persen, 100)
  p_akhir = int(p0 * (faktor**selisih_tahun))

  # Pengecoh umum: dihitung secara bunga tunggal / aritmatika P0 * (1 + n * persen/100), atau kelebihan 1 tahun
  p_linear = int(p0 * (1 + selisih_tahun * sp.Rational(persen, 100)))
  p_lebih_setahun = int(p0 * (faktor ** (selisih_tahun + 1)))
  p_kurang_setahun = int(p0 * (faktor ** (selisih_tahun - 1)))

  soal = (
      f'Jumlah penduduk suatu kota pada tahun ${tahun_awal}$ adalah'
      f' ${fmt_ribuan(p0)}$ jiwa. Jika setiap tahun jumlah penduduk meningkat'
      f' sebesar ${persen}\\%$ dari tahun sebelumnya, jumlah penduduk kota'
      f' tersebut pada tahun ${tahun_akhir}$ adalah \\dots'
  )

  kunci_str = f'${fmt_ribuan(p_akhir)}$ jiwa'
  kandidat = [
      kunci_str,
      f'${fmt_ribuan(p_linear)}$ jiwa',
      f'${fmt_ribuan(p_lebih_setahun)}$ jiwa',
      f'${fmt_ribuan(p_kurang_setahun)}$ jiwa',
      f'${fmt_ribuan(p_akhir + p0 // 10)}$ jiwa',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


import random
import sympy as sp


# 43. Jumlah deret geometri tak hingga (r positif) -> contoh: 18 + 6 + 2 + 2/3 + ...
def s43():
  penyebut = random.choice([2, 3, 4])
  pembilang = random.choice([1, 2, 3])
  while pembilang >= penyebut or sp.gcd(pembilang, penyebut) != 1:
    pembilang = random.choice([1, 2, 3])
  r = sp.Rational(pembilang, penyebut)

  # Pilih a kelipatan (penyebut - pembilang) * penyebut^2 agar 4 suku pertama dan S_inf bersih
  faktor_dasar = (penyebut - pembilang) * (penyebut**2)
  a = faktor_dasar * random.choice([1, 2, 3])

  suku_awal = [sp.simplify(a * (r**i)) for i in range(4)]
  deret_str = ' + '.join(sp.latex(u) for u in suku_awal)

  s_inf = sp.simplify(a / (1 - r))
  # Pengecoh: tertukar pembilang/penyebut (1 - r)/a, lupa 1 - r (memakai a/r), atau salah tanda 1 + r
  salah_plus = sp.simplify(a / (1 + r))
  salah_bagi_r = sp.simplify(a / r)
  salah_kurang = sp.simplify(a * (1 - r))

  soal = (
      'Jumlah dari deret geometri tak hingga'
      f' ${deret_str} + \\dots$ adalah \\dots'
  )

  kunci_str = f'${sp.latex(s_inf)}$'
  kandidat = [
      kunci_str,
      f'${sp.latex(salah_plus)}$',
      f'${sp.latex(salah_bagi_r)}$',
      f'${sp.latex(salah_kurang)}$',
      f'${sp.latex(s_inf + a)}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${sp.latex(s_inf + offset)}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 44. Jumlah deret geometri tak hingga (r negatif / selang-seling) -> contoh: 24 - 12 + 6 - 3 + ...
def s44():
  penyebut = random.choice([2, 3, 4])
  pembilang = random.choice([1, 2, 3])
  while pembilang >= penyebut or sp.gcd(pembilang, penyebut) != 1:
    pembilang = random.choice([1, 2, 3])
  r = sp.Rational(-pembilang, penyebut)

  faktor_dasar = (penyebut + pembilang) * (penyebut**2)
  a = faktor_dasar * random.choice([1, 2, 3])

  suku_awal = [sp.simplify(a * (r**i)) for i in range(4)]
  parts = [sp.latex(suku_awal[0])]
  for u in suku_awal[1:]:
    if u > 0:
      parts.append(f'+ {sp.latex(u)}')
    else:
      parts.append(f'- {sp.latex(abs(u))}')
  deret_str = ' '.join(parts)

  s_inf = sp.simplify(a / (1 - r))
  # Pengecoh utama: siswa lupa tanda minus pada r sehingga menghitung a / (1 - |r|)
  salah_minus_r = sp.simplify(a / (1 - abs(r)))
  salah_tanda_hasil = -s_inf
  salah_kali = sp.simplify(a * (1 - r))

  soal = (
      'Jumlah deret geometri tak hingga'
      f' ${deret_str} + \\dots$ adalah \\dots'
  )

  kunci_str = f'${sp.latex(s_inf)}$'
  kandidat = [
      kunci_str,
      f'${sp.latex(salah_minus_r)}$',
      f'${sp.latex(salah_tanda_hasil)}$',
      f'${sp.latex(salah_kali)}$',
      f'${sp.latex(s_inf + suku_awal[1])}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${sp.latex(s_inf + offset)}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 45. Diketahui S_inf dan suku pertama a, tentukan rasio r dan suku ke-k -> contoh: S_inf = 20, a = 12, cari r dan U_3
def s45():
  penyebut = random.choice([3, 4, 5])
  pembilang = random.choice([-2, -1, 1, 2, 3])
  while pembilang == 0 or abs(pembilang) >= penyebut or sp.gcd(abs(pembilang), penyebut) != 1:
    pembilang = random.choice([-2, -1, 1, 2, 3])
  r = sp.Rational(pembilang, penyebut)

  # Pilih a kelipatan penyebut^2 agar S_inf dan U_3 bulat atau pecahan sederhana
  a = (penyebut**2) * random.choice([1, 2, 3])
  s_inf = sp.simplify(a / (1 - r))
  k_suku = random.choice([3, 4])
  uk = sp.simplify(a * (r ** (k_suku - 1)))

  soal = (
      f'Suatu deret geometri tak hingga memiliki jumlah ${sp.latex(s_inf)}$'
      f' dan suku pertamanya adalah ${a}$. Rasio ($r$) dan suku'
      f' ke-${k_suku}$ deret tersebut berturut-turut adalah \\dots'
  )

  kunci_str = f'${sp.latex(r)}$ dan ${sp.latex(uk)}$'
  # Pengecoh: salah hitung r = a / S_inf (lupa 1 - r), salah tanda r, atau U_k memakai r^k
  r_salah_1 = sp.simplify(a / s_inf)
  r_salah_2 = -r
  uk_pangkat_k = sp.simplify(a * (r**k_suku))
  uk_dari_r_salah = sp.simplify(a * (r_salah_1 ** (k_suku - 1)))

  kandidat = [
      kunci_str,
      f'${sp.latex(r_salah_1)}$ dan ${sp.latex(uk_dari_r_salah)}$',
      f'${sp.latex(r)}$ dan ${sp.latex(uk_pangkat_k)}$',
      f'${sp.latex(r_salah_2)}$ dan ${sp.latex(uk)}$',
      f'${sp.latex(r_salah_1)}$ dan ${sp.latex(uk)}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${sp.latex(r)}$ dan ${sp.latex(uk + offset)}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 46. Aplikasi deret geometri tak hingga: pantulan bola -> contoh: h = 12 m, rasio = 3/4
def s46():
  penyebut = random.choice([3, 4, 5])
  pembilang = random.choice([1, 2, 3, 4])
  while pembilang >= penyebut or sp.gcd(pembilang, penyebut) != 1:
    pembilang = random.choice([1, 2, 3, 4])
  r = sp.Rational(pembilang, penyebut)

  # Pilih h0 kelipatan (penyebut - pembilang) agar panjang lintasan selalu bilangan bulat
  selisih = penyebut - pembilang
  h0 = selisih * random.choice([4, 5, 6, 8, 9, 10, 12])

  # Panjang lintasan total: h0 + 2 * (h0 * r / (1 - r)) = h0 * (penyebut + pembilang) / (penyebut - pembilang)
  lintasan_total = int(h0 + 2 * (h0 * r / (1 - r)))

  # Pengecoh klasik:
  # 1. Lupa dikali 2 (hanya menghitung satu arah: h0 / (1 - r))
  satu_arah = int(h0 / (1 - r))
  # 2. Menggunakan rumus 2 * S_inf tanpa dikurangi lintasan jatuh pertama h0
  dua_kali_sinf = 2 * satu_arah
  # 3. Salah mengurangkan h0 dari 2 * S_inf dengan tanda terbalik
  salah_kurang = dua_kali_sinf + h0

  soal = (
      f'Sebuah bola dijatuhkan dari ketinggian ${h0}\\text{{ meter}}$ di atas'
      ' lantai. Setiap kali memantul, bola mencapai ketinggian'
      f' ${sp.latex(r)}$ dari ketinggian sebelumnya. Panjang seluruh lintasan'
      ' bola sampai berhenti adalah \\dots'
  )

  kunci_str = f'${lintasan_total}\\text{{ meter}}$'
  kandidat = [
      kunci_str,
      f'${satu_arah}\\text{{ meter}}$',
      f'${dua_kali_sinf}\\text{{ meter}}$',
      f'${salah_kurang}\\text{{ meter}}$',
      f'${lintasan_total - h0}\\text{{ meter}}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 2
  while len(pg_unik) < 5:
    cad = f'${lintasan_total + offset}\\text{{ meter}}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 2

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


import random
import sympy as sp

n_sym = sp.Symbol('n')


# 47. Tiga bilangan barisan aritmatika, suku ke-3 ditambah c menjadi barisan geometri
# Contoh: jumlah 21, suku ke-3 ditambah 3 -> 4, 7, 10 (karena 4, 7, 13? Tunggu: 7^2 = 4*(10+3) tidak,
# contoh di soal: 4, 7, 10 -> jumlah 21; jika +3 jadi 4, 7, 13 bukan, kalau 3, 7, 11 -> +5 jadi 3, 7, 16;
# atau 4, 7, 10 -> ditambah 2 jadi 4, 7, 12; atau 3, 7, 11 -> (7)^2 = 3*(11 + 16/3).
# Pada contoh soal: (7)^2 = (7-b)(7+b+3) -> 49 = 49 - b^2 + 3(7-b) -> b^2 + 3b - 21 = 0,
# supaya bulat kita konstruksi langsung dari barisan geometri (u1, u2, u3)!)
def s47():
  while True:
    # Mulai dari barisan geometri bulat (u1, u2, u3) dengan rasio r >= 2
    r = random.choice([2, 3])
    u1 = random.choice([2, 3, 4, 5, 6])
    u2 = u1 * r
    u3_geo = u1 * (r**2)

    # Sebelum ditambah c, u3_arit = 2*u2 - u1 agar (u1, u2, u3_arit) adalah barisan aritmatika
    u3_arit = 2 * u2 - u1
    c_tambah = u3_geo - u3_arit
    jumlah_arit = u1 + u2 + u3_arit

    if c_tambah > 0 and u1 != u2:
      break

  soal = (
      'Tiga buah bilangan membentuk barisan aritmatika dengan jumlah'
      f' ${jumlah_arit}$. Jika bilangan ketiga ditambah ${c_tambah}$, ketiga'
      ' bilangan tersebut membentuk barisan geometri. Ketiga bilangan'
      ' tersebut berturut-turut adalah \\dots'
  )

  b_arit = u2 - u1
  kunci_str = f'${u1}$, ${u2}$, dan ${u3_arit}$'
  # Pengecoh: urutan terbalik, salah selisih c_tambah, atau barisan sesudah ditambah
  kandidat = [
      kunci_str,
      f'${u3_arit}$, ${u2}$, dan ${u1}$',
      f'${u1}$, ${u2}$, dan ${u3_geo}$',
      f'${u1 - 1}$, ${u2}$, dan ${u3_arit + 1}$',
      f'${u1 + 1}$, ${u2}$, dan ${u3_arit - 1}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${u1 - offset * b_arit}$, ${u2 - offset * b_arit}$, dan ${u3_arit - offset * b_arit}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 48. Tiga suku berurutan barisan geometri dalam k -> (k + p), (k + q), (m*k + s) dengan rasio positif
# Contoh: (k - 2), (k + 2), (2k + 10) -> k = 6 -> suku: 4, 8, 22? (8^2 = 64, 4*22 = 88;
# contoh asli: (k+2)^2 = (k-2)(2k+10) -> k^2+4k+4 = 2k^2+6k-20 -> k^2+2k-24=0 -> k=4 atau k=-6;
# untuk k=4: suku 2, 6, 18 dengan r=3! Untuk k=-6: suku -8, -4, -2 dengan r=1/2, jadi kedua k rasionya positif;
# agar satu k memberi r > 0 dan k lainnya memberi r < 0, kita konstruksi agar akar kedua memberi r negatif!)
def s48():
  while True:
    # Konstruksi suku sebenarnya: u1, u2 = u1*r, u3 = u1*r^2 (dengan u1 > 0, r in {2, 3})
    r = random.choice([2, 3])
    u1 = random.choice([2, 3, 4, 5])
    u2 = u1 * r
    u3 = u1 * (r**2)

    k_pos = random.choice([3, 4, 5, 6, 7])
    # Suku-1: (k + p) = u1 -> p = u1 - k_pos
    # Suku-2: (k + q) = u2 -> q = u2 - k_pos
    # Suku-3: (m*k + s) = u3 -> pilih m = 2 atau 3, maka s = u3 - m*k_pos
    m_koef = random.choice([2, 3])
    p = u1 - k_pos
    q = u2 - k_pos
    s = u3 - m_koef * k_pos

    # Cek akar kedua dari (k + q)^2 = (k + p)(m*k + s)
    k_sym = sp.Symbol('k')
    pers_k = sp.expand((k_sym + q) ** 2 - (k_sym + p) * (m_koef * k_sym + s))
    akar_k = sp.solve(pers_k, k_sym)
    if len(akar_k) == 2 and all(ak.is_integer for ak in akar_k):
      k_lain = int([ak for ak in akar_k if int(ak) != k_pos][0])
      # Pastikan pada k_lain rasio bernilai negatif sehingga syarat "rasio positif" unik memilih k_pos
      u1_lain = k_lain + p
      u2_lain = k_lain + q
      if u1_lain != 0 and (u2_lain / u1_lain) < 0:
        break

  s5_geo = u1 * (r**5 - 1) // (r - 1)
  # Nilai S5 jika siswa keliru memilih k_lain
  r_lain = sp.Rational(k_lain + q, k_lain + p)
  s5_lain = sp.simplify((k_lain + p) * (1 - r_lain**5) / (1 - r_lain))

  def fmt_lin(koef, konst):
    var_s = 'k' if koef == 1 else f'{koef}k'
    if konst == 0:
      return var_s
    tanda = '+' if konst > 0 else '-'
    return f'{var_s} {tanda} {abs(konst)}'

  suku_str = (
      f'$({fmt_lin(1, p)})$, $({fmt_lin(1, q)})$, $({fmt_lin(m_koef, s)})$'
  )
  soal = (
      f'Diketahui {suku_str} merupakan tiga suku berurutan dari suatu barisan'
      ' geometri dengan rasio positif. Nilai $k$ dan jumlah $5$ suku pertama'
      ' barisan tersebut berturut-turut adalah \\dots'
  )

  kunci_str = f'${k_pos}$ dan ${s5_geo}$'
  kandidat = [
      kunci_str,
      f'${k_lain}$ dan ${sp.latex(s5_lain)}$',
      f'${k_pos}$ dan ${u1 * (r**4)}$',
      f'${k_pos}$ dan ${u1 * (r**5 - 1)}$',
      f'${-k_pos}$ dan ${s5_geo}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${k_pos}$ dan ${s5_geo + offset * u1}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 49. Diketahui rumus S_n = p*n^2 + q*n, tentukan rumus U_n dan beda (b)
# Contoh: S_n = 3n^2 + 2n -> U_n = 6n - 1 dan b = 6
def s49():
  p = random.choice([2, 3, 4, 5])
  q = random.choice([-4, -3, -2, -1, 1, 2, 3, 4, 5])

  sn_expr = p * n_sym**2 + q * n_sym
  sn_kurang_1 = sp.expand(p * (n_sym - 1) ** 2 + q * (n_sym - 1))
  un_expr = sp.expand(sn_expr - sn_kurang_1)  # 2*p*n + (q - p)
  beda = 2 * p

  # Pengecoh umum:
  # 1. Siswa menurunkan S_n langsung seperti turunan kalkulus: U_n = 2*p*n + q (lupa - p)
  un_salah_turunan = 2 * p * n_sym + q
  # 2. Siswa keliru mengira b = p (koefisien n^2, bukan 2p)
  # 3. Salah tanda pada konstanta U_n
  un_salah_tanda = 2 * p * n_sym - (q - p)

  soal = (
      'Jumlah $n$ suku pertama suatu deret aritmatika dirumuskan oleh'
      f' $S_n = {sp.latex(sn_expr)}$. Rumus suku ke-$n$ ($U_n$) dan beda ($b$)'
      ' dari deret tersebut berturut-turut adalah \\dots'
  )

  kunci_str = f'${sp.latex(un_expr)}$ dan ${beda}$'
  kandidat = [
      kunci_str,
      f'${sp.latex(un_salah_turunan)}$ dan ${beda}$',
      f'${sp.latex(un_expr)}$ dan ${p}$',
      f'${sp.latex(un_salah_turunan)}$ dan ${p}$',
      f'${sp.latex(un_salah_tanda)}$ dan ${beda}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${sp.latex(un_expr + offset)}$ dan ${beda}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)


# 50. Deret geometri tak hingga: diketahui S_ganjil dan S_inf, tentukan a dan r
# Contoh: S_ganjil = 18, S_inf = 24 -> S_genap = 6 -> r = 6/18 = 1/3, a = 16
def s50():
  penyebut = random.choice([3, 4, 5])
  pembilang = random.choice([-2, -1, 1, 2, 3])
  while (
      pembilang == 0
      or abs(pembilang) >= penyebut
      or sp.gcd(abs(pembilang), penyebut) != 1
  ):
    pembilang = random.choice([-2, -1, 1, 2, 3])
  r = sp.Rational(pembilang, penyebut)

  # Pilih a kelipatan penyebut^2 agar S_inf dan S_ganjil selalu bilangan bulat bersih
  a = (penyebut**2) * random.choice([1, 2, 3])
  s_inf = int(a / (1 - r))
  s_ganjil = int(a / (1 - r**2))
  s_genap = s_inf - s_ganjil

  # Pengecoh umum:
  # 1. Siswa menghitung r = S_ganjil / S_inf (terbalik)
  r_terbalik = sp.Rational(s_ganjil, s_inf)
  # 2. Siswa keliru memakai r = S_inf / S_genap
  r_salah_bagi = sp.Rational(s_inf, s_genap) if s_genap != 0 else sp.Rational(1, 2)
  # 3. Salah tanda r
  r_salah_tanda = -r
  # 4. Siswa mengira a = S_ganjil * (1 - r) (lupa r^2)
  a_salah = sp.simplify(s_ganjil * (1 - r))

  soal = (
      'Jumlah suku-suku bernomor ganjil dari suatu deret geometri tak hingga'
      f' adalah ${s_ganjil}$, sedangkan jumlah seluruh deret tak hingga'
      f' tersebut adalah ${s_inf}$. Suku pertama ($a$) dan rasio ($r$) dari'
      ' deret geometri tak hingga tersebut berturut-turut adalah \\dots'
  )

  kunci_str = f'${a}$ dan ${sp.latex(r)}$'
  kandidat = [
      kunci_str,
      f'${a}$ dan ${sp.latex(r_terbalik)}$',
      f'${sp.latex(a_salah)}$ dan ${sp.latex(r)}$',
      f'${a}$ dan ${sp.latex(r_salah_tanda)}$',
      f'${s_genap}$ dan ${sp.latex(r_salah_bagi)}$',
  ]

  pg_unik = []
  for item in kandidat:
    if item not in pg_unik:
      pg_unik.append(item)

  offset = 1
  while len(pg_unik) < 5:
    cad = f'${a + offset * penyebut}$ dan ${sp.latex(r)}$'
    if cad not in pg_unik:
      pg_unik.append(cad)
    offset += 1

  random.shuffle(pg_unik)
  kunci = pg_unik.index(kunci_str)
  tulis(soal, pg_unik, kunci)







































if __name__ == '__main__':
    bangun_ujian(
        n_siswa=n_siswa,
        n_soal=n_soal,
        ruang_soal=globals(),
        prefix_output='10di12',
        mapel='Matematika',
        hari_tanggal='Jumat/11 Desember 2026',
        kelas_guru='10 DI 1,2/Indra Bayu M.',
    )
