import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Rectangle, Polygon

plt.rcParams.update({
    "font.family": "Liberation Sans", "mathtext.fontset": "dejavusans",
    "font.size": 12, "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#444444", "axes.labelcolor": "#1A1A1A",
    "xtick.color": "#444444", "ytick.color": "#444444",
})
PN, PM, NR, EOB, BH = "#2B6CB0", "#D97706", "#1A1A1A", "#7C3AED", "#059669"
INK, MUTED = "#1A1A1A", "#666666"
W, H, DPI = 9, 3.9, 220


def save(fig, name):
    fig.savefig(f"{name}.png", dpi=DPI, facecolor="#FAFAFA")
    plt.close(fig)


# ---------- toy waveform ----------
def toy_waveform():
    dt = 0.0005
    t = np.arange(-60, 12, dt)
    tc = 4.0
    tau = np.clip(tc - t, 1e-3, None)
    f_pn = 0.55 * tau ** (-3 / 8)
    f_qnm = 0.62
    x = np.clip(f_pn / f_qnm, 0, 1)
    f_nr = f_pn * (1 + 0.35 * x ** 4)
    i_m = np.argmax(f_nr >= f_qnm)
    t_m = t[i_m]
    f = np.where(np.arange(len(t)) < i_m, f_nr, f_qnm)
    amp = (np.minimum(f, f_qnm) / f_qnm) ** (2 / 3)
    after = t > t_m
    amp[after] = np.exp(-(t[after] - t_m) / 1.1)
    h = amp * np.cos(2 * np.pi * np.cumsum(f) * dt)
    amp_pn = (f_pn / f_qnm) ** (2 / 3)
    h_pn = np.where(t < tc - 0.03, amp_pn * np.cos(2 * np.pi * np.cumsum(f_pn) * dt), np.nan)
    return t, h, h_pn, t_m


t, h, h_pn, t_m = toy_waveform()

# ---------- Fig 1: waveform with approximation bands ----------
fig, ax = plt.subplots(figsize=(W, H))
fig.subplots_adjust(left=0.03, right=0.97, top=0.97, bottom=0.08)
ax.plot(t, 1.25 * h + 0.1, color=INK, lw=0.9)
ax.set_xlim(-60, 12)
ax.set_ylim(-1.55, 4.3)
ax.axis("off")
# phase shading
ax.axvspan(-60, t_m - 6, color="#F3F4F6", zorder=-3)
ax.axvspan(t_m - 6, t_m + 1, color="#E5E7EB", zorder=-3)
ax.axvspan(t_m + 1, 12, color="#F3F4F6", zorder=-3)
for x, lab in [((-60 + t_m - 6) / 2, "Inspiral"), (t_m - 2.5, "Merger"), ((t_m + 1 + 12) / 2, "Ringdown")]:
    ax.text(x, -1.5, lab, ha="center", va="bottom", fontsize=12, color=MUTED, fontweight="bold")


def band(y, x0, x1, color, label, fade=None, note=None):
    if fade:  # fade out toward x1
        n = 60
        xs = np.linspace(x0, x1, n + 1)
        for i in range(n):
            a = 0.9 if xs[i] < fade else max(0.05, 0.9 * (x1 - xs[i]) / (x1 - fade))
            ax.add_patch(Rectangle((xs[i], y), xs[i + 1] - xs[i], 0.42, color=color, alpha=a, lw=0))
    else:
        ax.add_patch(FancyBboxPatch((x0, y), x1 - x0, 0.42, boxstyle="round,pad=0,rounding_size=0.12",
                                    color=color, lw=0, alpha=0.9))
    ax.text(x0 + 0.6, y + 0.21, label, color="white", va="center", fontsize=11, fontweight="bold")
    if note:
        ax.text(x1 + 0.5, y + 0.21, note, color=color, va="center", fontsize=10)


band(3.65, -60, 12, EOB, "Effective-one-body: whole signal, calibrated to NR")
band(3.1, -60, t_m + 0.5, PN, "Post-Newtonian: accurate while v/c is small", fade=t_m - 14)
band(2.55, t_m - 22, 12, NR, "Numerical relativity")
ax.text(t_m - 22.6, 2.55 + 0.21, "exact but costly: only the last ~10–30 orbits", ha="right",
        va="center", fontsize=10, color=NR)
band(2.0, t_m + 1, 12, BH, "BH pert.")
ax.text(t_m + 0.4, 2.0 + 0.21, "black-hole perturbation theory: quasinormal modes", ha="right",
        va="center", fontsize=10, color=BH)
ax.text(-59.5, 1.6, "PM (scattering, unbound orbits) is not shown on this signal; its results feed into EOB.",
        fontsize=10, color=PM, va="center")
ax.text(-59.5, -1.5, "schematic", ha="left", va="bottom", fontsize=9, color="#999999", style="italic")
save(fig, "fig1_waveform_approximations")

# ---------- Fig 2: near merger PN vs NR vs EOB ----------
fig, ax = plt.subplots(figsize=(W, H))
fig.subplots_adjust(left=0.07, right=0.97, top=0.93, bottom=0.14)
m = (t > -14) & (t < 8)
ax.plot(t[m], h[m], color=NR, lw=2.2, label="Numerical relativity")
ax.plot(t[m], h[m] * 0.985, color=EOB, lw=1.4, ls=(0, (4, 2)), label="EOB (calibrated)")
ax.plot(t[m], h_pn[m], color=PN, lw=1.8, ls=(0, (1.2, 1.4)), label="Post-Newtonian", zorder=5)
ax.set_xlim(-14, 8)
ax.set_ylim(-2.6, 2.8)
ax.set_yticks([])
ax.spines["left"].set_visible(False)
ax.set_xticks([])
ax.set_xlabel("time  →  merger", color=MUTED)
ax.axvline(t_m, color="#BBBBBB", lw=1, ls="--")
i_d = np.nanargmin(np.where(m, h_pn, np.nan))
ax.annotate("PN drifts out of phase,\nthen breaks down\nas v → c", xy=(t[i_d] + 0.15, h_pn[i_d]), xytext=(4.6, -1.35),
            fontsize=10.5, color=PN, va="center",
            arrowprops=dict(arrowstyle="->", color=PN, lw=1.2))
ax.text(-13.7, 2.35, "All three agree early in the inspiral", fontsize=10.5, color=MUTED)
ax.legend(loc="lower left", frameon=False, fontsize=10.5, ncol=3)
ax.text(8, -2.55, "schematic", ha="right", fontsize=9, color="#999999", style="italic")
save(fig, "fig2_pn_vs_nr_merger")

# ---------- Fig 3: regime map ----------
fig, ax = plt.subplots(figsize=(W, H))
fig.subplots_adjust(left=0.09, right=0.98, top=0.95, bottom=0.17)
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(1e-4, 1); ax.set_ylim(1e-3, 1)
ax.set_xlabel(r"strength of gravity   $GM/(rc^2)$")
ax.set_ylabel(r"speed   $v/c$")
ax.add_patch(Rectangle((1e-4, 1e-3), 0.1 - 1e-4, 1 - 1e-3, color="#FCE3C4", lw=0))
ax.add_patch(Rectangle((1e-4, 1e-3), 0.1 - 1e-4, 0.3 - 1e-3, color="#CFDDF1", lw=0))
ax.add_patch(Rectangle((0.1, 1e-3), 0.9, 1 - 1e-3, color="#E5E7EB", lw=0))
xs = np.logspace(-4, 0, 200)
ax.plot(xs, np.sqrt(xs), color=EOB, lw=2.5)
ax.annotate("", xy=(0.6, np.sqrt(0.6)), xytext=(0.2, np.sqrt(0.2)),
            arrowprops=dict(arrowstyle="-|>", color=EOB, lw=2.5, mutation_scale=16))
ax.text(1.0e-3, 0.042, r"bound orbits: $v^2 \sim GM/r$", rotation=14, color=EOB, fontsize=11,
        fontweight="bold", rotation_mode="anchor")
ax.text(1.3e-3, 0.021, "EOB follows the whole inspiral", rotation=14, color=EOB, fontsize=10,
        rotation_mode="anchor")
ax.text(1.4e-4, 1.6e-3, "Post-Newtonian\nweak field AND slow", color=PN, fontsize=11, fontweight="bold",
        va="bottom")
ax.text(1.4e-4, 0.55, "Post-Minkowskian: weak field, any speed", color=PM, fontsize=11,
        fontweight="bold", va="center")
ax.text(1.4e-4, 0.36, "(fast fly-bys, scattering; also covers the PN region)", color=PM, fontsize=10, va="center")
ax.text(0.32, 1.6e-3, "Numerical\nrelativity\nstrong field,\nmerger", color=NR, fontsize=11,
        fontweight="bold", ha="center", va="bottom")
save(fig, "fig3_regime_map")

# ---------- Fig 4: PN ----------
fig = plt.figure(figsize=(W, H))
ax1 = fig.add_axes([0.0, 0.05, 0.33, 0.9]); ax1.set_aspect("equal"); ax1.axis("off")
phi = np.linspace(0, 2 * np.pi, 400)
p, e = 1.0, 0.5
r = p / (1 + e * np.cos(phi))
ax1.plot(r * np.cos(phi), r * np.sin(phi), color="#BBBBBB", lw=1.5, ls="--")
phi2 = np.linspace(0, 3 * 2 * np.pi, 3000)
r2 = p / (1 + e * np.cos(0.9 * phi2))
ax1.plot(r2 * np.cos(phi2), r2 * np.sin(phi2), color=PN, lw=1.0)
ax1.add_patch(Circle((0, 0), 0.08, color=INK))
ax1.text(-0.5, -2.35, "Newton: closed ellipse (grey)\n1PN: the orbit precesses (blue)",
         ha="center", fontsize=10, color=MUTED, va="top")
ax1.set_xlim(-2.3, 1.3); ax1.set_ylim(-3.1, 2.1)

ax2 = fig.add_axes([0.36, 0.02, 0.63, 0.96]); ax2.axis("off")
ax2.set_xlim(0, 10); ax2.set_ylim(0, 10)
ax2.text(0, 9.4, r"$E = E_{\rm Newt}\,[\,1 + c_1\,(v/c)^2 + c_{1.5}\,(v/c)^3 + c_2\,(v/c)^4 + \dots]$",
         fontsize=13, color=INK, va="center")
rungs = [("Newton", r"$(v/c)^0$", "Kepler orbits"),
         ("1PN", r"$(v/c)^2$", "periastron precession (Mercury)"),
         ("1.5PN", r"$(v/c)^3$", "spin–orbit coupling; tails in the flux"),
         ("2PN", r"$(v/c)^4$", "spin–spin coupling"),
         ("2.5PN", r"$(v/c)^5$", "radiation reaction: the orbit shrinks")]
for i, (o, pw, phys) in enumerate(rungs):
    y = 7.6 - i * 1.55
    x = 0.0 + i * 0.35
    ax2.add_patch(FancyBboxPatch((x, y - 0.55), 1.55, 1.1, boxstyle="round,pad=0,rounding_size=0.15",
                                 color=PN, alpha=0.25 + 0.15 * i, lw=0))
    ax2.text(x + 0.78, y, o, ha="center", va="center", fontsize=12, fontweight="bold",
             color="white" if i >= 2 else INK)
    ax2.text(x + 1.8, y, pw, va="center", fontsize=12, color=INK)
    ax2.text(x + 3.2, y, phys, va="center", fontsize=11.5, color=INK)
ax2.text(0, 0.0, "Scalar-tensor: dipole radiation appears at −1PN in the flux, before the GR quadrupole.",
         fontsize=10.5, color=PM, va="bottom")
save(fig, "fig4_post_newtonian")

# ---------- Fig 5: PM ----------
fig = plt.figure(figsize=(W, H))
ax1 = fig.add_axes([0.0, 0.03, 0.5, 0.94]); ax1.set_aspect("equal"); ax1.axis("off")
x = np.linspace(-5, 5, 400)
def traj(x, b, k):
    return b + k * (np.sqrt(x**2 + 1) + x) / 2 * 0.5
y1 = 0.9 - 0.32 * (np.tanh(x * 0.9) + 1)
y2 = -y1
ax1.plot(x, y1, color=PM, lw=2.2); ax1.plot(x, y2, color=PM, lw=2.2, alpha=0.55)
ax1.add_patch(Circle((-4.6, y1[4]), 0.17, color=PM)); ax1.add_patch(Circle((-4.6, y2[4]), 0.17, color=PM, alpha=0.55))
ax1.annotate("", xy=(-4.0, y1[60]), xytext=(-4.6, y1[4]), arrowprops=dict(arrowstyle="->", color=PM))
ax1.plot([-5, 5], [0.9, 0.9], color="#BBBBBB", lw=1, ls="--")
ax1.annotate("", xy=(-3.2, 0.9), xytext=(-3.2, -0.9), arrowprops=dict(arrowstyle="<->", color=MUTED))
ax1.text(-3.05, 0, r"$b$", fontsize=14, color=MUTED, va="center")
ang = np.arctan2(y1[-1] - y1[-40], x[-1] - x[-40])
ax1.text(3.6, 0.45, r"$\chi$", fontsize=15, color=PM)
ax1.text(0, -2.1, r"$\chi = \sum_n \chi_n(v)\,\left(\frac{GM}{b\,c^2}\right)^n$", ha="center",
         fontsize=15, color=INK)
ax1.text(0, -2.85, "each term exact in velocity", ha="center", fontsize=10.5, color=MUTED)
ax1.set_xlim(-5.2, 5.2); ax1.set_ylim(-3.1, 1.8)

ax2 = fig.add_axes([0.53, 0.03, 0.46, 0.94]); ax2.axis("off")
ax2.set_xlim(0, 10); ax2.set_ylim(0, 10)
def wavy(x0, y0, y1, ax):
    yy = np.linspace(y0, y1, 200)
    ax.plot(x0 + 0.13 * np.sin((yy - y0) * 9), yy, color=PM, lw=1.3)
for row, (lab, n) in enumerate([("1PM:  G", 1), (r"2PM:  $G^2$", 2), (r"3PM:  $G^3$", 3)]):
    yb = 7.2 - row * 3.0
    ax2.plot([2.6, 9.6], [yb + 1.5, yb + 1.5], color=INK, lw=2)
    ax2.plot([2.6, 9.6], [yb, yb], color=INK, lw=2)
    for k in range(n):
        wavy(6.1 + (k - (n - 1) / 2) * 1.3, yb, yb + 1.5, ax2)
    ax2.text(0, yb + 0.75, lab, fontsize=13, fontweight="bold", color=PM, va="center")
ax2.text(6.1, 9.6, "two bodies exchanging gravitons", ha="center", fontsize=10.5, color=MUTED)
ax2.text(9.6, -0.3, "schematic", ha="right", fontsize=9, color="#999999", style="italic")
save(fig, "fig5_post_minkowskian")

# ---------- Fig 6: PN vs PM grid ----------
fig, ax = plt.subplots(figsize=(W, H))
fig.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.02)
ax.axis("off"); ax.set_xlim(-2.2, 10.5); ax.set_ylim(-0.9, 5.2)
nG, nv = 4, 6
cw, ch = 1.25, 0.95
x0, y0 = 0, 0
for a in range(1, nG + 1):
    for b in range(nv):
        x = x0 + b * cw; y = y0 + (nG - a) * ch
        pm = a == 2
        pn = a + b - 1 == 2
        col = "#FFFFFF"
        if pm and pn: col = "#C4B5FD"
        elif pm: col = "#FCD9A8"
        elif pn: col = "#BFD3EE"
        ax.add_patch(Rectangle((x, y), cw, ch, facecolor=col, edgecolor="#D1D5DB", lw=1))
        lab = (r"$G$" if a == 1 else rf"$G^{a}$") + ("" if b == 0 else (r"$v^2$" if b == 1 else rf"$v^{{{2*b}}}$"))
        ax.text(x + cw / 2, y + ch / 2, lab, ha="center", va="center", fontsize=12, color=INK)
for a in range(1, nG + 1):
    ax.text(-0.15, y0 + (nG - a) * ch + ch / 2, f"{a}PM", ha="right", va="center", fontsize=12,
            fontweight="bold", color=PM if a == 2 else MUTED)
ax.text(nv * cw / 2, nG * ch + 0.3, r"powers of velocity  →", ha="center", fontsize=11, color=MUTED)
ax.text(-1.6, nG * ch / 2, r"powers of $G$  →", rotation=-90, ha="center", va="center", fontsize=11, color=MUTED)
lx = nv * cw + 0.5
ax.add_patch(Rectangle((lx, 3.0), 0.4, 0.35, color="#FCD9A8")); ax.text(lx + 0.55, 3.17, "2PM: one row,\nall speeds", va="center", fontsize=11)
ax.add_patch(Rectangle((lx, 1.9), 0.4, 0.35, color="#BFD3EE")); ax.text(lx + 0.55, 2.07, "2PN: one diagonal,\nmixes G and v", va="center", fontsize=11)
ax.add_patch(Rectangle((lx, 0.8), 0.4, 0.35, color="#C4B5FD")); ax.text(lx + 0.55, 0.97, "in both", va="center", fontsize=11)
ax.text(0, -0.55, r"Bound orbits have $v^2 \sim GM/r$, so PN counts both together. PM keeps every power of $v$.",
        fontsize=10.5, color=MUTED)
save(fig, "fig6_pn_pm_grid")

# ---------- Fig 7: EOB ----------
fig, ax = plt.subplots(figsize=(W, H))
fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
ax.axis("off"); ax.set_xlim(0, 18); ax.set_ylim(0, 7.8); ax.set_aspect("equal")
# two-body
cx, cy = 2.4, 5.0
th = np.linspace(0, 2 * np.pi, 200)
ax.plot(cx + 1.3 * np.cos(th), cy + 1.3 * np.sin(th), color="#BBBBBB", lw=1, ls="--")
ax.plot(cx + 0.75 * np.cos(th), cy + 0.75 * np.sin(th), color="#BBBBBB", lw=1, ls="--")
ax.add_patch(Circle((cx + 0.75, cy), 0.42, color=INK)); ax.add_patch(Circle((cx - 1.3, cy), 0.28, color=INK))
ax.text(cx + 0.75, cy - 0.85, r"$m_1$", ha="center", fontsize=13); ax.text(cx - 1.3, cy - 0.7, r"$m_2$", ha="center", fontsize=13)
ax.text(cx, 2.9, "real two-body problem", ha="center", fontsize=11, color=MUTED)
ax.add_patch(FancyArrowPatch((4.4, 5.0), (6.6, 5.0), arrowstyle="-|>", mutation_scale=20, color=EOB, lw=2.5))
ax.text(5.5, 5.4, "map", ha="center", fontsize=11, color=EOB, fontweight="bold")
# effective one-body
ex, ey = 9.0, 5.0
for k, rr in enumerate([0.9, 1.3, 1.75, 2.25]):
    ax.plot(ex + rr * np.cos(th), ey + rr * 0.92 * np.sin(th), color=EOB, lw=1, alpha=0.5 - 0.1 * k)
ax.add_patch(Circle((ex, ey), 0.55, color=INK))
ax.text(ex, ey, r"$M$", ha="center", va="center", color="white", fontsize=13)
ax.plot(ex + 1.75 * np.cos(th[:150]), ey + 1.75 * 0.92 * np.sin(th[:150]), color=EOB, lw=2)
ax.add_patch(Circle((ex + 1.75 * np.cos(th[150]), ey + 1.75 * 0.92 * np.sin(th[150])), 0.18, color=EOB))
ax.text(ex - 3.9, ey - 1.9, r"$\mu = m_1 m_2 / M$", fontsize=12, color=EOB)
ax.text(ex, 2.25, "one particle in a deformed\nblack-hole spacetime", ha="center", fontsize=11, color=MUTED)
# inputs
inputs = [("Post-Newtonian", PN), ("Post-Minkowskian", PM), ("NR calibration", NR), ("BH perturbation\n(ringdown)", BH)]
for i, (lab, c) in enumerate(inputs):
    y = 6.5 - i * 1.45
    ax.add_patch(FancyBboxPatch((12.45, y - 0.5), 2.9, 1.0, boxstyle="round,pad=0,rounding_size=0.15", color=c, lw=0))
    ax.text(13.9, y, lab, ha="center", va="center", color="white", fontsize=10, fontweight="bold")
    ax.add_patch(FancyArrowPatch((12.4, y), (11.6, 5.0 + (y - 4.4) * 0.35), arrowstyle="-|>",
                                 mutation_scale=12, color=c, lw=1.4))
ax.text(13.9, 7.4, "inputs", ha="center", fontsize=10.5, color=MUTED)
ax.text(17.8, 0.75, "output: one complete waveform,\ninspiral to ringdown", fontsize=11, color=EOB,
        fontweight="bold", ha="right", va="center")
ax.text(0.3, 0.6, r"$H_{\rm EOB} = M\sqrt{1 + 2\nu\left(\frac{H_{\rm eff}}{\mu} - 1\right)}$,   $\nu = \mu/M$",
        fontsize=14, color=INK)
save(fig, "fig7_effective_one_body")
print("done")

# ---------- polarisations ----------
def pol_fig(rows, name, h_in):
    fig, axs = plt.subplots(len(rows), 5, figsize=(5.6, h_in))
    fig.subplots_adjust(left=0.2, right=0.99, top=0.9, bottom=0.02, wspace=0.05, hspace=0.15)
    th = np.linspace(0, 2 * np.pi, 16, endpoint=False)
    for r, (lab, mode, c) in enumerate(rows):
        for k in range(5):
            ax = axs[r, k]; ax.set_aspect("equal"); ax.axis("off")
            ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.5, 1.5)
            s = 0.35 * np.sin(k * np.pi / 2)
            x, y = np.cos(th), np.sin(th)
            if mode == "+":
                X, Y = x * (1 + s), y * (1 - s)
            elif mode == "x":
                X, Y = x + s * y, y + s * x
            else:
                X, Y = x * (1 + s), y * (1 + s)
            ax.plot(np.cos(np.linspace(0, 2*np.pi, 100)), np.sin(np.linspace(0, 2*np.pi, 100)),
                    color="#DDDDDD", lw=0.8)
            ax.scatter(X, Y, s=10, color=c, zorder=3)
            if r == 0:
                ax.set_title(["0", "T/4", "T/2", "3T/4", "T"][k], fontsize=9, color=MUTED)
        fig.text(0.02, 1 - (r + 0.5) / len(rows) * 0.88 - 0.1 + 0.0, lab, fontsize=11, color=c,
                 fontweight="bold", va="center")
    fig.savefig(f"{name}.png", dpi=DPI, facecolor="#FAFAFA")
    plt.close(fig)

pol_fig([("plus  +", "+", PN), ("cross  ×", "x", EOB)], "fig_pol2", 2.5)
pol_fig([("plus  +", "+", PN), ("cross  ×", "x", EOB), ("breathing", "b", PM)], "fig_pol3", 3.6)

# ---------- decorative chirp (transparent, light) ----------
fig = plt.figure(figsize=(10, 1.6))
ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
m = (t > -40) & (t < 9)
ax.plot(t[m], h[m], color="#C4B5FD", lw=1.6, alpha=0.9)
ax.set_xlim(-40, 9); ax.set_ylim(-1.15, 1.15)
fig.savefig("deco_chirp.png", dpi=DPI, transparent=True)
plt.close(fig)
print("extra done")
