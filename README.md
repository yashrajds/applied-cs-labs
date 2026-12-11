# Applied CS Labs

> Small computational studies at the intersection of software and the sciences.

Computer science is the through-line: represent a problem, choose an algorithm, inspect its limits, and make the result reproducible. These are original educational implementations, written as compact starting points for study. They are not clinical, flight-certified, forensic, or production systems.

## Four small investigations

| Lab | Computational idea | Run |
|---|---|---|
| [Neural signal](neuroscience/eeg_bandpower.py) | DFT and band-power estimation on synthetic EEG-like data | `python neuroscience/eeg_bandpower.py` |
| [Orbit mechanics](aerospace/orbital_period.py) | Two-body circular-orbit calculations and unit conversion | `python aerospace/orbital_period.py` |
| [Evidence integrity](forensics/hash_manifest.py) | SHA-256 manifests and verification for files | `python forensics/hash_manifest.py create ./evidence.json ./sample.bin` |
| [Predictive analytics](data-science/linear_fit.py) | Ordinary least-squares fit, residuals, and R² | `python data-science/linear_fit.py` |

### One method across four fields

```text
raw observations → representation → algorithm → measurable output → limits
```

The subject changes; the engineering questions recur: What assumptions went into the model? Can the result be reproduced? How do we detect bad inputs? What does the output *not* tell us?

## Start here

- Python 3.10+
- NumPy only for the neural-signal example (`python -m pip install numpy`)
- The other three examples use the Python standard library

Each script includes a runnable demonstration. The forensic tool accepts explicit file paths and never modifies evidence files. All examples are deliberately small enough to inspect line by line.

## Scope and attribution

The code here is an independent educational starting point and does not copy code from the upstream projects. Separate repositories on this profile are clearly marked as **learning forks** and retain their original maintainers and source links; they are study references, not claims of authorship or contribution.

## Next study questions

- Neural signal: compare the simple windowed spectrum with Welch's method and quantify leakage.
- Orbit mechanics: compare the circular estimate with an eccentric two-body orbit.
- Evidence integrity: define a versioned manifest schema and test tamper detection.
- Regression: add numerical stability checks and compare against a trusted library.

These are questions for future work, not completed features.
