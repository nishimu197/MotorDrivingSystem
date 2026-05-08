import matplotlib.pyplot as plt
import matplotlib as mpl
from scipy.integrate import cumulative_trapezoid
from wave_utils import make_pwm_components, setup_spines, setup_xticks, add_time_arrow

mpl.rcParams['font.family'] = 'Hiragino Sans'


def plot_i_ripple_pwm(V0=1.0, T=2.0, N=9, m=1.0, L=2.0, output="i_ripple_pwm.png"):
    t, v_pwm, _, v_sine_ref = make_pwm_components(V0, T, N, m)
    v_ripple = v_pwm - v_sine_ref

    # i_ripple(t) = (1/L) * integral_0^t v_ripple(tau) dtau
    i_ripple = cumulative_trapezoid(v_ripple, t, initial=0) / L

    _, ax = plt.subplots(figsize=(8, 4))
    ax.plot(t, i_ripple, linewidth=1.5, color='black', label='$i_{\\mathrm{ripple}}$')
    ax.legend()

    setup_spines(ax)
    setup_xticks(ax, T)

    ax.set_ylim(-0.06, 0.06)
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
    plot_i_ripple_pwm()
