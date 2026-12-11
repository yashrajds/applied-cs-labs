"""Band-power estimate for a synthetic EEG-like signal; educational only."""
import numpy as np

FS = 256
BANDS = {"delta":(1,4),"theta":(4,8),"alpha":(8,13),"beta":(13,30),"gamma":(30,45)}

def band_power(signal, sample_rate=FS):
    """Return mean spectral magnitude squared in each half-open frequency band."""
    signal = np.asarray(signal, dtype=float)
    if signal.ndim != 1 or signal.size < 2 or sample_rate <= 0:
        raise ValueError("need a 1-D signal with >=2 samples and a positive sample rate")
    window = np.hanning(signal.size)
    centered = (signal - signal.mean()) * window
    spectrum = np.fft.rfft(centered)
    hz = np.fft.rfftfreq(signal.size, d=1 / sample_rate)
    power = np.abs(spectrum) ** 2 / (window @ window)
    return {name: float(power[(hz >= lo) & (hz < hi)].mean())
            for name, (lo, hi) in BANDS.items()}

if __name__ == "__main__":
    rng = np.random.default_rng(7)  # fixed seed keeps the demo repeatable
    t = np.arange(FS * 8) / FS
    synthetic = 18*np.sin(2*np.pi*10*t) + 7*np.sin(2*np.pi*22*t) + rng.normal(0,4,t.size)
    print("Synthetic 10 Hz + 22 Hz signal with seeded noise; not clinical data.")
    for name, value in band_power(synthetic).items():
        print(f"{name:>5}: {value:8.2f}")
