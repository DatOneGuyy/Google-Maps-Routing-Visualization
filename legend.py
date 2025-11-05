import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colorbar as cbar
import matplotlib.colors as mcolors

max_count = 99340
cmap = cm.get_cmap("inferno_r")

norm = mcolors.LogNorm(vmin=1, vmax=max_count)

fig, ax = plt.subplots(figsize=(1.0, 5.0))
fig.subplots_adjust(right=0.5)

cb = cbar.ColorbarBase(
    ax,
    cmap=cmap,
    norm=norm,
    orientation='vertical'
)

cb.set_label("Overlapping routes", fontsize=10)
cb.ax.tick_params(labelsize=8)

plt.savefig("colorbar_legend.png", dpi=150, bbox_inches="tight", transparent=True)
plt.close()
print("Saved colorbar_legend.png")