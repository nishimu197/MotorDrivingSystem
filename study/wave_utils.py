import numpy as np
from scipy import signal
from matplotlib.transforms import ScaledTranslation


def make_square_wave(V0, T, cycles=1):
    t = np.linspace(0, cycles * T, 1000)
    v = V0 * signal.square(2 * np.pi / T * t)
    return t, v


def make_sine_wave(V0, T, cycles=1):
    t = np.linspace(0, cycles * T, 1000)
    v = 4 * V0 / np.pi * np.sin(2 * np.pi / T * t)
    return t, v


def setup_spines(ax):
    ax.spines["bottom"].set_position("zero")
    ax.spines["left"].set_position("zero")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def setup_xticks(ax, T):
    ax.set_xticks([n * T / 2 for n in range(3)])
    ax.set_xticklabels(["", "$T/2$", "$T$"])
    ax.tick_params(axis="x", direction="out", pad=8)

    fig = ax.get_figure()
    offset = ScaledTranslation(12 / 72, 0, fig.dpi_scale_trans)
    for label in ax.xaxis.get_majorticklabels():
        label.set_transform(label.get_transform() + offset)


def add_time_arrow(ax):
    ax.annotate("$t$", xy=(1, 0), xycoords=("axes fraction", "data"),
                xytext=(10, 0), textcoords="offset points",
                fontsize=12, va="center")


def make_pwm_components(V0, T, N, m=1.0, cycles=1):
    """PWM構成要素を返す: t, v_pwm, v_triangle, v_sine_ref

    V0: DCバス電圧（PWM出力振幅）
    N:  1周期あたりのキャリア数
    m:  変調率 (0 < m <= 1)
    """
    Tc = T / N
    t = np.linspace(0, cycles * T, 5000)
    v_triangle = V0 * signal.sawtooth(2 * np.pi / Tc * t, width=0.5)
    v_sine_ref = m * V0 * np.sin(2 * np.pi / T * t)
    v_pwm = np.where(v_sine_ref >= v_triangle, V0, -V0).astype(float)
    return t, v_pwm, v_triangle, v_sine_ref
