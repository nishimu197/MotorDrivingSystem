import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from wave_utils import make_pwm_components, setup_spines, setup_xticks, add_time_arrow

mpl.rcParams['font.family'] = 'Hiragino Sans'


def plot_v_ripple_pwm(V0=100.0, T=0.02, N=21, m=0.8, output="v_ripple_pwm.png"):
    t, v_pwm, _, v_sine_ref = make_pwm_components(V0, T, N, m)
    v_ripple = v_pwm - v_sine_ref

    _, ax = plt.subplots(figsize=(8, 4))
    ax.plot(t, v_ripple, linewidth=1.5, color='black', label='$v_{\\mathrm{ripple}}$')
    ax.legend()

    setup_spines(ax)
    setup_xticks(ax, T)

    v_max = np.max(np.abs(v_ripple))
    ax.set_ylim(-1.3 * v_max, 1.3 * v_max)
    ax.grid(True, linestyle="--", alpha=0.5)

    ax.set_ylabel("$v_{\\mathrm{ripple}}$", rotation=0, labelpad=40)
    add_time_arrow(ax)
    ax.set_title(
        "リプル電圧 $v_{\\mathrm{ripple}}(t) = v_{\\mathrm{PWM}}(t) - v_{\\mathrm{ref}}(t)$"
    )

    plt.tight_layout()
    plt.savefig(output, dpi=120)
    plt.show()
    print(f"{output} に保存しました")


if __name__ == "__main__":
    plot_v_ripple_pwm()
