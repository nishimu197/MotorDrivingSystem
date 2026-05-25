import numpy as np
import csv
from scipy.integrate import cumulative_trapezoid
from wave_utils import make_square_wave, make_sine_wave, make_pwm_components


def export_output_a(V0=100, T=0.02, L=0.01, output="output_a.csv"):
    t, v_sq = make_square_wave(V0, T)
    _, v_sin = make_sine_wave(V0, T)
    v_ripple = v_sq - v_sin
    i_ripple = cumulative_trapezoid(v_ripple, t, initial=0) / L
    i_ripple -= np.trapezoid(i_ripple, t) / (t[-1] - t[0])

    with open(output, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["t", "v_square", "v_sine", "v_ripple", "i_ripple"])
        for row in zip(t, v_sq, v_sin, v_ripple, i_ripple):
            writer.writerow(row)
    print(f"{output} に保存しました ({len(t)} 行)")


def export_output_b(V0=100 * 4 / np.pi, T=0.02, N=21, m=0.8, L=0.01, output="output_b.csv"):
    t, v_pwm, v_triangle, v_sine_ref = make_pwm_components(V0, T, N, m)
    v_ripple = v_pwm - v_sine_ref
    i_ripple = cumulative_trapezoid(v_ripple, t, initial=0) / L
    i_ripple -= np.trapezoid(i_ripple, t) / (t[-1] - t[0])

    with open(output, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["t", "v_pwm", "v_triangle", "v_sine_ref", "v_ripple", "i_ripple"])
        for row in zip(t, v_pwm, v_triangle, v_sine_ref, v_ripple, i_ripple):
            writer.writerow(row)
    print(f"{output} に保存しました ({len(t)} 行)")


if __name__ == "__main__":
    export_output_a()
    export_output_b()
