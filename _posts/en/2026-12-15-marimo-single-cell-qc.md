---
layout: single
title: "How a cell filter changes lineage proportions in marimo"
date: 2026-12-15 11:00:00 +0900
lang: en
ref: marimo-single-cell-qc
categories: [AI & Tooling, Research & Community]
tags: [Python, IPython, Jupyter, marimo, PyLadies, scRNA-seq]
permalink: /en/2026/12/15/marimo-single-cell-qc/
excerpt: "An interactive comparison of 21 thresholds in a processed dataset of 21,878 cells, with a runnable marimo notebook and checks against the original counts."
header:
  teaser: /assets/images/posts/pyladies-asia/marimo.jpg
  og_image: /assets/images/posts/pyladies-asia/marimo.jpg
---

{% include lang-switch.html %}

After [Joeun Park’s marimo talk at PyLadies Asia](/en/2026/12/14/pyladies-asia/), I revisited the single-cell dataset we had analyzed at PseudoLab. I wanted to see how the proportion of each lineage changed when I raised the minimum number of genes detected per cell.

## From IPython Notebook to Jupyter Notebook

I presented reproducible bioinformatics with IPython at [PyCon Korea in 2014](https://2014.pycon.kr/2014/program/22). The IPython Notebook I used then evolved into Jupyter Notebook. The language-independent components moved to Jupyter, and IPython still supports Python execution. The [IPython project history](https://ipython.org/about/) describes that transition.

Seeing a plot next to its code can be reassuring, but the plot may reflect an earlier run. [Pimentel and colleagues](https://doi.org/10.1109/MSR.2019.00077) studied execution order and reproducibility by rerunning publicly available notebooks.

## What reruns after a change?

In [Jupyter Notebook](https://jupyter-notebook.readthedocs.io/en/stable/notebook.html), rerunning the threshold and plotting cells alone may leave the intermediate proportions unchanged. Restarting the kernel and running all cells is a useful final check.

[marimo](https://docs.marimo.io/guides/reactivity/) tracks where variables are defined and referenced. Its default behavior is to rerun dependent cells when a value changes. I kept file loading in a separate cell. Moving the slider selects the relevant counts, then updates the proportions and the table.

![Joeun Park illustrating how inputs, calculations and outputs depend on one another](/assets/images/posts/pyladies-asia/marimo.jpg)

## Comparing lineage proportions across 21,878 cells

I used our processed data from [GSE209878](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE209878), keeping the seven lineage labels previously assigned to clusters using marker gene scores. The browser demo reads the same aggregate counts as the notebook. Zero means no additional filtering. Try 2,000 and then 3,000.

<iframe src="/assets/marimo-cells/cells-en.html" title="How a cell filter changes lineage proportions in marimo" width="100%" height="675" style="border:0"></iframe>

[Open the demo in a separate page](/assets/marimo-cells/cells-en.html)

| Minimum genes per cell | Remaining cells | Lymphoid cells | Lymphoid share |
|---|---:|---:|---:|
| No extra filter | 21,878 | 320 | 1.46% |
| 2,000 | 20,668 | 101 | 0.49% |
| 3,000 | 11,590 | 34 | 0.29% |

At 2,000 genes the filter retained about 94% of all cells but only 101 of 320 cells labeled lymphoid. I would have missed that difference by looking at the total alone.

This sensitivity analysis does not establish an optimal threshold or show that tissue composition changed. I kept the clustering and labels fixed. [The SampleQC paper](https://pubmed.ncbi.nlm.nih.gov/36765378/) addresses differences in quality metric distributions across cell types and samples.

## Reproducing the table

Save the [notebook](/assets/marimo-cells/cells.py) and [aggregate counts](/assets/marimo-cells/counts.json) in one directory. Run the following there with uv and Python 3.11 or later. The notebook controls are labeled in Korean.

```sh
uv run --with marimo==0.26.1 marimo run cells.py
```

I read only the gene counts and lineage labels, checked each lineage count with a separate loop at all 21 thresholds from 0 through 5,000 in steps of 250, then tested the totals and proportions in marimo. The supplied files reproduce the calculations from the aggregate counts onward. They do not rerun preprocessing or label assignment.
