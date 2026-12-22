#!/usr/bin/env python3
"""Compare sampled ideal half-wave and full-wave rectification."""

import argparse
import math


def analyze(peak_voltage: float, frequency_hz: float, samples_per_cycle: int) -> dict[str, dict[str, float]]:
    if not math.isfinite(peak_voltage) or peak_voltage <= 0:
        raise ValueError("peak_voltage must be finite and positive")
    if not math.isfinite(frequency_hz) or frequency_hz <= 0:
        raise ValueError("frequency_hz must be finite and positive")
    if samples_per_cycle < 4:
        raise ValueError("samples_per_cycle must be at least 4")

    samples = [
        peak_voltage * math.sin(2 * math.pi * index / samples_per_cycle)
        for index in range(samples_per_cycle)
    ]
    half = [max(value, 0.0) for value in samples]
    full = [abs(value) for value in samples]

    def metrics(values: list[float]) -> dict[str, float]:
        mean = sum(values) / len(values)
        rms = math.sqrt(sum(value * value for value in values) / len(values))
        return {"mean_voltage": mean, "rms_voltage": rms}

    return {"half_wave": metrics(half), "full_wave": metrics(full)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--peak-voltage", type=float, default=5.0)
    parser.add_argument("--frequency-hz", type=float, default=50.0)
    parser.add_argument("--samples-per-cycle", type=int, default=200)
    args = parser.parse_args()
    try:
        result = analyze(args.peak_voltage, args.frequency_hz, args.samples_per_cycle)
    except ValueError as error:
        parser.error(str(error))
    for name, values in result.items():
        print(f"{name.replace('_', ' ').title()}")
        print(f"  sampled mean: {values['mean_voltage']:.6g} V")
        print(f"  sampled RMS:  {values['rms_voltage']:.6g} V")


if __name__ == "__main__":
    main()
