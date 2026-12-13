import matplotlib.pyplot as plt


def show_gantt(result):
    """
    Display a graphical Gantt chart for a scheduling result.
    """

    gantt = result["gantt"]

    if not gantt:
        raise ValueError("Gantt chart is empty.")

    fig, ax = plt.subplots(figsize=(12, 4))

    process_colors = {}
    color_map = plt.get_cmap("tab20")

    for pid, start, end in gantt:

        duration = end - start

        if pid == "IDLE":
            color = "lightgray"
        else:
            if pid not in process_colors:
                color_index = len(process_colors) % 20
                process_colors[pid] = color_map(color_index)

            color = process_colors[pid]

        ax.barh(
            y=0,
            width=duration,
            left=start,
            height=0.5,
            color=color,
            edgecolor="black"
        )

        ax.text(
            start + duration / 2,
            0,
            pid,
            ha="center",
            va="center",
            fontsize=10,
            fontweight="bold"
        )

        ax.text(
            start,
            -0.38,
            str(start),
            ha="center",
            fontsize=9
        )

        ax.text(
            end,
            -0.38,
            str(end),
            ha="center",
            fontsize=9
        )

    start_time = min(start for _, start, _ in gantt)
    finish_time = max(end for _, _, end in gantt)

    ax.set_xlim(start_time, finish_time)
    ax.set_ylim(-0.6, 0.6)

    ax.set_yticks([0])
    ax.set_yticklabels(["CPU"])

    ax.set_xlabel("Time")
    ax.set_title(f"{result['name']} - Gantt Chart")

    ax.grid(axis="x", linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.show()