import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from scipy.integrate import cumulative_trapezoid
from wave_utils import make_square_wave, make_sine_wave, setup_spines, setup_xticks, add_time_arrow

mpl.rcParams['font.family'] = 'Hiragino Sans'


def plot_i_ripple(V0=100.0, T=0.02, L=0.01, output="i_ripple.png"):
    t, v_sq = make_square_wave(V0, T)
    _, v_sin = make_sine_wave(V0, T)
    v_ripple = v_sq - v_sin

    # i_ripple(t) = (1/L) * integral_0^t v_ripple(tau) dtau
    i_ripple = cumulative_trapezoid(v_ripple, t, initial=0) / L
    i_ripple -= np.trapezoid(i_ripple, t) / (t[-1] - t[0])

    _, ax = plt.subplots(figsize=(8, 4))
    ax.plot(t, i_ripple, linewidth=2, color='black', label='$i_{\\mathrm{ripple}}$')
    ax.legend()

    setup_spines(ax)
    setup_xticks(ax, T)

    i_max = np.max(np.abs(i_ripple))
    ax.set_ylim(-1.3 * i_max, 1.3 * i_max) if i_max > 0 else ax.set_ylim(-1, 1)
    ax.grid(True, linestyle="--", alpha=0.5)

    ax.set_ylabel("$i_{\\mathrm{ripple}}$", rotation=0, labelpad=40)
    add_time_arrow(ax)
    ax.set_title(
        "$i_{\\mathrm{ripple}}(t) = \\dfrac{1}{L}\\int_0^t v_{\\mathrm{ripple}}(\\tau)\\,d\\tau$"
    )

    plt.tight_layout()
    plt.savefig(output, dpi=120)
    plt.show()
    print(f"{output} に保存しました")


if __name__ == "__main__":
    plot_i_ripple()
