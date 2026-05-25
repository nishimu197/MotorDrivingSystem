import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from wave_utils import make_pwm_components, setup_spines, setup_xticks, add_time_arrow

mpl.rcParams['font.family'] = 'Hiragino Sans'


def plot_pwm_with_sine(V0=100 * 4 / np.pi, T=0.02, N=21, m=1.0, output="pwm_wave.png"):
    t, v_pwm, v_triangle, v_sine_ref = make_pwm_components(V0, T, N, m)

    _, ax = plt.subplots(figsize=(8, 4))
    ax.plot(t, v_pwm,      linewidth=1.5, color='red',  label='$v_{\\mathrm{PWM}}$')
    ax.plot(t, v_triangle, linewidth=1.0, color='gray', alpha=0.7, label='三角波 (搬送波)')
    ax.plot(t, v_sine_ref, linewidth=2,   color='blue', linestyle='--', label='$v_{\\mathrm{ref}}$ (周期 $T$)')
    ax.legend()

    setup_spines(ax)
    setup_xticks(ax, T)

    ax.set_yticks([-V0, 0, V0])
    ax.set_yticklabels(["$-V_0$", "$O$", "$V_0$"])
    ax.set_ylim(-1.5 * V0, 1.5 * V0)
    ax.grid(True, linestyle="--", alpha=0.5)

    ax.set_ylabel("$v_0$", rotation=0, labelpad=20)
    add_time_arrow(ax)
    ax.set_title("PWMスイッチング波形 (三角波搬送波と正弦波基準の比較)")

    plt.tight_layout()
    plt.savefig(output, dpi=120)
    plt.show()
    print(f"{output} に保存しました")


if __name__ == "__main__":
    plot_pwm_with_sine()
