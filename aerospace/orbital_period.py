"""First-order circular orbit estimates around Earth (ideal two-body model)."""
import math

EARTH_MU = 3.986004418e14       # m^3/s^2
EARTH_RADIUS = 6_371_000.0      # mean radius, m

def circular_orbit(altitude_km):
    """Return speed (km/s) and period (minutes) at a positive altitude in km."""
    if not math.isfinite(altitude_km) or altitude_km <= 0:
        raise ValueError("altitude must be finite and positive")
    r = EARTH_RADIUS + altitude_km * 1000
    speed = math.sqrt(EARTH_MU / r)
    period = 2 * math.pi * math.sqrt(r**3 / EARTH_MU)
    return speed / 1000, period / 60

if __name__ == "__main__":
    altitude = 400.0
    speed, period = circular_orbit(altitude)
    print(f"Ideal circular orbit at {altitude:.0f} km")
    print(f"Speed {speed:.3f} km/s | Period {period:.1f} min")
    print("Boundary: point-mass Earth; ignores drag, oblateness and perturbations.")
