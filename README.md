# Rectifier Circuit Analysis

A dependency-free Python simulation comparing ideal half-wave and full-wave rectification of a sampled sinusoidal input. This is a numerical ideal-diode demonstration, not a physical circuit simulation or measured result.

## Objective and working principle

The tool samples `v(t) = Vpeak * sin(2*pi*f*t)`. An ideal half-wave output is `max(v(t), 0)`; an ideal full-wave output is `abs(v(t))`. It reports sampled mean and RMS values for each output. The model omits diode drops, source impedance, filter capacitors, load dynamics, and ripple behavior.

## Tools and requirements

- Python 3.9+
- Standard library only

## Run and test

```sh
python3 src/rectifier_analysis.py
python3 src/rectifier_analysis.py --peak-voltage 5 --frequency-hz 60 --samples-per-cycle 120
python3 -m unittest discover -s tests -v
```

GitHub Actions runs the unit tests on pushes and pull requests.

## Circuit diagram and output

No hardware circuit or measurements are included. The command prints numerical sample-based mean and RMS values; those are approximations dependent on sample count.

## Applications

Compare ideal rectification and introduce average/RMS measurements before studying non-ideal components.

## Future improvements

Model diode forward drop, a resistive load, and capacitor filtering with documented numerical assumptions and tests.

## License

MIT; see [LICENSE](LICENSE).
