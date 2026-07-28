"""Detection statistics for Strand III, "Counting Photons".

Single source of truth for the photon-counting, gain and noise quantities the
detector episode puts on screen. Pure numpy -- no manim imports -- so it is
fully unit-testable.

Conventions
-----------
* **F multiplies variance, not amplitude.** Appendix A of
  `understanding-light-detectors.md` writes

      SNR = eta*N / sqrt( F*(eta*N + D*t) + sigma_r^2 )

  so F is the excess *noise* factor in the variance sense: F = 1 for a
  detector with no multiplication, F = delta/(delta-1) for a long dynode
  chain, F = 2 for a well-developed avalanche (EMCCD, Geiger-mode APD).
  Some vendors quote sqrt(F) under the name "excess noise factor" instead.
  The pair (where F sits, what value you quote) has to travel together: put
  F = 2 into an amplitude-convention formula and the EMCCD penalty comes out
  as 2x instead of the correct sqrt(2)x.
* **Poisson everywhere.** variance = mean. That is the low-occupancy limit
  (n_bar << 1), which is right in the visible and wrong in the far infrared;
  see the excess-wave-noise note in Appendix A. The episode stays visible.
* Randomness is **seeded**. Every stochastic visual has to be identical
  across renders or the frame check and the pacing pass disagree.
"""

from __future__ import annotations

import numpy as np

SEED = 1234

H_PLANCK = 6.62607015e-34   # J s, exact since 2019
C_LIGHT = 2.99792458e8      # m/s, exact
Q_ELECTRON = 1.602176634e-19  # C, exact since 2019


def photon_energy(wavelength) -> float:
    """Energy of one photon, in joules, from its vacuum wavelength in metres."""
    return float(H_PLANCK * C_LIGHT / wavelength)


def photon_rate(power, wavelength) -> float:
    """Photons per second in `power` watts at `wavelength` metres.

    This is the number S1 rests on: a milliwatt is 2.8e15 photons/s at 550 nm,
    but a femtowatt is only 2.8e3 -- still a lot, and still a *countable* lot.
    """
    return float(power / photon_energy(wavelength))


def poisson_counts(mean, n, seed=SEED) -> np.ndarray:
    """`n` counts drawn from a Poisson process of the given mean.

    S9 prints these on screen. They must be sampled, not invented: the whole
    scene is the claim that the scatter is a property of the light, and a
    hand-picked sequence would be a caption of that claim rather than evidence
    for it.
    """
    return np.random.default_rng(seed).poisson(mean, size=n)


def shot_noise(mean) -> float:
    """Standard deviation of a Poisson count: sqrt(N). The floor in S9."""
    return float(np.sqrt(mean))


def relative_shot_noise(mean) -> float:
    """Fractional uncertainty from photon statistics alone: 1/sqrt(N).

    100 photons -> 10%. A million -> 0.1%. No detector changes either number.
    """
    return float(1.0 / np.sqrt(mean))


def excess_noise_factor(delta, stages) -> float:
    """Variance-convention F for a cascade of `stages` each with gain `delta`.

    Each stage adds its own fluctuation, damped by all the gain ahead of it:

        F = 1 + 1/d1 + 1/(d1 d2) + ... + 1/(d1 d2 ... dn)

    which for identical Poisson stages is the geometric partial sum
    sum_{k=0..n} delta^-k. Only the first stage matters much, which is why a
    photomultiplier's *first* dynode is the one that gets designed carefully.
    delta = 4 over ten stages gives F = 1.333: noisy, but nothing like a fully
    developed avalanche at F = 2.
    """
    delta = float(delta)
    if delta <= 1.0:
        raise ValueError("secondary yield delta must exceed 1")
    k = np.arange(0, int(stages) + 1, dtype=float)
    return float(np.sum(delta**-k))


def excess_noise_limit(delta) -> float:
    """F for an infinitely long dynode chain: delta/(delta-1)."""
    delta = float(delta)
    if delta <= 1.0:
        raise ValueError("secondary yield delta must exceed 1")
    return float(delta / (delta - 1.0))


def cascade(delta, stages, n=1, seed=SEED) -> np.ndarray:
    """Simulate `n` dynode cascades, returning the final electron count of each.

    Each electron entering a stage independently produces a Poisson(delta)
    number of secondaries. This is what S5 shows: identical single photons in,
    visibly different totals out, because every collision is a coin flip.
    """
    rng = np.random.default_rng(seed)
    out = np.ones(int(n), dtype=np.int64)
    for _ in range(int(stages)):
        out = rng.poisson(delta * out)
    return out


def snr(N, eta=1.0, F=1.0, D=0.0, t=1.0, sigma_r=0.0) -> float:
    """Appendix A's signal-to-noise ratio.

        SNR = eta*N / sqrt( F*(eta*N + D*t) + sigma_r^2 )

    `N` incident photons per measurement, `eta` quantum efficiency, `F` the
    variance-convention excess noise factor, `D` dark electrons per second,
    `t` integration time, `sigma_r` read noise in electrons rms.

    Everything practical in detector selection is a question of which term in
    that denominator is winning, which is exactly what S14 shows.
    """
    signal = eta * N
    variance = F * (signal + D * t) + sigma_r**2
    return float(signal / np.sqrt(variance))


def crossover_flux(sigma_r, F=1.0) -> float:
    """Detected photons per measurement where shot noise overtakes read noise.

    Set F*eta*N = sigma_r^2. With sigma_r = 1.5 e- and F = 1 this is
    2.25 e-/pixel/frame -- the "about two" that decides camera choice in S11.
    Below it the read noise dominates and gain is free money; above it the
    light's own randomness dominates and gain costs sqrt(F).
    """
    return float(sigma_r**2 / F)


def gain_penalty(F) -> float:
    """SNR cost of multiplication once you are shot-noise limited: sqrt(F).

    F = 2 for a well-developed avalanche, so the penalty is sqrt(2) -- exactly
    equivalent to halving quantum efficiency, which is why an EMCCD is a trade
    and not a free win.
    """
    return float(np.sqrt(F))


def etendue(area, solid_angle) -> float:
    """Area times solid angle, the quantity no passive optic can shrink.

    S12's whole argument. Trade one factor against the other freely; the
    product is conserved, and beating it would let you make an image hotter
    than its source.
    """
    return float(area * solid_angle)


def collection_solid_angle(radius, distance) -> float:
    """Solid angle a disc of `radius` subtends at `distance`, in steradians.

    Exact for an on-axis point source: 2*pi*(1 - cos(theta)). In the small
    -angle limit this is pi*r^2/d^2, which is where "halve the working
    distance, quadruple the light" comes from -- but the exact form is used
    here because S12 draws wide cones, where the approximation is visibly off.
    """
    theta = np.arctan2(radius, distance)
    return float(2.0 * np.pi * (1.0 - np.cos(theta)))


def collected_fraction(radius, distance) -> float:
    """Fraction of an isotropic emitter's output caught by that disc."""
    return float(collection_solid_angle(radius, distance) / (4.0 * np.pi))
