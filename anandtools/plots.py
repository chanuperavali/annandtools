"""Python chart functions for DVA Sets 1-7."""


def _ensure_mpl():
    """Import matplotlib.pyplot and numpy lazily."""
    import matplotlib.pyplot as plt
    import numpy as np

    return plt, np


def _ensure_seaborn():
    """Import seaborn lazily so non-KDE plots work even if seaborn is absent."""
    import seaborn as sns

    return sns


def set1_vertical_bar(regions=None, sales=None, show=True):
    """Plot vertical bar chart of sales by region (Set 1b)."""
    plt, np = _ensure_mpl()
    if regions is None:
        regions = ["North", "South", "East", "West"]
    if sales is None:
        sales = [200, 220, 250, 190]

    positions = np.arange(len(regions))
    fig = plt.figure(figsize=(6, 4))
    plt.bar(positions, sales, color="steelblue")
    plt.xticks(positions, regions)
    plt.xlabel("Region")
    plt.ylabel("Sales")
    plt.title("Vertical Bar Chart of Sales by Region")
    if show:
        plt.show()
    return fig


def set1_horizontal_bar(regions=None, sales=None, show=True):
    """Plot horizontal bar chart of sales by region (Set 1b)."""
    plt, np = _ensure_mpl()
    if regions is None:
        regions = ["North", "South", "East", "West"]
    if sales is None:
        sales = [200, 220, 250, 190]

    positions = np.arange(len(regions))
    fig = plt.figure(figsize=(6, 4))
    plt.barh(positions, sales, color="steelblue")
    plt.yticks(positions, regions)
    plt.xlabel("Sales")
    plt.ylabel("Region")
    plt.title("Horizontal Bar Chart of Sales by Region")
    if show:
        plt.show()
    return fig


def set1_bar_charts(regions=None, sales=None, show=True):
    """Plot both vertical and horizontal bar charts (Set 1b)."""
    fig1 = set1_vertical_bar(regions=regions, sales=sales, show=show)
    fig2 = set1_horizontal_bar(regions=regions, sales=sales, show=show)
    return fig1, fig2


def set2_grouped_bar(regions=None, product1=None, product2=None, product3=None, width=0.25, show=True):
    """Plot grouped bar chart of sales by region (Set 2b)."""
    plt, np = _ensure_mpl()
    if regions is None:
        regions = ["North", "South", "East", "West"]
    p1 = np.array([200, 220, 250, 190] if product1 is None else product1)
    p2 = np.array([150, 180, 200, 160] if product2 is None else product2)
    p3 = np.array([100, 130, 150, 120] if product3 is None else product3)
    positions = np.arange(len(regions))

    fig = plt.figure(figsize=(6, 4))
    plt.bar(positions - width, p1, width, label="Product 1")
    plt.bar(positions, p2, width, label="Product 2")
    plt.bar(positions + width, p3, width, label="Product 3")
    plt.xticks(positions, regions)
    plt.xlabel("Region")
    plt.ylabel("Sales")
    plt.title("Grouped Bar Chart of Sales by Region")
    plt.legend()
    if show:
        plt.show()
    return fig


def set2_stacked_bar(regions=None, product1=None, product2=None, product3=None, show=True):
    """Plot stacked bar chart of sales by region (Set 2b)."""
    plt, np = _ensure_mpl()
    if regions is None:
        regions = ["North", "South", "East", "West"]
    p1 = np.array([200, 220, 250, 190] if product1 is None else product1)
    p2 = np.array([150, 180, 200, 160] if product2 is None else product2)
    p3 = np.array([100, 130, 150, 120] if product3 is None else product3)
    positions = np.arange(len(regions))

    fig = plt.figure(figsize=(6, 4))
    plt.bar(positions, p1, label="Product 1")
    plt.bar(positions, p2, bottom=p1, label="Product 2")
    plt.bar(positions, p3, bottom=p1 + p2, label="Product 3")
    plt.xticks(positions, regions)
    plt.xlabel("Region")
    plt.ylabel("Sales")
    plt.title("Stacked Bar Chart of Sales by Region")
    plt.legend()
    if show:
        plt.show()
    return fig


def set2_bar_charts(regions=None, product1=None, product2=None, product3=None, width=0.25, show=True):
    """Plot both grouped and stacked bar charts (Set 2b)."""
    fig1 = set2_grouped_bar(
        regions=regions, product1=product1, product2=product2, product3=product3, width=width, show=show
    )
    fig2 = set2_stacked_bar(
        regions=regions, product1=product1, product2=product2, product3=product3, show=show
    )
    return fig1, fig2


def set3_single_histogram(scores=None, bins=8, seed=0, show=True):
    """Plot single-variable histogram of test scores (Set 3b)."""
    plt, np = _ensure_mpl()
    if scores is None:
        np.random.seed(seed)
        scores = np.random.normal(loc=75, scale=10, size=100)

    fig = plt.figure(figsize=(6, 4))
    plt.hist(scores, bins=bins, edgecolor="black")
    plt.title("Histogram of Test Scores (Single Variable)")
    plt.xlabel("Test Scores")
    plt.ylabel("Frequency")
    plt.tight_layout()
    if show:
        plt.show()
    return fig


def set3_multi_histogram(maths=None, science=None, bins=8, alpha=0.6, seed=0, show=True):
    """Plot multiple-variable histogram of Maths and Science scores (Set 3b)."""
    plt, np = _ensure_mpl()
    if maths is None or science is None:
        np.random.seed(seed)
        if maths is None:
            maths = np.random.normal(loc=75, scale=10, size=100)
        if science is None:
            science = np.random.normal(loc=65, scale=12, size=100)

    fig = plt.figure(figsize=(6, 4))
    plt.hist(maths, bins=bins, alpha=alpha, edgecolor="black", label="Maths")
    plt.hist(science, bins=bins, alpha=alpha, edgecolor="black", label="Science")
    plt.title("Histogram of Test Scores (Multiple Variables)")
    plt.xlabel("Test Scores")
    plt.ylabel("Frequency")
    plt.legend()
    plt.tight_layout()
    if show:
        plt.show()
    return fig


def set3_histograms(show=True):
    """Plot both single- and multiple-variable histograms (Set 3b)."""
    return set3_single_histogram(show=show), set3_multi_histogram(show=show)


def set4_single_density(scores=None, seed=0, show=True):
    """Plot single-variable KDE density plot of test scores (Set 4b)."""
    plt, np = _ensure_mpl()
    sns = _ensure_seaborn()
    if scores is None:
        np.random.seed(seed)
        scores = np.random.normal(loc=75, scale=10, size=100)

    fig = plt.figure(figsize=(6, 4))
    sns.kdeplot(scores, fill=True)
    plt.title("Density Plot of Test Scores (Single Variable)")
    plt.xlabel("Test Scores")
    plt.ylabel("Density")
    plt.tight_layout()
    if show:
        plt.show()
    return fig


def set4_multi_density(maths=None, science=None, seed=0, show=True):
    """Plot multiple-variable KDE density plot of Maths and Science scores (Set 4b)."""
    plt, np = _ensure_mpl()
    sns = _ensure_seaborn()
    if maths is None or science is None:
        np.random.seed(seed)
        if maths is None:
            maths = np.random.normal(loc=75, scale=10, size=100)
        if science is None:
            science = np.random.normal(loc=65, scale=12, size=100)

    fig = plt.figure(figsize=(6, 4))
    sns.kdeplot(maths, fill=True, label="Maths")
    sns.kdeplot(science, fill=True, label="Science")
    plt.title("Density Plot of Test Scores (Multiple Variables)")
    plt.xlabel("Test Scores")
    plt.ylabel("Density")
    plt.legend()
    plt.tight_layout()
    if show:
        plt.show()
    return fig


def set4_density_plots(show=True):
    """Plot both single- and multiple-variable density plots (Set 4b)."""
    return set4_single_density(show=show), set4_multi_density(show=show)


def set5_ecdf(data=None, seed=0, show=True):
    """Plot Empirical Cumulative Distribution Function (Set 5b)."""
    plt, np = _ensure_mpl()
    if data is None:
        np.random.seed(seed)
        data = np.random.normal(0, 1, 100)

    x = np.sort(data)
    y = np.arange(1, len(x) + 1) / len(x)

    fig = plt.figure(figsize=(6, 4))
    plt.step(x, y, where="post")
    plt.xlabel("Data Values")
    plt.ylabel("ECDF")
    plt.title("Empirical Cumulative Distribution Function (ECDF)")
    plt.grid(True)
    if show:
        plt.show()
    return fig


def set6_qq_plot(data1=None, data2=None, seed=0, show=True):
    """Plot Q-Q plot comparing two datasets (Set 6b)."""
    plt, np = _ensure_mpl()
    if data1 is None or data2 is None:
        np.random.seed(seed)
        if data1 is None:
            data1 = np.random.normal(0, 1, 1000)
        if data2 is None:
            data2 = np.random.normal(1, 1.5, 1000)

    q1 = np.sort(data1)
    q2 = np.sort(data2)

    fig = plt.figure(figsize=(6, 4))
    plt.scatter(q1, q2, s=10)
    lims = [min(q1.min(), q2.min()), max(q1.max(), q2.max())]
    plt.plot(lims, lims, "r--", label="y = x (same distribution)")
    plt.xlabel("Quantiles of Dataset 1")
    plt.ylabel("Quantiles of Dataset 2")
    plt.title("Q-Q Plot to Compare Two Datasets")
    plt.legend()
    if show:
        plt.show()
    return fig


def set7_scatter_plot(x=None, y=None, seed=0, show=True):
    """Plot scatter plot using sample data (Set 7b)."""
    plt, np = _ensure_mpl()
    if x is None or y is None:
        np.random.seed(seed)
        if x is None:
            x = np.random.normal(loc=50, scale=10, size=100)
        if y is None:
            y = np.random.normal(loc=60, scale=15, size=100)

    fig = plt.figure(figsize=(6, 4))
    plt.scatter(x, y, alpha=0.7, edgecolor="black")
    plt.title("Scatter Plot of Sample Data")
    plt.xlabel("X Values")
    plt.ylabel("Y Values")
    plt.tight_layout()
    if show:
        plt.show()
    return fig


_SET_RUNNERS = {
    1: set1_bar_charts,
    2: set2_bar_charts,
    3: set3_histograms,
    4: set4_density_plots,
    5: set5_ecdf,
    6: set6_qq_plot,
    7: set7_scatter_plot,
}


def run_set(set_num, show=True):
    """Run the Python chart function(s) for a given set number (1-7)."""
    if set_num not in _SET_RUNNERS:
        raise ValueError(f"Set {set_num} has no Python chart runner. Available: {sorted(_SET_RUNNERS)}")
    return _SET_RUNNERS[set_num](show=show)
