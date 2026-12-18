# -*- coding: utf-8 -*-
"""강의 PDF 에서 그림과 표를 잘라 블로그용 PNG 로 저장한다.

    python capture.py                  표의 그림 모두
    python capture.py l10-p04-kshell   이름을 준 것만

영역은 쪽 크기를 1100 × 825 로 보았을 때의 (왼쪽, 위, 오른쪽, 아래) 좌표다.
PDF 를 300 dpi 로 그린 뒤 잘라, 폭을 최대 1600 px 로 줄이고 256색 PNG 로 저장한다.
pdftoppm (poppler) 과 Pillow 가 필요하다.
"""
import os, subprocess, sys, tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", ".."))
PDFS = os.path.normpath(os.path.join(SITE, "..", "documents", "99_materials", "01_QM"))
OUT = os.path.join(SITE, "assets", "g", "lphr6svo0euh", "qm")

LECTURE = {
    "01": "01_chap01_01_Stern-Gerlach Experiment.pdf",
    "03": "03_chap01_03_Measurement.pdf",
    "05": "05_chap01_05_Change of Basis, Position, Momentum, & Translation.pdf",
    "07": "07_chap02_Time-evolution & Shrodinger equation_수정보완_01.pdf",
    "08": "08_chap01_08_Shrodinger vs Heigenberg picture.pdf",
    "09": "09_chap02_simple Harmonic oscillator.pdf",
    "10": "10_chap02_Density of State - Gauge Transformation.pdf",
    "11": "11_chap03_Rotations and Angular Momentum Commutation Relations.pdf",
    "12": "12_chap03_spin system - finite rotation.pdf",
    "13": "13_chap03_SO3-SU2-Euler Rotation.pdf",
    "14": "14_chap03_Eigenvalues and Eigenstates - Orbital Angular Momentum.pdf",
}

# 파일 이름 → 영역. 강의 번호와 쪽은 이름에서 읽는다 (l10-p04-kshell → 강의 10, 4쪽)
CROPS = {
    "l01-p04-sg-apparatus":      (285, 245, 965, 640),
    "l01-p07-classical-quantum": (15, 98, 525, 540),
    "l01-p08-sequential":        (112, 98, 885, 540),
    "l01-p10-filters":           (0, 145, 595, 450),
    "l01-p10-axes":              (636, 140, 1082, 595),
    "l03-p02-measurement":       (45, 225, 1055, 582),
    "l03-p05-eigen-vs-expect":   (85, 562, 966, 733),
    "l03-p06-selective":         (595, 118, 1010, 308),
    "l05-p12-two-paths":         (704, 330, 1046, 634),
    "l07-p15-precession":        (825, 188, 988, 655),
    "l08-p11-picture-table":     (50, 128, 1008, 360),
    "l09-p01-spring":            (515, 480, 1045, 645),
    "l09-p08-eigenvalue-table":  (100, 228, 920, 568),
    "l10-p01-spheres":           (470, 485, 1055, 722),
    "l10-p04-kshell":            (565, 272, 1052, 452),
    "l10-p07-interference":      (470, 278, 1096, 540),
    "l11-p02-noncommute":        (25, 140, 600, 505),
    "l11-p03-active-passive":    (50, 155, 495, 405),
    "l11-p05-generators":        (33, 343, 1027, 495),
    "l11-p06-group-postulate":   (28, 385, 1035, 672),
    "l12-p02-precession":        (670, 135, 1010, 435),
    "l12-p03-period-graph":      (555, 460, 1010, 730),
    "l12-p05-dictionary":        (580, 555, 1015, 722),
    "l12-p06-pauli-table":       (585, 180, 1042, 385),
    "l13-p02-eigenspinor":       (33, 145, 375, 395),
    "l13-p03-parameter-count":   (618, 222, 1022, 375),
    "l13-p03-group-axioms":      (45, 485, 1055, 735),
    "l13-p05-so3-su2":           (654, 143, 1030, 735),
    "l14-p01-lz-cones":          (660, 310, 1035, 730),
    "l14-p02-commuting":         (640, 130, 995, 420),
    "l14-p03-ladder":            (583, 245, 1005, 380),
    "l14-p03-same-structure":    (22, 598, 1030, 738),
    "l14-p05-j32-ladder":        (622, 138, 920, 462),
    "l14-p06-jplus-grid":        (640, 145, 975, 442),
    "l14-p07-block-diagonal":    (40, 340, 470, 725),
    "l14-p07-irreducible":       (580, 398, 955, 590),
    "l14-p09-d1-matrix":         (208, 624, 824, 816),
    "l14-p10-point-rotation":    (640, 145, 1035, 500),
    "l14-p11-lz-result":         (622, 248, 1046, 358),
}


def page_image(lec, page, tmp, cache={}):
    if (lec, page) not in cache:
        stem = os.path.join(tmp, "L%s-%02d" % (lec, page))
        subprocess.run(["pdftoppm", "-r", "300", "-f", str(page), "-l", str(page), "-singlefile", "-png",
                        os.path.join(PDFS, LECTURE[lec]), stem], check=True)
        cache[lec, page] = Image.open(stem + ".png").convert("RGB")
    return cache[lec, page]


def main(names):
    unknown = [n for n in names if n not in CROPS]
    if unknown:
        sys.exit("표에 없는 이름: " + ", ".join(unknown))
    os.makedirs(OUT, exist_ok=True)
    total = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name in names or CROPS:
            im = page_image(name[1:3], int(name[5:7]), tmp)
            s = im.size[0] / 1100
            c = im.crop(tuple(int(v * s) for v in CROPS[name]))
            if c.size[0] > 1600:
                c = c.resize((1600, round(c.size[1] * 1600 / c.size[0])), Image.LANCZOS)
            path = os.path.join(OUT, name + ".png")
            c.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(path, optimize=True)
            size = os.path.getsize(path)
            total += size
            print("%-28s %5d x %-5d %7.1f KB" % (name, *c.size, size / 1024))
    print("%d장, 합계 %.0f KB → %s" % (len(names or CROPS), total / 1024, os.path.relpath(OUT, SITE)))


if __name__ == "__main__":
    main(sys.argv[1:])
