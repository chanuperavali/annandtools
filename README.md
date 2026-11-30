# anandtools

Personal Python utility and Data Visualization & Analytics (DVA) toolkit for Jupyter Notebook.

## Install from GitHub in Jupyter

```python
!pip install git+https://github.com/chanuperavali/annandtools.git
```

To update after pushing changes:

```python
!pip install --upgrade --no-cache-dir git+https://github.com/chanuperavali/annandtools.git
```

## Quick Usage in Jupyter

```python
from anandtools import list_sets, run_set, show_set, show_sql, show_python, show_powerbi

list_sets()     # List all 9 DVA sets
run_set(1)      # Plot Set 1 charts (Sets 1-7 supported)
show_set(1)     # Print SQL + Python/Power BI code for Set 1
show_sql(7)     # Print SQL queries for Set 7
show_powerbi(9) # Print Power BI steps & DAX formulas for Set 9
```

### Individual Chart Functions (Sets 1–7)

- Set 1: `set1_vertical_bar()`, `set1_horizontal_bar()`, `set1_bar_charts()`
- Set 2: `set2_grouped_bar()`, `set2_stacked_bar()`, `set2_bar_charts()`
- Set 3: `set3_single_histogram()`, `set3_multi_histogram()`, `set3_histograms()`
- Set 4: `set4_single_density()`, `set4_multi_density()`, `set4_density_plots()`
- Set 5: `set5_ecdf()`
- Set 6: `set6_qq_plot()`
- Set 7: `set7_scatter_plot()`
