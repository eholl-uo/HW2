import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#reading in dataset and reshaping it to long format
stickle = pd.read_table("HW2/data/Stickle_RNAseq.tsv")   # <- reading in data set from data folder

stickle_long = stickle.melt(                      # melt = pivot_longer
    id_vars=["Individual", "Genotype", "Microbiota", "Geno&Micro"],
    var_name="gene", value_name="count")
# (48000, 6) - one row per fish x gene

# writing a per-group summary table for the following genes
# isolating genes 17, 117, 217, and 317 as they contain my favorite number

genes = ['Gene17', 'Gene117', 'Gene217', 'Gene317']
subset_genes = stickle_long[stickle_long['gene'].isin(genes)].copy()
subset_genes["gene"] = pd.Categorical(subset_genes["gene"], categories=genes, ordered=True)


per_group_summary_table = (
    subset_genes
    .groupby(["gene", "Geno&Micro"], observed=True)["count"]
    .agg(mean="mean", median="median", sd="std")   # std = sample SD (ddof=1)
    .reset_index()
)

per_group_summary_table.to_csv("HW2/results/per_group_summary_table.tsv", sep="\t", index=False)


# computing the mean and variance of every one of the 600 genes into a table
gene_stats = (
    stickle_long
    .groupby("gene", sort=False)["count"]
    .agg(mean="mean", variance="var")  
    .reset_index()
)

gene_stats.to_csv("HW2/results/gene_stats_table.tsv", sep="\t", index=False)

long4 = stickle_long[stickle_long["gene"].isin(genes)]

#faceted violin-plus-points panel of four genes
violin_plot = sns.catplot(data=long4, x="Genotype", y="count", hue="Microbiota",
                col="gene", col_wrap=2, kind="violin", inner="point",
                palette=["#440154", "#35b779"], sharey=False, height=2.6, aspect=1.3)
violin_plot.set_axis_labels("Host genotype", "Read count")
violin_plot.set_titles("{col_name}")
violin_plot.figure.suptitle("Stickleback gut RNA-seq", y=1.02)

plt.savefig("HW2/results/gene_panel.svg", bbox_inches="tight")
plt.show()

#mean-variance plot of all genes, on log scales, with the variance-equals-mean line

mean_variance_plot_stats = gene_stats[(gene_stats["mean"] > 0) & (gene_stats["variance"] > 0)]

fig, ax = plt.subplots(figsize = (5,5))

ax.scatter(mean_variance_plot_stats["mean"], mean_variance_plot_stats["variance"],
           s=12, alpha=0.6, color="#35b779", edgecolor="none", label="Genes")

lims = [mean_variance_plot_stats["mean"].min(), mean_variance_plot_stats["variance"].max()]
ax.plot(lims, lims, color = "#440154", linestyle="--", label = "variance = mean")

ax.set_xscale("log"), ax.set_yscale("log")
ax.set_xlabel("Mean Read Count (log scale)"), ax.set_ylabel("Variance of Read Count (log scale)")
ax.set_title("Mean-Variance Relationship Across Genes")
ax.legend()
plt.savefig("HW2/results/mean_variance.svg", bbox_inches="tight")
plt.show()