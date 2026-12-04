import os
import subprocess
import cv2
import numpy as np


def generate_aruco_markers(
    start_id=11,
    end_id=50,
    output_dir='gb',
    dict_type=cv2.aruco.DICT_4X4_100,
    marker_size=300,
    quiet_zone=50,
):
    os.makedirs(output_dir, exist_ok=True)
    aruco_dict = cv2.aruco.getPredefinedDictionary(dict_type)

    for marker_id in range(start_id, end_id + 1):
        marker_img = cv2.aruco.generateImageMarker(
            aruco_dict, marker_id, marker_size
        )
        bordered_img = cv2.copyMakeBorder(
            marker_img,
            top=quiet_zone,
            bottom=quiet_zone,
            left=quiet_zone,
            right=quiet_zone,
            borderType=cv2.BORDER_CONSTANT,
            value=255,
        )
        filename = os.path.join(output_dir, f'aruco_{marker_id}.png')
        cv2.imwrite(filename, bordered_img)


HEADER = r'''\documentclass[a4paper]{article}
\usepackage[a4paper,margin=1cm,bottom=2cm]{geometry}
\usepackage{amsmath, amsfonts}
\usepackage{graphicx}
\usepackage{fancyhdr}
\usepackage{tikz}
\usepackage{multirow}
\usepackage{multicol}
\usepackage[plainpages=false, pdfpagelabels]{hyperref}
\usepackage{booktabs}
\usepackage{enumitem}

\newcounter{halamanpaket}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\setlength{\footskip}{35pt}

\fancyfoot[L]{\small \textit{page \thehalamanpaket}\stepcounter{halamanpaket}}

% Gaya lingkaran OMR LJK (diameter 5.2mm sesuai grid 8mm x 8mm)
\tikzset{
    omr/.style={
        circle,
        draw=black,
        line width=0.65pt,
        minimum size=5.2mm,
        inner sep=0pt,
        font=\sffamily\scriptsize
    }
}

\begin{document}
'''

soal_list = []
jawab_list = []
kunci_dict = {}
kode_aktif = None


def ts(tulisan):
    soal_list.append(f'{tulisan}')


def tj(tulisan):
    jawab_list.append(f'{tulisan}')


def t(tulisan):
    ts(tulisan)
    tj(tulisan)


def pg_sekitar(jawab):
    """Helper mengacak posisi kunci A-E (0..4) dan membuat 5 opsi berurutan di sekitar nilai jawaban."""
    kunci = np.random.randint(0, 5)
    return [jawab + i for i in range(-kunci, 5 - kunci)], kunci


def pg_acak(benar, pengecoh_list):
    """Helper mengacak 1 jawaban benar dan 4 pengecoh spesifik, mengembalikan (opsi_pg, indeks_kunci)."""
    opsi = [benar] + list(pengecoh_list[:4])
    idx = np.random.permutation(5)
    opsi_acak = [opsi[i] for i in idx]
    kunci = int(np.where(idx == 0)[0][0])
    return opsi_acak, kunci


def tulis(soal, pg, kunci, gb=None):
    kunci_dict[kode_aktif].append(int(kunci))

    ts(f'\\item {soal}')
    if gb:
        ts(f'\\includegraphics[width=.4\\textwidth]{{gb/{gb}}}')
    ts('\\begin{enumerate}')
    for abc in pg:
        ts(f'  \\item {abc}')
    ts('\\end{enumerate}')
    k = 'ABCDE'[kunci]
    tj(f'\\item {k}')


def _ke_halaman_ganjil():
    ts(r'\clearpage')
    ts(
        r'\ifodd\value{page}\else'
        r'\thispagestyle{empty}\mbox{}\clearpage'
        r'\fi'
    )


def _section(ke, info_ujian):
    global kode_aktif
    kode_aktif = str(ke)
    kunci_dict[kode_aktif] = []

    t(r'\setcounter{halamanpaket}{1}')
    t(f'\\setcounter{{section}}{{{ke - 1}}}')
    t('\\phantomsection\n')
    t(fr'\addcontentsline{{toc}}{{section}}{{kode: {ke} }}' + '\n')
    ts(
        f'\\fancyfoot[R]{{\\includegraphics[height=1.1cm]{{gb/aruco_{ke}.png}}}}'
    )

    ts(rf'''\begin{{table}}[h!]
\centering
\begin{{tabular}}{{cc}}
\multirow{{3}}{{*}}{{\includegraphics[width=0.06\textwidth]{{logosmaw3-hp-kecil}}}} & \textbf{{SMA AL-WILDAN ISLAMIC SCHOOL 3 BSD CITY}}\\
& Jl. Ciater Raya No. 48, Rawa Mekar Jaya, Serpong, Tangerang Selatan\\
& 0878-8366-1010 $|$ \href{{mailto:info@alwildan3bsd.sch.id}}{{info@alwildan3bsd.sch.id}} $|$ \url{{https://alwildan3bsd.sch.id/}}\\
\bottomrule
\end{{tabular}}
\end{{table}}

\begin{{center}}
    \textbf{{{info_ujian['judul']}\\
        ACADEMIC YEAR {info_ujian['tahun_ajaran']}}}
\end{{center}}



\textbf{{\begin{{tabular}}{{p{{.12\textwidth}}p{{.3\textwidth}}p{{.16\textwidth}}p{{.45\textwidth}}}}
Subject          &: {info_ujian['mapel']}               &Time Allocation          &: {info_ujian['waktu']} \\
Day/Date            &: {info_ujian['hari_tanggal']}  &Class/Teacher     &: {info_ujian['kelas_guru']}
\end{{tabular}}}}

\vspace{{.25cm}}

\begin{{tabular}}{{p{{0.945\textwidth}}}}
	\toprule\\
	\textbf{{Petunjuk:}}  
		\begin{{enumerate}}[noitemsep]
			\item Pray before doing the test, \textit{{bismillah}}
			\item Read the questions and instructions carefully. Each set of questions is for only one answer sheet. Please note that the mark in the lower right corner of the answer sheet matches the one on the question sheet.
			\item Do easier questions in advance
			\item You are allowed to use a calculator
			\item Double-check your answers before turning them in
			\item The proctor will read aloud or distribute the participant codes; please pay close attention. Write your participant code on the answer sheet and shade in the corresponding number below it.
	\end{{enumerate}}\\
	\bottomrule\\
\end{{tabular}}
''')

    t('\\section*{Multiple choice}')
    ts('\\begin{multicols}{2}')
    ts('\\begin{enumerate}')
    tj(f'\\subsection*{{ {info_ujian['mapel']} | {info_ujian['kelas_guru']} }}')
    tj(f'\\includegraphics[height=4cm]{{gb/aruco_{ke}.png}}')
    tj('\\begin{multicols}{2}')
    tj('\\begin{enumerate}')
    tj('\\setlength{\\itemsep}{2pt}')


def _tulis_ljk(ke=11):
    ts(r'\end{enumerate}')
    _ke_halaman_ganjil()

    ts(r'\newgeometry{margin=0cm}')
    ts(r'\thispagestyle{empty}')

    ljk_tex = f"""
\\vspace*{{\\fill}}
\\noindent\\makebox[\\textwidth][c]{{%
\\begin{{tikzpicture}}[x=1mm, y=-1mm, scale=0.8, every node/.style={{transform shape}}]
    \\useasboundingbox (0,0) rectangle (192, 288);

    % --- 4 CORNER MARKERS ARUCO (30mm x 30mm sebelum skala) ---
    \\node[anchor=north west, inner sep=0] at (0, 0) {{\\includegraphics[width=30mm]{{gb/aruco_0.png}}}};
    \\node[anchor=north east, inner sep=0] at (192, 0) {{\\includegraphics[width=30mm]{{gb/aruco_1.png}}}};
    \\node[anchor=south east, inner sep=0] at (192, 288) {{\\includegraphics[width=30mm]{{gb/aruco_2.png}}}};
    \\node[anchor=south west, inner sep=0] at (0, 288) {{\\includegraphics[width=30mm]{{gb/aruco_3.png}}}};

    % Judul LJK
    \\node[anchor=center, font=\\sffamily\\bfseries\\large] at (96, 12) {{LEMBAR JAWABAN KOMPUTER (LJK)}};

    % --- IDENTITAS: NAMA LENGKAP & KELAS ---
    \\draw[line width=0.6pt] (32, 24) rectangle (140, 48);
    \\node[anchor=west, font=\\sffamily\\bfseries\\small] at (35, 31) {{NAMA LENGKAP :}};
    \\draw[dashed] (71, 33) -- (137, 33);
    \\node[anchor=west, font=\\sffamily\\bfseries\\small] at (35, 42) {{KELAS :}};
    \\draw[dashed] (54, 44) -- (137, 44);

    % --- KOLOM KIRI: JAWABAN NO. 1 - 25 ---
    \\foreach \\n in {{1,...,25}} {{
        \\pgfmathsetmacro{{\\y}}{{52 + \\n * 8}}
        \\node[anchor=center, font=\\sffamily\\bfseries\\footnotesize] at (36, \\y) {{\\n}};
        \\foreach \\opt [count=\\j from 0] in {{A,B,C,D,E}} {{
            \\pgfmathsetmacro{{\\x}}{{44 + \\j * 8}}
            \\node[omr] at (\\x, \\y) {{\\opt}};
        }}
    }}

    % --- KOLOM TENGAH: JAWABAN NO. 26 - 50 ---
    \\foreach \\n in {{26,...,50}} {{
        \\pgfmathsetmacro{{\\idx}}{{\\n - 25}}
        \\pgfmathsetmacro{{\\y}}{{52 + \\idx * 8}}
        \\node[anchor=center, font=\\sffamily\\bfseries\\footnotesize] at (92, \\y) {{\\n}};
        \\foreach \\opt [count=\\j from 0] in {{A,B,C,D,E}} {{
            \\pgfmathsetmacro{{\\x}}{{100 + \\j * 8}}
            \\node[omr] at (\\x, \\y) {{\\opt}};
        }}
    }}

    % --- KOLOM KANAN: KODE SISWA ---
    \\node[anchor=center, font=\\sffamily\\bfseries\\footnotesize] at (156, 60) {{KODE SISWA}};
    \\draw[line width=0.5pt] (144, 64) -- (168, 64);
    \\foreach \\col in {{0,1,2}} {{
        \\pgfmathsetmacro{{\\cx}}{{144.75 + \\col * 8}}
        \\draw[line width=0.5pt] (\\cx, 66) rectangle ++(6.5, 6.5);
    }}
    \\foreach \\d in {{0,...,9}} {{
        \\pgfmathsetmacro{{\\y}}{{84 + \\d * 8}}
        \\foreach \\col in {{0,1,2}} {{
            \\pgfmathsetmacro{{\\x}}{{148 + \\col * 8}}
            \\node[omr] at (\\x, \\y) {{\\d}};
        }}
    }}

    % --- KOLOM KANAN BAWAH: ARUCO KODE SOAL ---
    \\node[anchor=center, font=\\sffamily\\bfseries\\footnotesize] at (156, 172) {{KODE SOAL: {ke}}};
    \\node[anchor=center, inner sep=0] at (156, 191) {{\\includegraphics[width=30mm]{{gb/aruco_{ke}.png}}}};
\\end{{tikzpicture}}%
}}
\\vspace*{{\\fill}}
"""
    ts(r'\end{multicols}')
    ts(ljk_tex)
    _ke_halaman_ganjil()
    ts(r'\restoregeometry')

    tj(r'\end{enumerate}')
    tj(r'\end{multicols}')
    tj(r'\clearpage')


def bangun_ujian(
    n_siswa,
    n_soal,
    ruang_soal,
    start_id=11,
    prefix_output='',
    judul='END OF SEMESTER SUMMATIVE ASSESSMENT',
    tahun_ajaran='2026/2027',
    mapel='Mathematics',
    waktu='120 minutes',
    hari_tanggal='Thursday/10 December 2026',
    kelas_guru='10 AE 4/Indra Bayu M.',
):
    """Menjalankan generasi seluruh paket soal, kunci, dan LJK dari fungsi s1..sn."""
    global soal_list, jawab_list, kunci_dict
    soal_list = []
    jawab_list = []
    kunci_dict = {}

    info_ujian = {
        'judul': judul,
        'tahun_ajaran': tahun_ajaran,
        'mapel': mapel,
        'waktu': waktu,
        'hari_tanggal': hari_tanggal,
        'kelas_guru': kelas_guru,
    }

    generate_aruco_markers(0, 3)
    generate_aruco_markers(start_id, start_id + n_siswa - 1)

    t(HEADER)

    for siswa in range(start_id, start_id + n_siswa):
        _section(siswa, info_ujian)
        for no in range(1, n_soal + 1):
            fungsi_soal = ruang_soal.get(f's{no}')
            if callable(fungsi_soal):
                fungsi_soal()
            else:
                raise ValueError(
                    f"Fungsi 's{no}()' belum didefinisikan pada file soal Anda!"
                )
        _tulis_ljk(siswa)

    t('\\end{document}')

    akhiran = f'_{prefix_output}' if prefix_output else ''
    file_soal = f'soal{akhiran}.tex'
    file_jawab = f'jawab{akhiran}.tex'
    file_kunci = f'kunci_kode{akhiran}.txt'

    with open(file_soal, 'w', encoding='utf-8') as f:
        f.write('\n'.join(soal_list))
    with open(file_jawab, 'w', encoding='utf-8') as f:
        f.write('\n'.join(jawab_list))

    with open(file_kunci, 'w', encoding='utf-8') as f:
        baris_kunci = []
        for kode, daftar_kunci in kunci_dict.items():
            list_str = ','.join(map(str, daftar_kunci))
            baris_kunci.append(f'"{kode}": [{list_str}]')
        f.write(',\n'.join(baris_kunci) + '\n')

    os.makedirs('pdf', exist_ok=True)
    for tex_file in (file_soal, file_jawab):
        cmd = ['latexmk', '-pdf', '-interaction=batchmode', '-outdir=pdf', tex_file]
        subprocess.run(cmd)
