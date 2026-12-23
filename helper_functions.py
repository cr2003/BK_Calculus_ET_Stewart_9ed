# Helper functions


def fmt_vec(v, precision=2, type="f"):
    """Format the output of a vector with the specified precision"""
    return f"<{v.x:.{precision}{type}}, {v.y:.{precision}{type}}, {v.z:.{precision}{type}}>"


def setup_math_axes(ax, xlim=(-6, 6), ylim=(-6, 6), grid=True):
    """
    Configures standard Cartesian math axes crossing at (0, 0)
    with default limits and a grid.
    """
    # Move left and bottom spines to the origin (zero)
    ax.spines["left"].set_position("zero")
    ax.spines["bottom"].set_position("zero")

    # Hide the top and right spines
    ax.spines["right"].set_color("none")
    ax.spines["top"].set_color("none")

    # Set axis limits
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)

    # Ensure ticks stay visible and aligned with the zero lines
    ax.xaxis.set_ticks_position("bottom")
    ax.yaxis.set_ticks_position("left")

    # Add a subtle grid
    if grid:
        ax.grid(True, linestyle="--", alpha=0.6, linewidth=0.5)


def style_colorful_centered_axes(
    ax,
    xlim,
    ylim,
    xticks=None,
    yticks=None,
    equal=False,
    xlabel=r"$x$",
    ylabel=r"$y$",
    grid=True,
):
    """Centered axes with arrowheads, optional 1:1 aspect, and soft grid styling."""
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)

    if equal:
        ax.set_aspect("equal", adjustable="box")

    for side in ("left", "bottom"):
        ax.spines[side].set_position(("data", 0.0))
        ax.spines[side].set_color("#333333")
        ax.spines[side].set_linewidth(1.1)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)

    if xticks is not None:
        ax.set_xticks([t for t in xticks if t != 0])
    if yticks is not None:
        ax.set_yticks([t for t in yticks if t != 0])
    ax.tick_params(
        axis="both", direction="inout", length=5, width=0.9, colors="#333333"
    )

    # Arrowheads on positive x and y axes
    ax.plot(
        1,
        0,
        marker=">",
        color="#333333",
        markersize=5.5,
        transform=ax.get_yaxis_transform(),
        clip_on=False,
    )
    ax.plot(
        0,
        1,
        marker="^",
        color="#333333",
        markersize=5.5,
        transform=ax.get_xaxis_transform(),
        clip_on=False,
    )

    # Axis labels and clean origin marker
    ax.text(
        xlim[1],
        -0.055 * (ylim[1] - ylim[0]),
        xlabel,
        ha="right",
        va="top",
        fontsize=11,
        color="#222222",
    )
    ax.text(
        -0.035 * (xlim[1] - xlim[0]),
        ylim[1],
        ylabel,
        ha="right",
        va="top",
        fontsize=11,
        color="#222222",
    )
    ax.text(
        -0.03 * (xlim[1] - xlim[0]),
        -0.035 * (ylim[1] - ylim[0]),
        "0",
        ha="right",
        va="top",
        fontsize=10,
        color="#333333",
    )

    if grid:
        ax.grid(True, linestyle="--", alpha=0.45, color="#999999")
