"""
generar_figuras.py — Genera las figuras del cuaderno de defensa en estilo libreta casera.
Exporta PDFs vectoriales en ../assets/ cargando las fuentes locales desde ../fonts/.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import font_manager
import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent
FONTS_DIR = BASE_DIR / "fonts"
ASSETS_DIR = BASE_DIR / "assets"
ASSETS_DIR.mkdir(exist_ok=True)

for ttf in FONTS_DIR.glob("*.ttf"):
    font_manager.fontManager.addfont(str(ttf))

plt.rcParams["font.family"] = "Balsamiq Sans"
plt.rcParams["axes.edgecolor"] = "#6E655F"
plt.rcParams["axes.linewidth"] = 1.0
plt.rcParams["text.color"] = "#2D2724"
plt.rcParams["axes.labelcolor"] = "#2D2724"
plt.rcParams["xtick.color"] = "#2D2724"
plt.rcParams["ytick.color"] = "#2D2724"

C_INK = "#2D2724"
C_PENCIL = "#6E655F"
C_CARD = "#FFFDF9"
C_GRID = "#EAE4D8"
C_SAGE = "#4A7561"
C_SAGE_HI = "#D5E8DC"
C_CLAY = "#B55947"
C_CLAY_HI = "#F7D6CC"
C_BERRY = "#5E548E"
C_BERRY_HI = "#E2DDF2"
C_STICKY = "#FFF6D1"
C_OCHRE = "#996B1D"


def fig_mapa_control():
    fig, ax = plt.subplots(figsize=(10.2, 4.5))
    fig.patch.set_facecolor(C_CARD)
    ax.set_facecolor(C_CARD)
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 4.5)
    ax.axis("off")

    # Título a mano
    ax.text(5.1, 4.22, "Mapa de los 6 Sistemas de Control en FlexSim (del Source al Excel)",
            ha="center", va="center", fontsize=12.5, fontweight="bold",
            fontname="Kalam", color=C_INK)

    boxes = [
        (0.25, 2.52, 1.75, 1.42, C_BERRY_HI, C_BERRY,
         "1. Entradas\n(Sources S1–S4)",
         "OnCreation: color\nOnExit: +50 labels\nCombiner_Inicial:\ncapacidad lote"),
        (2.30, 2.52, 1.75, 1.42, C_SAGE_HI, C_SAGE,
         "2. Separators\n(Entrada_*)",
         "OnEntry: tE* + origen\n+ item.tamLote\nOnExit: pega labels\n[Mej] closeoutput"),
        (4.35, 2.52, 1.75, 1.42, C_CLAY_HI, C_CLAY,
         "3. Máquinas\n(5 Processors)",
         "OnEntry: T_Mecaniz.\nSetup: 1ª pz del lote\nMTBF: cambio*\nOnExit: sorteo QA"),
        (6.40, 2.52, 1.75, 1.42, C_STICKY, C_OCHRE,
         "4. Combiners\n(Salida_*)",
         "OnEntry: compList\nSendToPort: ruta\n[Mej] moveobject\n[Mej] openoutput"),
        (8.45, 2.52, 1.55, 1.42, C_SAGE_HI, C_SAGE,
         "5. Almacenes\n(PT + Def.)",
         "OnEntry: 38 cols\n+ tLab(t)\nOnMsg: libera\nsemana completa"),
    ]

    for x, y, w, h, fc, ec, title, body in boxes:
        rect = mpatches.FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12",
            facecolor=fc, edgecolor=ec, linewidth=1.6
        )
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h - 0.28, title, ha="center", va="center",
                fontsize=8.7, fontweight="bold", fontname="Kalam", color=C_INK)
        ax.plot([x + 0.10, x + w - 0.10], [y + h - 0.56, y + h - 0.56],
                color=ec, lw=0.8, alpha=0.6)
        ax.text(x + w / 2, y + 0.42, body, ha="center", va="center",
                fontsize=7.1, color=C_INK, linespacing=1.32)

    # Flechas entre cajas
    for x0 in [2.03, 4.08, 6.13, 8.18]:
        ax.annotate("", xy=(x0 + 0.24, 3.23), xytext=(x0, 3.23),
                    arrowprops=dict(arrowstyle="-|>", color=C_INK, lw=1.6, mutation_scale=12))

    # Bucle Fase 2 en torno (Salida -> Entrada) limpiamente por debajo de las cajas
    ax.annotate("", xy=(3.18, 2.46), xytext=(7.28, 2.46),
                arrowprops=dict(arrowstyle="-|>", color=C_CLAY, lw=1.6,
                                linestyle="--", connectionstyle="arc3,rad=-0.22", mutation_scale=12))
    ax.text(5.23, 1.56, "Bucle Fase 2 en Torno (puerto 1, sin operario)  |  Rutas selectivas por Operaciones",
            ha="center", va="center", fontsize=7.8, fontname="Kalam", color=C_CLAY, fontweight="bold")

    # Barra transversal inferior: Operarios, Tablas, Horarios, Excel
    trans = [
        (0.25, 0.28, 3.05, 0.92, "#F4F9F5", C_SAGE,
         "Tablas Globales + User Command",
         "T_Mecanizado · Tamaño_Lotes · Operaciones\nCalidadSemanal · TiemposMedidos · tLab(t)"),
        (3.55, 0.28, 3.10, 0.92, "#FDF5F2", C_CLAY,
         "Operarios + Time Tables + MTBF",
         "Load/Unload (5–10s pz / 10–25s palé)\nHorario 8–12 y 14–18 L–V · 4 MTBF"),
        (6.90, 0.28, 3.10, 0.92, "#F6F3FA", C_BERRY,
         "6. Post-proceso Excel (10 ciclos)",
         "t3_tiempos (4 420×38) → Tiempos Totales\n→ Costes (por uso vs total + IC 95%)"),
    ]
    for x, y, w, h, fc, ec, title, body in trans:
        rect = mpatches.FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.10",
            facecolor=fc, edgecolor=ec, linewidth=1.3, linestyle="-"
        )
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h - 0.22, title, ha="center", va="center",
                fontsize=8.5, fontweight="bold", fontname="Kalam", color=ec)
        ax.text(x + w / 2, y + 0.30, body, ha="center", va="center",
                fontsize=7.2, color=C_INK, linespacing=1.3)

    fig.tight_layout(pad=0.3)
    fig.savefig(ASSETS_DIR / "mapa_control_sistemas.pdf", bbox_inches="tight")
    plt.close(fig)


def fig_comparativa():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.3))
    fig.patch.set_facecolor(C_CARD)

    # Panel 1: Coste por ciclo desglosado (Base vs Mejora)
    ax = axes[0]
    ax.set_facecolor(C_CARD)
    labels = ["Base\n(5 op.)", "Mejora\n(2 op.)"]
    maq = np.array([7289, 7289])
    ops = np.array([13333, 5333])
    her = np.array([4040, 4506])
    ind = np.array([3699, 2569])
    x = np.arange(2)
    w = 0.52
    ax.bar(x, maq, w, label="Máquinas", color=C_BERRY_HI, edgecolor=C_INK, lw=1.0)
    ax.bar(x, ops, w, bottom=maq, label="Operarios", color=C_CLAY_HI, edgecolor=C_INK, lw=1.0)
    ax.bar(x, her, w, bottom=maq + ops, label="Herramientas", color=C_STICKY, edgecolor=C_INK, lw=1.0)
    ax.bar(x, ind, w, bottom=maq + ops + her, label="Indirectos 15%", color=C_SAGE_HI, edgecolor=C_INK, lw=1.0)
    totals = maq + ops + her + ind
    for xi, tot in zip(x, totals):
        ax.text(xi, tot + 750, f"{tot:,} €".replace(",", " "), ha="center", va="bottom",
                fontsize=8.5, fontweight="bold", color=C_INK)
    ax.set_title("Coste total / ciclo (4 sem.)", fontname="Kalam", fontsize=10.5, fontweight="bold", pad=8)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_ylim(0, 33500)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5, color=C_GRID)
    ax.set_axisbelow(True)
    ax.legend(fontsize=6.8, frameon=True, facecolor=C_CARD, edgecolor=C_GRID, loc="upper right")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Panel 2: Coste unitario por pieza entregada
    ax = axes[1]
    ax.set_facecolor(C_CARD)
    vals = [80.10, 52.06]
    bars = ax.bar(x, vals, w, color=[C_CLAY_HI, C_SAGE_HI], edgecolor=C_INK, lw=1.2)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 2.2, f"{v:.2f} €".replace(".", ","),
                ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=C_INK)
    ax.annotate("−35%", xy=(1.0, 62.0), xytext=(0.50, 77.0),
                ha="center", fontsize=10.5, fontweight="bold", fontname="Kalam", color=C_SAGE,
                arrowprops=dict(arrowstyle="->", color=C_SAGE, lw=1.5))
    ax.set_title("Coste / pieza apta entregada", fontname="Kalam", fontsize=10.5, fontweight="bold", pad=8)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_ylim(0, 96)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5, color=C_GRID)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Panel 3: Indicadores en % (Demanda servida, Ocup. Operarios, Inactividad)
    ax = axes[2]
    ax.set_facecolor(C_CARD)
    cats = ["Demanda\nservida", "Ocupación\noperarios", "% Coste\ninactivo"]
    v_base = [91.5, 22.0, 66.0]
    v_mej = [97.8, 62.0, 44.5]
    x3 = np.arange(len(cats))
    w3 = 0.34
    b1 = ax.bar(x3 - w3 / 2, v_base, w3, label="Base", color=C_CLAY_HI, edgecolor=C_INK, lw=1.0)
    b2 = ax.bar(x3 + w3 / 2, v_mej, w3, label="Mejora", color=C_SAGE_HI, edgecolor=C_INK, lw=1.0)
    for b in list(b1) + list(b2):
        h = b.get_height()
        ax.text(b.get_x() + b.get_width() / 2, h + 1.8, f"{h:.0f}%",
                ha="center", va="bottom", fontsize=7.5, fontweight="bold")
    ax.set_title("Indicadores clave (%)", fontname="Kalam", fontsize=10.5, fontweight="bold", pad=8)
    ax.set_xticks(x3)
    ax.set_xticklabels(cats, fontsize=7.8)
    ax.set_ylim(0, 114)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5, color=C_GRID)
    ax.set_axisbelow(True)
    ax.legend(fontsize=7.3, frameon=True, facecolor=C_CARD, edgecolor=C_GRID, loc="upper right")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout(pad=0.9)
    fig.savefig(ASSETS_DIR / "comparativa_base_mejoras.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig_mapa_control()
    fig_comparativa()
    print("Generated figures in", ASSETS_DIR)
