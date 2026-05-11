import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from wave_utils import make_square_wave, make_sine_wave, setup_spines, setup_xticks, add_time_arrow

mpl.rcParams['font.family'] = 'Hiragino Sans'


def plot_square_with_sine(V0=100.0, T=0.02, output="square_wave.png"):
    t, v = make_square_wave(V0, T)
    t_sin, v_sin = make_sine_wave(V0, T)

    _, ax = plt.subplots(figsize=(8, 4))
    ax.plot(t, v, linewidth=2, color='red', label='$v_0$')
    ax.plot(t_sin, v_sin, linewidth=2, linestyle='--', color='blue', label='$v_{01}$')
    ax.legend()

    setup_spines(ax)
    setup_xticks(ax, T)

    ax.set_yticks([-V0, 0, V0])
    ax.set_yticklabels(["$-V_0$", "$O$", "$V_0$"])
    ax.set_ylim(-1.8 * V0, 1.8 * V0)
    ax.grid(True, linestyle="--", alpha=0.5)

    ax.set_ylabel("$v_0$", rotation=0, labelpad=20)
    add_time_arrow(ax)
    ax.set_title("方形波 (周期 $T$, 振幅 $\\pm V_0$)")

    plt.tight_layout()
    plt.savefig(output, dpi=120)
    plt.show()
    print(f"{output} に保存しました")


if __name__ == "__main__":
    plot_square_with_sine()
