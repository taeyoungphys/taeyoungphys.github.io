# -*- coding: utf-8 -*-
"""대학원 QM 06편 — Rotation과 angular momentum의 commutation relation 의 그림.

    (그림 1 은 강의 11 p.2, 그림 2 는 강의 11 p.3 캡처)
    gqm-rot-commutator  그림 3  순서를 바꾸면 ε² 만큼 어긋나는 점
    (그림 4 는 강의 11 p.5 캡처)
    gqm-rot-steps       그림 5  φ/N 씩 N 번 돌리기
    (그림 6 은 강의 11 p.6 캡처)

회전은 모두 active rotation 이고, 좌표는 어림하지 않은 회전 행렬로 계산한다.
"""
from gqm_common import *  # noqa: F401,F403

FIGS = {}


def rot(axis, t, v):
    """오른손 규칙으로 좌표축 둘레를 t 만큼 돌린 벡터 (active rotation)."""
    c, s = math.cos(t), math.sin(t)
    x, y, z = v
    return {"x": (x, c * y - s * z, s * y + c * z),
            "y": (c * x + s * z, y, -s * x + c * z),
            "z": (c * x - s * y, s * x + c * y, z)}[axis]


def xhat(size=FS):
    """벡터 x̂ (결합 문자는 글꼴에 따라 어긋나므로 모자를 직접 얹는다)."""
    return [("x", "b"), ("ˆ", "h", -0.53 * size)]


# ---------------------------------------------------------------- 그림 3
def rot_commutator():
    f = Fig("gqm-rot-commutator", W, 336)
    e = 0.5
    X = (1.0, 0.0, 0.0)
    A = rot("y", e, rot("x", e, X))                           # R_y R_x x̂ : x 축 회전은 x̂ 을 옮기지 않는다
    B = rot("x", e, rot("y", e, X))                           # R_x R_y x̂
    assert abs(A[1]) < 1e-12 and abs(B[1] - math.sin(e) ** 2) < 1e-12 and A[2] < 0

    # 왼쪽: 단위구 위의 세 점
    V = View(az=-118, el=20)
    n = (V.sa * V.ce * -1, V.ca * V.ce * -1, V.se)            # 화면에서 보는 쪽을 향한 단위벡터
    pl = Panel(2, 34, 218, 218, xmin=-1.22, xmax=1.42, ymin=-1.22, ymax=1.42)
    circ = samp(lambda t: (math.cos(t), math.sin(t)), 0, 2 * math.pi, 120)
    area(f, pl, circ, INK, op=0.06)
    line(f, pl, circ, INK, width=1.1, opacity=0.4, close=True)

    def great(fn, opacity=0.35):                              # 큰 원에서 보이는 쪽만 그린다
        run = []
        for p in samp(fn, -math.pi, math.pi, 240) + [None]:
            if p and sum(a * b for a, b in zip(p, n)) > 0:
                run.append(V(p))
            elif len(run) > 1:
                line(f, pl, run, INK, width=1.0, opacity=opacity)
                run = []
            else:
                run = []
    great(lambda t: (math.cos(t), math.sin(t), 0))
    great(lambda t: (math.cos(t), 0, math.sin(t)))
    for nm, v, k in (("x", (1, 0, 0), 1.75), ("y", (0, 1, 0), 1.40), ("z", (0, 0, 1), 1.36)):
        arr(f, pl, V(v), V(tuple(k * q for q in v)), INK, width=1.2, opacity=0.75)
        q = pl.p(*V(tuple(k * q for q in v)))
        dx, dy = {"x": (-9, 12), "y": (4, -10), "z": (13, 8)}[nm]
        T(f, q[0] + dx, q[1] + dy, rich([(nm, "i")], FS), size=FS)
    line(f, pl, [V(p) for p in samp(lambda t: rot("y", t, X), 0, e, 40)], BLUE, width=2.6)
    down = rot("y", e, X)
    line(f, pl, [V(p) for p in samp(lambda t: rot("x", t, down), 0, e, 40)], ORANGE, width=2.6)
    f.dot(pl, *V(X), INK, r=4.0)
    f.dot(pl, *V(A), BLUE, r=4.4)
    f.dot(pl, *V(B), ORANGE, r=4.4)

    # 오른쪽: +x 쪽에서 본 모습 (y 는 오른쪽, z 는 위쪽)
    sc = 372.0
    pr = Panel(286, 62, 0.50 * sc, 0.60 * sc, xmin=-0.02, xmax=0.48, ymin=-0.58, ymax=0.02)
    yz = lambda p: (p[1], p[2])
    f.raw('<line x1="232" y1="30" x2="232" y2="290" stroke="%s" stroke-width="1" opacity="0.22"/>' % INK)
    d = 3.0 / sc                                              # 겹치는 두 길을 3 px 씩 벌린다
    arr(f, pr, (-d, 0), (-d, A[2] + 0.014), BLUE, width=2.6)
    line(f, pr, [(d, 0), (d, A[2])], ORANGE, width=2.6, dash="7 4")
    path = [yz(p) for p in samp(lambda t: rot("x", t, down), 0, e, 40)]
    line(f, pr, path[:-1], ORANGE, width=2.6, arrow=True)
    # R_z(ε²) 이 x̂ 을 옮기는 거리
    arr(f, pr, (0, 0), (math.sin(e * e), 0), AQUA, width=2.8)
    f.dot(pr, 0, 0, INK, r=4.2)
    f.dot(pr, *yz(A), BLUE, r=4.6)
    f.dot(pr, *yz(B), ORANGE, r=4.6)
    # 어긋난 거리
    yb = -0.545
    for p in (yz(A), yz(B)):
        line(f, pr, [(p[0], p[1] - 0.018), (p[0], yb - 0.012)], INK, width=1.0, opacity=0.5, dash="3 3")
    darrow(f, pr, (0, yb), (B[1], yb), INK, width=1.4, opacity=0.95)
    T(f, pr.sx(B[1] / 2), pr.sy(yb) + 21, rich(["≈ ", ("ε", "i"), ("2", "^")], FS), size=FS, weight="700")
    # 이름표
    T(f, pr.sx(0) - 10, pr.sy(0) - 8, rich(xhat(), FS), size=FS, anchor="end")
    T(f, pr.sx(math.sin(e * e)) + 8, pr.sy(0) + 5, rich([("R", "i"), ("z", "i_"), "(", ("ε", "i"), ("2", "^"), ") "] + xhat(), FS),
      size=FS, anchor="start", color=AQUA, weight="700")
    T(f, pr.sx(0) - 12, pr.sy(A[2] / 2) + 5, rich(sub("R", "y"), FS), size=FS, anchor="end")
    mid = yz(rot("x", e * 0.55, down))
    T(f, pr.sx(mid[0]) + 2, pr.sy(mid[1]) - 12, rich(sub("R", "x"), FS), size=FS)
    T(f, pr.sx(A[1]) - 10, pr.sy(A[2]) + 14, rich(sub("R", "y") + sub("R", "x") + xhat(), FS), size=FS, anchor="end",
      color=BLUE, weight="700")
    T(f, pr.sx(B[1]) + 11, pr.sy(B[2]) + 6, rich(sub("R", "x") + sub("R", "y") + xhat(), FS), size=FS, anchor="start",
      color=ORANGE, weight="700")
    # y, z 방향
    g = Panel(418, 130, 50, 50, xmin=0, xmax=1, ymin=0, ymax=1)
    arr(f, g, (0, 0), (0.8, 0), INK, width=1.2, opacity=0.75)
    arr(f, g, (0, 0), (0, 0.8), INK, width=1.2, opacity=0.75)
    T(f, g.sx(0.8) + 9, g.sy(0) + 5, rich([("y", "i")], FS), size=FS)
    T(f, g.sx(0), g.sy(0.8) - 6, rich([("z", "i")], FS), size=FS)
    T(f, 110, 326, "on the unit sphere", size=FS, opacity=0.9)
    T(f, 358, 326, rich(["seen from +", ("x", "i")], FS), size=FS, opacity=0.9)
    FIGS[f.fid] = f.render(cap(3, "순서를 바꾼 두 rotation이 <i>x</i>축의 단위벡터 x̂을 옮기는 자리. 회전각은 <i>ε</i> = 0.5 rad이고 어림하지 않고 계산했다. "
        "<i>R<sub>x</sub></i>는 x̂을 옮기지 않으므로 <i>R<sub>y</sub>R<sub>x</sub></i>의 결과(파랑)는 <i>R<sub>y</sub></i>만 작용한 자리이다. "
        "<i>R<sub>x</sub>R<sub>y</sub></i>의 결과(주황)는 거기에서 <i>x</i>축 둘레로 한 번 더 돌아 +<i>y</i> 쪽으로 약 <i>ε</i><sup>2</sup>만큼 옮겨 간다. "
        "이 거리는 <i>R<sub>z</sub></i>(<i>ε</i><sup>2</sup>)이 x̂을 옮기는 거리(초록)와 거의 같고, 차이는 <i>ε</i><sup>4</sup> 정도이다."))


# ---------------------------------------------------------------- 그림 5
def rot_steps():
    f = Fig("gqm-rot-steps", W, 372)
    phi = math.pi / 2
    sc = 196.0
    pn = Panel(30, 14, 1.60 * sc, 1.70 * sc, xmin=-0.08, xmax=1.52, ymin=-0.06, ymax=1.64)

    def steps(N):
        """v → v + (φ/N) ẑ×v 를 N 번 되풀이한다."""
        p, out = (1.0, 0.0), [(1.0, 0.0)]
        for _ in range(N):
            p = (p[0] - phi / N * p[1], p[1] + phi / N * p[0])
            out.append(p)
        return out
    arr(f, pn, (0, 0), (1.32, 0), INK, width=1.2, opacity=0.7)
    arr(f, pn, (0, 0), (0, 1.60), INK, width=1.2, opacity=0.7)
    T(f, pn.sx(1.32) + 10, pn.sy(0) + 6, rich([("x", "i")], FS), size=FS)
    T(f, pn.sx(0) - 12, pn.sy(1.60) + 8, rich([("y", "i")], FS), size=FS)
    arc = samp(lambda t: (math.cos(t), math.sin(t)), 0, phi, 80)
    line(f, pn, arc, INK, width=3.4, opacity=0.85)
    f.dot(pn, 1, 0, INK, r=4.4)
    f.dot(pn, 0, 1, INK, r=4.4)
    for N, col in ((1, ORANGE), (3, BLUE), (12, AQUA)):
        P = steps(N)
        line(f, pn, P[:-1] + [P[-1]], col, width=2.4, arrow=True)
        for q in P[1:-1]:
            f.dot(pn, *q, col, r=2.6 if N == 12 else 3.4)
    a = samp(lambda t: (0.27 * math.cos(t), 0.27 * math.sin(t)), 0.0, phi - 0.06, 40)
    line(f, pn, a, INK, width=1.4, opacity=0.8, arrow=True)
    T(f, pn.sx(0.25), pn.sy(0.27), rich([("φ", "i")], FS), size=FS)
    T(f, pn.sx(1.0) + 12, pn.sy(1.50), rich([("N", "i"), " = 1"], FS), size=FS, color=ORANGE, weight="700", anchor="start")
    T(f, pn.sx(0.40), pn.sy(1.40), rich([("N", "i"), " = 3"], FS), size=FS, color=BLUE, weight="700", anchor="start")
    x = 352
    T(f, x, 176, rich([("N", "i"), " = 12"], FS), size=FS, color=AQUA, weight="700", anchor="start")
    T(f, x, 212, rich([("N", "i"), " → ∞"], FS), size=FS, weight="700", anchor="start")
    f.raw('<line x1="%d" y1="207" x2="%d" y2="207" stroke="%s" stroke-width="3.4" opacity="0.85"/>' % (x - 40, x - 12, INK))
    f.raw('<line x1="%d" y1="171" x2="%d" y2="171" stroke="%s" stroke-width="2.4"/>' % (x - 40, x - 12, AQUA))
    f.raw('<circle cx="%d" cy="171" r="2.6" fill="%s"/>' % (x - 26, AQUA))
    FIGS[f.fid] = f.render(cap(5, "90° 회전을 <i>N</i>번으로 나누기. 한 번에 <i>φ</i>/<i>N</i>씩 1차까지만 옮기면, 즉 <b>V</b>에 "
        "(<i>φ</i>/<i>N</i>) ẑ × <b>V</b>를 더하면 접선을 따라 움직이므로 원에서 조금씩 벗어난다. 마지막 벡터의 길이는 "
        "<i>N</i> = 1, 3, 12에서 처음의 1.86배, 1.44배, 1.11배이고, <i>N</i>이 커지면 흰 원호를 따르는 rotation이 된다."))


rot_commutator()
rot_steps()

if __name__ == "__main__":
    main(FIGS, "06")
