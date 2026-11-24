"""Genera las capturas del README a partir de los CSV de outputs/."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ret = pd.read_csv("outputs/02_cohort_retention.csv")
pivot = ret.pivot(index="cohort_month", columns="month_number", values="retention_pct").iloc[-14:-2]
fig, ax = plt.subplots(figsize=(10, 5.5))
im = ax.imshow(pivot.values, cmap="Blues", aspect="auto", vmin=0, vmax=100)
ax.set_xticks(range(pivot.shape[1]), pivot.columns)
ax.set_yticks(range(pivot.shape[0]), pivot.index)
for i in range(pivot.shape[0]):
    for j in range(pivot.shape[1]):
        v = pivot.values[i, j]
        if pd.notna(v):
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=7,
                    color="white" if v > 55 else "#1f2937")
ax.set_xlabel("Meses desde la primera compra"); ax.set_title("Retención por cohorte (%)", loc="left", fontweight="bold")
fig.colorbar(im, ax=ax, fraction=0.03); fig.tight_layout(); fig.savefig("docs/cohort_heatmap.png", dpi=130)

rfm = pd.read_csv("outputs/03_rfm_segmentation.csv")
seg = rfm.groupby("segment").agg(clientes=("customer_id", "count"), ingreso=("monetary", "sum")).sort_values("ingreso")
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.barh(seg.index, seg.ingreso / 1000, color="#2563eb")
for i, (c, v) in enumerate(zip(seg.clientes, seg.ingreso / 1000)):
    ax.text(v, i, f"  {v:,.0f}k · {c} clientes", va="center", fontsize=9)
ax.spines[["top", "right"]].set_visible(False); ax.set_xlabel("Ingreso histórico (miles USD)")
ax.set_title("Ingreso por segmento RFM", loc="left", fontweight="bold"); fig.tight_layout(); fig.savefig("docs/rfm_segments.png", dpi=130)
print("ok")
