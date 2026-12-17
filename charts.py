"""Group 8 | Compare appointment outcomes and simulated clinic delays."""


def plot_reports(rates, waits):
    """Draw two bar charts with separate scales and data sources."""
    import matplotlib.pyplot as plt

    figure, axes = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    for axis, values, title, unit in [
        (axes[0], rates["percent"], "Appointment outcomes", "Percent"),
        (axes[1], waits["mean"], "Simulated wait by check-in time", "Minutes"),
    ]:
        bars = axis.bar(values.index.tolist(), values.tolist(), color=["#146C76", "#CE673D"])
        axis.bar_label(bars, fmt="%.2f", padding=3)
        axis.set_title(title)
        axis.set_ylabel(unit)
        axis.set_ylim(0, max(1, values.max() * 1.2))
        axis.spines[["top", "right"]].set_visible(False)
    return figure
