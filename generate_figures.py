from pathlib import Path
from itertools import product
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

out_dir = Path("/Users/quantsha/Downloads/Dream_lab/Work_daniel/Multipartite_ES_distillation/Manuscript")
out_dir.mkdir(parents=True, exist_ok=True)

# Single_satellite_QR.pdf minimalist matplotlib style
plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "font.size": 9.5,
    "axes.linewidth": 0.7,
    "axes.edgecolor": "#333333",
    "axes.grid": False,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "legend.frameon": True,
    "legend.edgecolor": "#cccccc",
    "legend.facecolor": "white",
    "legend.framealpha": 0.95,
    "legend.fontsize": 8.2,
})

BLUE = "#1f77b4"
RED = "#d62728"
ORANGE = "#ff7f0e"
GREEN = "#2ca02c"
PURPLE = "#9467bd"

# ==============================================================================
# Fig 1: Architecture Schematic (Bipartite-matched 2-panel style for N OGSs)
# ==============================================================================
PREVIEW_DIR = Path("/Users/quantsha/.gemini/antigravity/brain/bd6f82eb-da8c-46f5-8e35-cef459de53a1/scratch")


def _draw_satellite_icon(ax, cx, cy):
    for dx in [-0.95, 0.45]:
        panel = mpatches.FancyBboxPatch((cx + dx, cy - 0.16), 0.50, 0.32, boxstyle="round,pad=0.02",
                                        fc="#3b6998", ec="#162d47", lw=1.3, zorder=4)
        ax.add_patch(panel)
        for gx in [0.16, 0.33]:
            ax.plot([cx + dx + gx, cx + dx + gx], [cy - 0.16, cy + 0.16], color="#a8c6e8", lw=0.7, zorder=5)
        ax.plot([cx + dx, cx + dx + 0.50], [cy, cy], color="#a8c6e8", lw=0.7, zorder=5)
    ax.plot([cx - 0.45, cx - 0.28], [cy, cy], color="#333333", lw=2.0, zorder=3)
    ax.plot([cx + 0.28, cx + 0.45], [cy, cy], color="#333333", lw=2.0, zorder=3)
    bus = mpatches.FancyBboxPatch((cx - 0.28, cy - 0.24), 0.56, 0.48, boxstyle="round,pad=0.04",
                                  fc="#f4c542", ec="#8c6800", lw=1.6, zorder=6)
    ax.add_patch(bus)
    dish = mpatches.Wedge((cx, cy - 0.26), 0.18, 200, 340, fc="#dfe7ef", ec="#1b3a5c", lw=1.3, zorder=5)
    ax.add_patch(dish)


def _draw_ogs_icon(ax, cx, cy):
    ec, fc_dome, fc_base = "#2e7d32", "#e8f5e9", "#c8e6c9"
    base = mpatches.Rectangle((cx - 0.30, cy - 0.20), 0.60, 0.20, fc=fc_base, ec=ec, lw=1.3, zorder=4)
    ax.add_patch(base)
    dome = mpatches.Wedge((cx, cy), 0.24, 0, 180, fc=fc_dome, ec=ec, lw=1.4, zorder=4)
    ax.add_patch(dome)
    ax.plot([cx, cx + 0.08], [cy + 0.05, cy + 0.28], color=ec, lw=2.8, solid_capstyle="round", zorder=5)


fig, ax = plt.subplots(figsize=(11.4, 4.8))
ax.set_xlim(0, 11.4)
ax.set_ylim(-0.10, 4.75)
ax.axis("off")

ax.text(0.15, 4.50, "(a)", ha="left", va="center", fontsize=12.5, fontweight="bold")

sat_cx, sat_cy = 2.70, 3.65
_draw_satellite_icon(ax, sat_cx, sat_cy)
ax.text(sat_cx, 4.18, r"LEO Satellite Hub: Memories $(S_1, S_2, \ldots, S_N)$",
        ha="center", va="center", fontsize=9.0, fontweight="bold", color="#1b3a5c")

ogs_x = [0.75, 2.30, 4.65]
ogs_y = 1.30
ogs_labels = [r"$\mathrm{OGS}_1$ ($G_1$)", r"$\mathrm{OGS}_2$ ($G_2$)", r"$\mathrm{OGS}_N$ ($G_N$)"]
arm_labels = [
    (1.12, 2.70, 50, r"LoS: $t_1, n_1$ ($\theta_1, F_1$)"),
    (2.42, 2.52, 82, r"$t_2, n_2$ ($\theta_2, F_2$)"),
    (4.12, 2.66, -48, r"LoS: $t_N, n_N$ ($\theta_N, F_N$)"),
]

for idx, (gx, lbl, (lx, ly, rot, albl)) in enumerate(zip(ogs_x, ogs_labels, arm_labels)):
    _draw_ogs_icon(ax, gx, ogs_y)
    ax.text(gx, ogs_y - 0.36, lbl, ha="center", va="center", fontsize=8.4, fontweight="bold", color="#1b5e20")
    sx = sat_cx + (idx - 1) * 0.16
    ax.annotate("", xy=(gx + (0.04 if idx == 0 else (-0.04 if idx == 2 else 0)), ogs_y + 0.32),
                xytext=(sx, sat_cy - 0.42),
                arrowprops=dict(arrowstyle="<->", color="#2b5c8f", lw=1.6))
    ax.text(lx, ly, albl, fontsize=7.9, color="#1b3a5c", rotation=rot, ha="center", va="center")

ax.text(3.48, ogs_y + 0.02, r"$\cdots$", fontsize=16, fontweight="bold", color="#2e7d32", ha="center", va="center")

# Ground-distance separation annotations (> 200 km)
ax.annotate("", xy=(0.82, 0.72), xytext=(2.23, 0.72),
            arrowprops=dict(arrowstyle="<->", color="#546e7a", lw=1.1, ls="--"))
ax.text(1.52, 0.56, r"$d_{12} > 200\,\mathrm{km}$", ha="center", va="center", fontsize=7.6, color="#37474f")

ax.annotate("", xy=(2.37, 0.72), xytext=(4.58, 0.72),
            arrowprops=dict(arrowstyle="<->", color="#546e7a", lw=1.1, ls="--"))
ax.text(3.48, 0.56, r"$d_{ij} > 200\,\mathrm{km}$", ha="center", va="center", fontsize=7.6, color="#37474f")

# Multipartite target banner
res_box = mpatches.FancyBboxPatch((0.35, 0.02), 4.70, 0.38, boxstyle="round,pad=0.05",
                                  facecolor="#fdecea", edgecolor="#c62828", lw=1.4)
ax.add_patch(res_box)
ax.text(2.70, 0.21, r"Shared $N$-Party State: $|\mathrm{GHZ}_N\rangle,\; |C_N\rangle,\; |W_N\rangle,\; |D_N^{(k)}\rangle$",
        ha="center", va="center", fontsize=8.3, fontweight="bold", color="#b71c1c")

ax.plot([5.40, 5.40], [0.05, 4.55], color="#cccccc", lw=1.1, ls="--")
ax.text(5.65, 4.50, "(b)", ha="left", va="center", fontsize=12.5, fontweight="bold")

strat_y = [3.55, 2.22, 0.89]
strat_titles = [
    "1. DtS (Distill-then-Swap)",
    "2. StD (Swap-then-Distill)",
    "3. JSD (Joint Swap-and-Distill)"
]
strat_desc = [
    "Distill each arm $i=1\\ldots N$ locally (Procrustean / DEJMPS)\n"
    r"$\rightarrow$ $N$-qubit swap at Satellite. Optimal Werner $F_{\mathrm{out}}$.",
    "Project $(S_1,\\ldots,S_N)$ onto $N$-qubit basis at Satellite first\n"
    r"$\rightarrow$ Pauli corr. + distill at OGSs $(G_1,\ldots,G_N)$.",
    "Single generalized POVM $\\{E_k, E_{\\mathrm{fail}}\\}$ on $(S_1,\\ldots,S_N)$\n"
    r"$\rightarrow$ Zero OGS filters; exponential gain over sync DtS."
]
strat_fc = ["#eef4fb", "#fdf3e7", "#edf7ed"]
strat_ec = ["#4c72b0", "#dd8452", "#55a868"]

for y, title, desc, fc, ec in zip(strat_y, strat_titles, strat_desc, strat_fc, strat_ec):
    box = mpatches.FancyBboxPatch((5.65, y - 0.50), 5.55, 1.00, boxstyle="round,pad=0.07",
                                  fc=fc, ec=ec, lw=1.5)
    ax.add_patch(box)
    ax.text(5.83, y + 0.26, title, ha="left", va="center", fontsize=9.5, fontweight="bold", color="#222222")
    ax.text(5.83, y - 0.14, desc, ha="left", va="center", fontsize=8.2, color="#333333")

fig.savefig(out_dir / "fig1_architecture.pdf", bbox_inches="tight")
fig.savefig(out_dir / "fig1_architecture.png", dpi=300, bbox_inches="tight")
fig.savefig(PREVIEW_DIR / "preview_N_fig1.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ==============================================================================
# Helper functions
# ==============================================================================
def p_ghz_jsd(N, th):
    c, s = np.cos(th), np.sin(th)
    tot = 0.0
    for nb in product([0, 1], repeat=N-1):
        k = sum(nb)
        a0 = (c**(N - k)) * (s**k)
        a1 = (s**(N - k)) * (c**k)
        tot += 2.0 * min(a0**2, a1**2)
    return tot

def p_dts_sync(N, th):
    return (2.0 * np.sin(th)**2)**N

def f_fallback_ghz(N, th):
    c, s = np.cos(th), np.sin(th)
    tot = 0.0
    for nb in product([0, 1], repeat=N-1):
        k = sum(nb)
        a0 = (c**(N - k)) * (s**k)
        a1 = (s**(N - k)) * (c**k)
        tot += 0.5 * ((a0 + a1)**2)
    return tot

# ==============================================================================
# Fig 2: Explicit N=3 vs N=4 Analytical Comparison + GHZ_N vs N across theta
# ==============================================================================
thetas = np.linspace(0.15, np.pi/4, 200)
fig, axes = plt.subplots(1, 3, figsize=(12.6, 3.4))

# (a) Single-copy success probability
axes[0].plot(thetas, [p_ghz_jsd(3, t) for t in thetas], color=BLUE, lw=1.6, label="$N=3$ JSD / StD")
axes[0].plot(thetas, [p_dts_sync(3, t) for t in thetas], color=BLUE, ls="--", lw=1.4, label="$N=3$ DtS Sync ($8\\sin^6\\theta$)")
axes[0].plot(thetas, [p_ghz_jsd(4, t) for t in thetas], color=RED, lw=1.6, label="$N=4$ JSD / StD")
axes[0].plot(thetas, [p_dts_sync(4, t) for t in thetas], color=RED, ls="--", lw=1.4, label="$N=4$ DtS Sync ($16\\sin^8\\theta$)")
axes[0].set_xlabel("Link parameter $\\theta$ (rad)")
axes[0].set_ylabel("Single-copy success probability")
axes[0].set_title("(a) $N=3$ and $N=4$ single-copy prob.", fontsize=9.5, pad=6)
axes[0].legend(loc="upper left", fontsize=7.6)

# (b) Finite-M fallback fidelity at theta = 30 deg
M_vals = np.arange(2, 26)
th0 = np.pi/6
for N, col, lbl in [(3, BLUE, "$N=3$"), (4, RED, "$N=4$")]:
    pj = p_ghz_jsd(N, th0)
    pd = p_dts_sync(N, th0)
    ffb = f_fallback_ghz(N, th0)
    axes[1].plot(M_vals, 1 - ((1 - pj)**(M_vals - 1))*(1 - ffb), color=col, lw=1.6, label=f"{lbl} JSD / StD")
    axes[1].plot(M_vals, 1 - ((1 - pd)**(M_vals - 1))*(1 - ffb), color=col, ls="--", lw=1.4, label=f"{lbl} DtS Sync")
axes[1].set_xlabel("Number of rounds $M$")
axes[1].set_ylabel("Average fidelity $F(M)$")
axes[1].set_title("(b) Finite-$M$ fallback fidelity ($\\theta=30^\\circ$)", fontsize=9.5, pad=6)
axes[1].legend(loc="lower right", fontsize=7.8)

# (c) Single-copy GHZ_N success probability vs N across multiple theta
N_sweep = np.arange(3, 11)
for deg, col, mk in [(40, GREEN, "^"), (30, BLUE, "o"), (15, RED, "s")]:
    th_r = np.radians(deg)
    axes[2].semilogy(N_sweep, [p_ghz_jsd(N, th_r) for N in N_sweep], color=col, marker=mk, ms=4.0, lw=1.6,
                     label=f"JSD / StD ($\\theta={deg}^\\circ$)")
    axes[2].semilogy(N_sweep, [p_dts_sync(N, th_r) for N in N_sweep], color=col, marker=mk, ms=3.5, ls="--", lw=1.3, alpha=0.85,
                     label=f"DtS Sync ($\\theta={deg}^\\circ$)")
axes[2].set_xticks(N_sweep)
axes[2].set_xlabel("Number of ground stations $N$")
axes[2].set_ylabel("Single-copy $\\mathrm{GHZ}_N$ success prob.")
axes[2].set_title("(c) Single-copy $\\mathrm{GHZ}_N$ prob. vs. $N$", fontsize=9.5, pad=6)
axes[2].legend(loc="lower left", fontsize=6.8, ncol=1)

plt.tight_layout()
fig.savefig(out_dir / "fig2_N2_N3_comparison.pdf", bbox_inches="tight")
fig.savefig(PREVIEW_DIR / "preview_N_fig2.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ==============================================================================
# Fig 3: General N-OGS Scaling (N=3..10): Dicke vs W vs GHZ
# ==============================================================================
N_vals_mp = np.arange(3, 11)
th0 = np.pi/6
c0, s0 = np.cos(th0), np.sin(th0)

p_dts = [p_dts_sync(N, th0) for N in N_vals_mp]
p_g = [p_ghz_jsd(N, th0) for N in N_vals_mp]
p_w = [N*(c0**(2*(N-1)))*(s0**2) + N*(s0**(2*(N-1)))*(c0**2) for N in N_vals_mp]
p_d = [1.0 - (c0**(2*N) + s0**(2*N)) for N in N_vals_mp]

m_dts = [1 + int(np.ceil(np.log(1e-4)/np.log(1 - p))) for p in p_dts]
m_g = [1 + int(np.ceil(np.log(1e-4)/np.log(1 - p))) for p in p_g]
m_w = [1 + int(np.ceil(np.log(1e-4)/np.log(1 - p))) for p in p_w]

fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.4))
axes[0].semilogy(N_vals_mp, p_d, marker="^", ms=4.5, lw=1.6, color=PURPLE, label="All Dicke ($k=1\\ldots N-1$, $N\\geq 3$)")
axes[0].semilogy(N_vals_mp, p_w, marker="D", ms=4.0, lw=1.6, ls="-.", color=GREEN, label="$N$-qubit W ($N\\geq 3$)")
axes[0].semilogy(N_vals_mp, p_g, marker="o", ms=4.5, lw=1.6, color=BLUE, label="$N$-qubit GHZ (JSD, $N\\geq 3$)")
axes[0].semilogy(N_vals_mp, p_dts, marker="s", ms=4.2, lw=1.6, ls="--", color=RED, label="$N$-qubit GHZ (Sync. DtS)")
axes[0].set_xlabel("Number of ground stations $N$")
axes[0].set_ylabel("Single-round success probability")
axes[0].set_title("(a) Probability scaling with $N$ ($\\theta=30^\\circ$)", fontsize=9.5, pad=6)
axes[0].legend(loc="lower left", fontsize=7.2)

axes[1].semilogy(N_vals_mp, m_dts, marker="s", ms=4.2, lw=1.6, ls="--", color=RED, label="$N$-qubit GHZ (Sync. DtS)")
axes[1].semilogy(N_vals_mp, m_g, marker="o", ms=4.5, lw=1.6, color=BLUE, label="$N$-qubit GHZ (JSD, $N\\geq 3$)")
axes[1].semilogy(N_vals_mp, m_w, marker="D", ms=4.0, lw=1.6, ls="-.", color=GREEN, label="$N$-qubit W ($N\\geq 3$)")
axes[1].set_xlabel("Number of ground stations $N$")
axes[1].set_ylabel("Minimum rounds $M_{\\min}$ ($1-F\\leq 10^{-4}$)")
axes[1].set_title("(b) Finite-round overhead vs. $N$", fontsize=9.5, pad=6)
axes[1].legend(loc="upper left", fontsize=7.4)

plt.tight_layout()
fig.savefig(out_dir / "fig3_N_scaling.pdf", bbox_inches="tight")
fig.savefig(PREVIEW_DIR / "preview_N_fig3.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ==============================================================================
# Fig 4: Memory Dephasing (N=4) + Depolarizing Werner N=3 Comparison
# ==============================================================================
# (a) Memory dephasing analytical curves
gammas = np.linspace(0, 0.25, 100)
# N=4 Cluster: product of (1 - lam(3-i)) across i=0..3
f_c4_mem = np.ones_like(gammas)
for i in range(4):
    lam_i = 0.5 * (1.0 - np.exp(-(3 - i) * gammas))
    f_c4_mem *= (1.0 - lam_i)
# N=4 GHZ: average over 4 Z errors: parity-even flips preserve GHZ
# Exact 4-qubit independent Z-dephasing survival on GHZ_4: 0.5*(1 + prod_i (1 - 2*lam_i))
prod_z = np.ones_like(gammas)
for i in range(4):
    prod_z *= np.exp(-(3 - i) * gammas)
f_ghz4_mem = 0.5 * (1.0 + prod_z)

# N=4 W_4 and Dicke D_4^(2): exact sum over all 2^4 Z-error strings
w4_basis = [x for x in product([0, 1], repeat=4) if sum(x) == 1]
d42_basis = [x for x in product([0, 1], repeat=4) if sum(x) == 2]
f_w4_mem = np.zeros_like(gammas)
f_d42_mem = np.zeros_like(gammas)
lams_4 = [0.5 * (1.0 - np.exp(-(3 - i) * gammas)) for i in range(4)]
for e in product([0, 1], repeat=4):
    p_e = np.ones_like(gammas)
    for i in range(4):
        p_e *= lams_4[i] if e[i] else (1.0 - lams_4[i])
    ov_w4 = (sum((-1) ** sum(ei * xi for ei, xi in zip(e, x)) for x in w4_basis) / len(w4_basis)) ** 2
    ov_d42 = (sum((-1) ** sum(ei * xi for ei, xi in zip(e, x)) for x in d42_basis) / len(d42_basis)) ** 2
    f_w4_mem += p_e * ov_w4
    f_d42_mem += p_e * ov_d42

# (b) N=3 Asymmetric Werner Satellite-Fiber (F_fib = 0.95)
I2 = np.eye(2, dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
Rx_pos = np.array([[1, -1j], [-1j, 1]], dtype=complex) / np.sqrt(2)
Rx_neg = np.array([[1, 1j], [1j, 1]], dtype=complex) / np.sqrt(2)
CNOT = np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]], dtype=complex)
k0, k1 = np.array([1,0],dtype=complex), np.array([0,1],dtype=complex)
Pp = (np.kron(k0,k0)+np.kron(k1,k1))/np.sqrt(2)
GHZ3 = (np.kron(np.kron(k0,k0),k0) + np.kron(np.kron(k1,k1),k1))/np.sqrt(2)

def werner(F):
    p = (4*F-1)/3
    return p*np.outer(Pp,Pp.conj()) + ((1-p)/4)*np.eye(4,dtype=complex)

def swap3(r1, r2, r3):
    r6 = np.kron(np.kron(r1, r2), r3).reshape([2]*12)
    perm = [0,2,4,1,3,5]
    rb = np.transpose(r6, perm + [x+6 for x in perm]).reshape(8,8,8,8)
    ra = np.einsum('i,aibj,j->ab', GHZ3.conj(), rb, GHZ3)
    return ra / np.real(np.trace(ra))

def dejmps(rho):
    U = np.kron(Rx_neg, Rx_pos)
    rr = U @ rho @ U.conj().T
    r4 = np.transpose(np.kron(rr, rr).reshape([2]*8), [0,2,1,3, 4,6,5,7]).reshape(16,16)
    bc = np.kron(CNOT, CNOT)
    r4c = np.transpose((bc @ r4 @ bc.conj().T).reshape([2]*8), [0,2,1,3, 4,6,5,7]).reshape(4,4,4,4)
    Pk = np.outer(np.kron(k0,k0), np.kron(k0,k0)) + np.outer(np.kron(k1,k1), np.kron(k1,k1))
    ro = np.einsum('ij,aibj->ab', Pk, r4c)
    return ro / np.real(np.trace(ro))

def p1_rec(r3):
    r6 = np.transpose(np.kron(r3, r3).reshape([2]*12), [0,3,1,4,2,5, 6,9,7,10,8,11]).reshape(64,64)
    uc = np.kron(np.kron(CNOT, CNOT), CNOT)
    r6b = np.transpose((uc @ r6 @ uc.conj().T).reshape([2]*12), [0,2,4,1,3,5, 6,8,10,7,9,11]).reshape(8,8,8,8)
    v0, v1 = np.kron(np.kron(k0,k0),k0), np.kron(np.kron(k1,k1),k1)
    Pk = np.outer(v0,v0) + np.outer(v1,v1)
    ro = np.einsum('ij,aibj->ab', Pk, r6b)
    return ro / np.real(np.trace(ro))

F_sat_v = np.linspace(0.55, 0.90, 25)
rfib = werner(0.95)
rfib_d = dejmps(rfib)
f_raw_a, f_sat_a, f_full_a, f_std_a = [], [], [], []
for Fs in F_sat_v:
    rs = werner(Fs)
    rr = swap3(rs, rfib, rfib)
    f_raw_a.append(np.real(GHZ3.conj() @ rr @ GHZ3))
    rsd = dejmps(rs)
    f_sat_a.append(np.real(GHZ3.conj() @ swap3(rsd, rfib, rfib) @ GHZ3))
    f_full_a.append(np.real(GHZ3.conj() @ swap3(rsd, rfib_d, rfib_d) @ GHZ3))
    f_std_a.append(np.real(GHZ3.conj() @ p1_rec(rr) @ GHZ3))

fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.2))
axes[0].plot(gammas, f_w4_mem, lw=1.6, ls="-.", color=ORANGE, label="$N=4$ $|W_4\\rangle$ (JSD)")
axes[0].plot(gammas, f_ghz4_mem, lw=1.6, ls="--", color=RED, label="$N=4$ GHZ$_4$ (JSD)")
axes[0].plot(gammas, f_d42_mem, lw=1.6, ls=(0, (3, 1, 1, 1)), color=PURPLE, label="$N=4$ Dicke $|D_4^{(2)}\\rangle$ (JSD)")
axes[0].axhline(0.5, color="#555555", ls=":", lw=1.0)
axes[0].set_ylim(0.40, 1.02)
axes[0].set_xlabel("Memory dephasing per hop $\\gamma = \\Delta t / \\tau_{\\mathrm{mem}}$")
axes[0].set_ylabel("Output fidelity $F_{\\mathrm{out}}$")
axes[0].set_title("(a) Satellite memory dephasing impact", fontsize=9.5, pad=6)
axes[0].legend(loc="lower left", fontsize=7.3)

axes[1].plot(F_sat_v, f_raw_a, color="#777777", ls=":", lw=1.3, label="Raw Swap (3 pairs)")
axes[1].plot(F_sat_v, f_sat_a, color=GREEN, lw=1.6, label="Sat-only DtS (4 pairs)")
axes[1].plot(F_sat_v, f_full_a, color=BLUE, ls="--", lw=1.6, label="Full DtS (6 pairs)")
axes[1].plot(F_sat_v, f_std_a, color=ORANGE, ls="-.", lw=1.4, label="StD-$P_1$ (6 pairs)")
axes[1].axhline(0.5, color="#555555", ls=":", lw=1.0)
axes[1].set_xlabel("Satellite link Werner fidelity $F_{\\mathrm{sat}}$ ($F_{\\mathrm{fib}}=0.95$)")
axes[1].set_ylabel("Output GHZ fidelity $F_{\\mathrm{out}}$")
axes[1].set_title("(b) Asymmetric Werner star network ($N=3$)", fontsize=9.5, pad=6)
axes[1].legend(loc="lower right")

plt.tight_layout()
fig.savefig(out_dir / "fig4_memory_dephasing.pdf", bbox_inches="tight")
fig.savefig("/Users/quantsha/.gemini/antigravity/brain/bd6f82eb-da8c-46f5-8e35-cef459de53a1/scratch/preview_N_fig4.png", dpi=180, bbox_inches="tight")
plt.close(fig)

# ==============================================================================
# Fig 5: Adaptive Satellite JSD Optimizer (Constrained Quality Floor)
# ==============================================================================
scenarios = [
    "1. Pure Skew\n(0.25, 0.45, $\\pi/4$)",
    "2. Photon Loss\n($r=0.35, 0.05, 0.05$)",
    "3. Depolarizing\n($F=0.78, 0.92, 0.95$)",
    "4. Skew + Memory\n($\\theta=0.45, \\gamma=0.08$)"
]
ncond_data = {
    "GHZ-Proj":         [0.18777, 0.30847, 0.22673, 0.18905],
    "GHZ-JSD":          [0.50000, 0.28645, 0.22673, 0.39331],
    "Pauli-W-Swap":     [0.15610, 0.28228, 0.20856, 0.19800],
    "Variational-POVM": [0.40000, 0.30847, 0.22702, 0.40000],
}
psucc_data = {
    "GHZ-Proj":         [1.00000, 1.00000, 1.00000, 1.00000],
    "GHZ-JSD":          [0.12242, 0.82586, 1.00000, 0.18768],
    "Pauli-W-Swap":     [1.00000, 1.00000, 1.00000, 1.00000],
    "Variational-POVM": [0.14514, 1.00000, 1.00000, 0.14520],
}
floors = [0.40, 0.25, 0.225, 0.40]
cols = ["#1f77b4", "#ff7f0e", "#66c2a5", "#4b2c71"]
hatches = ["", "///", "...", "\\\\\\"]
x = np.arange(len(scenarios))
w = 0.18

plt.rcParams["hatch.linewidth"] = 0.65
fig, axes = plt.subplots(2, 1, figsize=(8.2, 5.2), sharex=True)
for idx, (m, c, h) in enumerate(zip(ncond_data.keys(), cols, hatches)):
    axes[0].bar(
        x + (idx - 1.5) * w,
        ncond_data[m],
        w,
        color=c,
        hatch=h,
        edgecolor="#222222",
        lw=0.6,
        label=m,
    )
    axes[1].bar(
        x + (idx - 1.5) * w,
        psucc_data[m],
        w,
        color=c,
        hatch=h,
        edgecolor="#222222",
        lw=0.6,
    )

for xi, fl in zip(x, floors):
    axes[0].hlines(fl, xi - 2.2 * w, xi + 2.2 * w, colors="#111111", linestyles="--", lw=1.1,
                   label="Quality floor $\\mathcal{N}_{\\mathrm{floor}}$" if xi == 0 else None)

axes[0].set_ylim(0, 0.56)
axes[0].set_ylabel("Conditional GME $\\mathcal{N}_{\\mathrm{cond}}$")
axes[0].set_title("(a) Adaptive Satellite JSD Optimizer: Conditional GME Negativity", fontsize=9.5, pad=6)
axes[0].legend(ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.40), fontsize=7.8, columnspacing=1.0, handletextpad=0.5)

axes[1].set_ylim(0, 1.12)
axes[1].set_ylabel("Acceptance probability $P_{\\mathrm{succ}}$")
axes[1].set_title("(b) Corresponding Acceptance Probability $P_{\\mathrm{succ}}$", fontsize=9.5, pad=5)
axes[1].set_xticks(x)
axes[1].set_xticklabels(scenarios, fontsize=8.5)

plt.tight_layout()
fig.savefig(out_dir / "fig5_adaptive_jsd.pdf", bbox_inches="tight")
fig.savefig("/Users/quantsha/.gemini/antigravity/brain/bd6f82eb-da8c-46f5-8e35-cef459de53a1/scratch/preview_N_fig5.png", dpi=180, bbox_inches="tight")
plt.close(fig)

# ==============================================================================
# Fig 6: Pure-State N=3 Asymmetric Contour Maps & Strategy Recommendation
# ==============================================================================
from matplotlib.colors import ListedColormap

def p_ghz3_asym(t1, t2, t3):
    c1, s1 = np.cos(t1), np.sin(t1)
    c2, s2 = np.cos(t2), np.sin(t2)
    c3, s3 = np.cos(t3), np.sin(t3)
    tot = 0.0
    for n in [0, 1]:
        for p in [0, 1]:
            a0 = c1 * (c2 if n == 0 else s2) * (c3 if p == 0 else s3)
            a1 = s1 * (s2 if n == 0 else c2) * (s3 if p == 0 else c3)
            tot += 2.0 * min(a0 ** 2, a1 ** 2)
    return tot

def p_w3_asym(t1, t2, t3):
    c1, s1 = np.cos(t1), np.sin(t1)
    c2, s2 = np.cos(t2), np.sin(t2)
    c3, s3 = np.cos(t3), np.sin(t3)
    w1 = [c1 * c2 * s3, c1 * s2 * c3, s1 * c2 * c3]
    w2 = [c1 * s2 * s3, s1 * c2 * s3, s1 * s2 * c3]
    return 3.0 * min(a ** 2 for a in w1) + 3.0 * min(a ** 2 for a in w2)

t_grid = np.linspace(0.15, np.pi / 4, 120)
T2, T3 = np.meshgrid(t_grid, t_grid)
t1_0 = np.pi / 6

P_ghz_g = np.vectorize(lambda a, b: p_ghz3_asym(t1_0, a, b))(T2, T3)
P_dts_ghz = np.vectorize(lambda a, b: 8.0 * (np.sin(t1_0) ** 2) * (np.sin(a) ** 2) * (np.sin(b) ** 2))(T2, T3)
Ratio_ghz = P_ghz_g / P_dts_ghz

P_w3_g = np.vectorize(lambda a, b: p_w3_asym(t1_0, a, b))(T2, T3)
P_dts_w3 = np.vectorize(lambda a, b: 6.0 * (np.sin(t1_0) ** 2) * (np.sin(a) ** 2) * (np.sin(b) ** 2))(T2, T3)
Ratio_w3 = P_w3_g / P_dts_w3

fig, axes = plt.subplots(1, 3, figsize=(13.2, 3.6))

cf0 = axes[0].contourf(T2, T3, np.clip(Ratio_ghz, 1.0, 20.0), levels=np.linspace(1.0, 20.0, 20), cmap="plasma", extend="max")
cs0 = axes[0].contour(T2, T3, Ratio_ghz, levels=[1.5, 2.5, 5.0, 10.0, 15.0], colors="white", linewidths=0.9)
axes[0].clabel(cs0, inline=True, fontsize=7.5, fmt="%.1fx")
plt.colorbar(cf0, ax=axes[0], label=r"$P_{\mathrm{JSD}}/P_{\mathrm{DtS}}^{\mathrm{sync}}$")
axes[0].set_xlabel(r"$\theta_2$ (rad)")
axes[0].set_ylabel(r"$\theta_3$ (rad)")
axes[0].set_title(r"(a) $\mathrm{GHZ}_3$ JSD gain", fontsize=9.5, pad=6)

cf1 = axes[1].contourf(T2, T3, np.clip(Ratio_w3, 1.0, 30.0), levels=np.linspace(1.0, 30.0, 20), cmap="viridis", extend="max")
cs1 = axes[1].contour(T2, T3, Ratio_w3, levels=[2.0, 4.0, 6.0, 12.0, 20.0], colors="white", linewidths=0.9)
axes[1].clabel(cs1, inline=True, fontsize=7.5, fmt="%.0fx")
plt.colorbar(cf1, ax=axes[1], label=r"$P_{\mathrm{JSD}}^{W_3}/P_{\mathrm{DtS}}^{W_3,\mathrm{sync}}$")
axes[1].set_xlabel(r"$\theta_2$ (rad)")
axes[1].set_ylabel(r"$\theta_3$ (rad)")
axes[1].set_title(r"(b) $W_3$ / $D_3^{(2)}$ JSD gain", fontsize=9.5, pad=6)

w_wins = (P_w3_g > P_ghz_g).astype(int)
cmap_pure = ListedColormap(["#4c72b0", "#55a868"])
axes[2].contourf(T2, T3, w_wins, levels=[-0.5, 0.5, 1.5], cmap=cmap_pure, alpha=0.75)
P_best_pure = np.maximum(P_w3_g, P_ghz_g)
cs2 = axes[2].contour(T2, T3, P_best_pure, levels=[0.1, 0.2, 0.35, 0.5, 0.65], colors="black", linewidths=0.9)
axes[2].clabel(cs2, inline=True, fontsize=7.5, fmt="%.2f")
axes[2].set_xlabel(r"$\theta_2$ (rad)")
axes[2].set_ylabel(r"$\theta_3$ (rad)")
axes[2].set_title(r"(c) Pure-state JSD recommendation ($\theta_1=\pi/6$)", fontsize=9.5, pad=6)
axes[2].legend(handles=[
    mpatches.Patch(facecolor="#55a868", alpha=0.75, label=r"JSD: $W_3 / D_3^{(2)}$ max $P_{\mathrm{succ}}$"),
    mpatches.Patch(facecolor="#4c72b0", alpha=0.75, label=r"JSD: $\mathrm{GHZ}_3$ max $P_{\mathrm{succ}}$"),
], loc="lower right", fontsize=7.4)

plt.tight_layout()
fig.savefig(out_dir / "fig6_pure_contours.pdf", bbox_inches="tight")
fig.savefig(PREVIEW_DIR / "preview_N_fig6.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ==============================================================================
# Fig 7: Mixed Werner N=3 Contours & Strategy Recommendation Map (F_target=0.70)
# ==============================================================================
f_grid = np.linspace(0.60, 0.99, 70)
FS, FO = np.meshgrid(f_grid, f_grid)
F_raw_g = np.zeros_like(FS)
F_jsd_g = np.zeros_like(FS)
F_bn_g = np.zeros_like(FS)
F_full_g = np.zeros_like(FS)

for i in range(len(f_grid)):
    for j in range(len(f_grid)):
        rs = werner(FS[i, j])
        ro = werner(FO[i, j])
        rsd = dejmps(rs)
        rod = dejmps(ro)
        rr = swap3(rs, ro, ro)
        F_raw_g[i, j] = np.real(GHZ3.conj() @ rr @ GHZ3)
        F_jsd_g[i, j] = np.real(GHZ3.conj() @ p1_rec(rr) @ GHZ3)
        if FS[i, j] <= FO[i, j]:
            F_bn_g[i, j] = np.real(GHZ3.conj() @ swap3(rsd, ro, ro) @ GHZ3)
        else:
            F_bn_g[i, j] = np.real(GHZ3.conj() @ swap3(rs, rod, rod) @ GHZ3)
        F_full_g[i, j] = np.real(GHZ3.conj() @ swap3(rsd, rod, rod) @ GHZ3)

F_target = 0.65
regime = np.full_like(FS, 4, dtype=int)  # 4: Multi-round DtS
regime[F_full_g >= F_target] = 3         # 3: Full DtS (6 pairs)
regime[F_bn_g >= F_target] = 2           # 2: Bottleneck DtS (4 pairs)
regime[F_jsd_g >= F_target] = 1          # 1: 2-Copy JSD (1 swap)
regime[F_raw_g >= F_target] = 0          # 0: Raw Swap (3 pairs)

fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.6))

diff_g = F_full_g - F_jsd_g
cf_w0 = axes[0].contourf(FS, FO, diff_g, levels=18, cmap="RdYlGn")
cs_w0 = axes[0].contour(FS, FO, F_raw_g, levels=[0.50], colors="black", linestyles="--", linewidths=1.3)
axes[0].clabel(cs_w0, fmt=r"$F_{\mathrm{raw}}=0.50$", fontsize=7.8)
plt.colorbar(cf_w0, ax=axes[0], label=r"$F_{\mathrm{DtS}}^{\mathrm{full}} - F_{\mathrm{JSD}}$")
axes[0].set_xlabel(r"Link $G_1 S_1$ fidelity $F_1$")
axes[0].set_ylabel(r"Links $G_2 S_2, G_3 S_3$ fidelity $F_{2,3}$")
axes[0].set_title(r"(a) Fidelity gain $F_{\mathrm{DtS}}^{\mathrm{full}} - F_{\mathrm{JSD}}$ ($N=3$ $\mathrm{GHZ}_3$)", fontsize=9.3, pad=6)

cmap_w = ListedColormap(["#4c72b0", "#55a868", "#8172b3", "#dd8452", "#c44e52"])
axes[1].contourf(FS, FO, regime, levels=[-0.5, 0.5, 1.5, 2.5, 3.5, 4.5], cmap=cmap_w, alpha=0.85)
axes[1].set_xlabel(r"Link $G_1 S_1$ fidelity $F_1$")
axes[1].set_ylabel(r"Links $G_2 S_2, G_3 S_3$ fidelity $F_{2,3}$")
axes[1].set_title(r"(b) Strategy recommendation map ($F_{\mathrm{target}}=0.65$)", fontsize=9.3, pad=6)
axes[1].legend(handles=[
    mpatches.Patch(facecolor="#4c72b0", alpha=0.85, label="Raw Swap (3 pairs)"),
    mpatches.Patch(facecolor="#55a868", alpha=0.85, label="2-Copy JSD (1 swap)"),
    mpatches.Patch(facecolor="#8172b3", alpha=0.85, label="Bottleneck DtS"),
    mpatches.Patch(facecolor="#dd8452", alpha=0.85, label="Full DtS (6 pairs)"),
    mpatches.Patch(facecolor="#c44e52", alpha=0.85, label="Multi-round DtS ($k\\geq 2$)"),
], loc="lower left", fontsize=7.2)

plt.tight_layout()
fig.savefig(out_dir / "fig7_werner_contours.pdf", bbox_inches="tight")
fig.savefig(PREVIEW_DIR / "preview_N_fig7.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print("Generated all 7 PDF figures successfully in", out_dir)
