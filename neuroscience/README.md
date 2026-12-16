# Neural Signal Lab

A small signal-processing study: generate a reproducible synthetic signal with two known components, transform it to the frequency domain, and compare average spectral power across conventional frequency bands.

## Run

```bash
python -m pip install numpy
python neuroscience/eeg_bandpower.py
```

## Computational ideas

- Discrete Fourier transform with a Hann window
- Frequency-bin selection and band aggregation
- Fixed random seed for repeatable synthetic noise

## Scope

The input is fabricated; there is no human EEG data here. This is a signal-processing exercise, not a clinical or cognitive inference tool. Next step: compare its output with Welch power spectral density and study spectral leakage.
