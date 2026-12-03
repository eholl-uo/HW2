# stickleback-rnaseq-hw2

Analysis code and report for Homework 2: evaluation of the Stickleback RNA-seq dataset

Author: Emma Holloway

This repository contains everything needed to reproduce the summary tables, figures, and rendered report, starting from the gene-count table in 'data/'.

## Overview

The dataset contains RNA-seq read counts for 600 genes in 80 Stickleback from 2 host genotypes and 2 microbiota treatment. This analysis:

- summarizes counts (mean, media, SD) per genotype x microbiota group for four focal genes
- computes the mean and variance of every gene
- plots the focal genes' counts by genotype and microbiota
- plots the mean-variance relationship across all genes against the variance = mean line

## Data Availability

| Data | Source |
|------|--------|
| Gene counts (`Stickle_RNAseq.tsv`) | Open Sourced to Students |

The processed count table is versioned in 'data/'.

## Repository Structure
```
HW2/
├── README.md
├── .gitignore
├── report.qmd                  <- Quarto report
├── report.html                 <- HTML Quarto report
├── data/
│   └── Stickle_RNAseq.tsv
├── scripts/
│   └── analyze_stickleback.py
└── results/
    ├── per_group_summary_table.tsv
    ├── gene_stats_table.tsv
    ├── gene_panel.svg
    └── mean_variance.svg
└── report_files/                  <- Files added on when rendered html in Positron, not needed for evaluation
```
## Requirements

- Python >= 3.10 with `pandas`, `seaborn`, `matplotlib`, and
  `jupyter` (needed for Quarto's Python engine)
- [Quarto](https://quarto.org) >= 1.4 (for inline `{python}` expressions)

```bash
pip install pandas seaborn matplotlib jupyter
```
## Reproducing the analysis

Run from the `HW2/` folder:

```bash
# 1. regenerate tables and figures into results/
python analyze_stickleback.py

# 2. render the report
quarto render report.qmd
```
Expected runtime: under a minute on a laptop.

## Results

| File | Description |
|------|-------------|
| `per_group_summary_table.tsv` | Mean, median, SD of counts per gene x genotype/microbiota group (four focal genes) |
| `gene_stats_table.tsv` | Mean and variance of counts for all 600 genes |
| `gene_panel.svg` | Violin plots of the four focal genes by genotype and microbiota |
| `mean_variance.svg` | Mean vs. variance for all genes (log scales) with the variance = mean line |

## Contact

Emma Holloway, eholl-uo
