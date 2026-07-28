# Physics rigor

Real errors have shipped in this repo, survived several review passes, and were
found only when someone asked "should we be more honest?". Treat this as a
checklist, not a reading.

## Rules

**Verify every quantitative claim numerically before it goes on screen.** It
costs one `uv run python -c ...` and it has caught errors that looked right to
everyone.

```bash
uv run python -c "
import numpy as np
Ex, Ey = 1.3+0.4j, -0.7+0.9j
E = np.array([Ex, Ey])
print(np.vdot(E,E).real, abs(Ex)**2+abs(Ey)**2)   # equal: no cross term
"
```

**State the convention with the result.** A sign or an index order is only
meaningful next to the convention that fixes it. Never cite a textbook for a
sign without also citing the time convention it uses.

**Distinguish computed from asserted.** If a number on screen is a stand-in
rather than a simulation result, say so in the source. S5's P is measured off
an ensemble; S10's η is the Gaussian Schell-model form evaluated directly.
Both are fine; only one is a computation, and the code says which.

**When the physics contradicts the storyboard, the physics wins** - and the
storyboard usually gets *better*. The S4 correction turned a wrong identity
into the actual reason an analyser is needed.

## Errors already found here (do not reintroduce)

**`|E|²` has no cross term for orthogonal components.**
`⟨|E|²⟩ = Iₓ + I_y` exactly. The cross term `2Re⟨EₓE_y*⟩` appears only when you
project onto a direction that is not a basis vector - which is precisely what a
polarizer does. An earlier cut wrote `|E|² = |Eₓ|²+|E_y|²+2Re(EₓE_y*)`, which is
false *and* inverted the lesson. (A cross term does appear when two beams of the
*same* polarization interfere - a different setup.)

**Fringe visibility from polarization is `|cos Δ|`, not `cos²Δ`.**
The interference term carries the vector overlap `e₁·e₂ = cos Δ`. `cos²Δ` is
Malus' law for analyser transmission, a different quantity. They agree at 0° and
90° - the only two angles the scene drew - which is exactly why the bug
survived. Beyond 90° the fringes *invert* rather than merely fading.

**Orientation drift alone cannot depolarize.**
Rotating an ellipse never changes its handedness, so an orientation-only average
is pinned at `P = 2ab/(a²+b²)` - 0.72 for the axes used - and can never reach
zero however long it runs. Real depolarization scrambles shape and handedness
too: random-walk the *Stokes direction*.

**DOP of an ensemble is the length of the mean Stokes direction.**
J is linear in the Stokes vector, so `P = |⟨n⟩|`. This makes an honest
depolarization curve trivial to compute and it starts at exactly 1 by
construction.

**W and J differ by a transpose.** This project uses `J_ij = <E_i E_j*>`
(conjugate on the second index) and `W_ij = <E_i*(r1) E_j(r2)>` (conjugate on
the first). So the single-point collapse is `J_ij = W_ji(r,r)`, **not**
`W_ij(r,r)`. Both orderings are standard; the mismatch is internal.

**The Stokes S3 sign follows the time convention.** This project uses
`e^{+iωt}`, giving `S3 = i(J_yx − J_xy)`. Born & Wolf use `e^{-iωt}` and write
the opposite sign. The code was right and the citation was wrong. Flipping one
without the other silently swaps the handedness of the Poincaré poles.

## The quantum point of view (series-wide stance)

Never present light as "a wave and a particle". There is one electromagnetic
field; photons are its quanta; a laser or lamp puts enormous numbers of quanta
into one mode, and *that* is why the classical wave description works. Say this
once, early, then work in that regime deliberately.

This is cheap to do honestly, because **polarization is the part of light that
quantisation does not change**. The Jones vector *is* a qubit state, and the
Poincaré sphere *is* the Bloch sphere: pure states on the surface, mixed states
inside, and depolarization is exactly decoherence of that qubit. So the
classical treatment of polarization is exact, not approximate. What quantisation
changes is photon statistics, i.e. *how much* light there is.

Two things a QED-consistent telling must not say:

- **"The detector squares the field."** Photodetection is absorption of quanta;
  the rate involves the *normally ordered* field correlation, which is precisely
  why vacuum fluctuations do not make detectors click. "Absorbs quanta at a rate
  set by the square of the field" is both true and no harder to say.
- **"Nothing here is statistical."** No state of light has a noiseless field;
  even a coherent state carries vacuum fluctuations in its quadratures. What is
  definite about a polarized beam is its *polarization* (a pure state, a point
  on the sphere's surface), not its field amplitude.

Separately, and not a QED point: avoid claiming the optical field can *never* be
sampled directly. Attosecond and petahertz field-sampling techniques do measure
sub-cycle field waveforms. "Far faster than any ordinary detector can follow" is
the honest phrasing.

## Nuance worth keeping

Do not flatten these into a slogan; the honest version is more interesting.

- **Is depolarization continuous?** Both, at different levels. The
  ensemble-averaged `P(z)` is smooth, because propagation obeys a linear
  transfer equation. A *single* realization is not: each scattering event kicks
  the state discontinuously. Genuine discontinuities in P come from interfaces
  and optical elements (a polarizer snaps P to 1), i.e. from *space*, not from
  propagation. And P is not always monotonic - Mie scattering's "polarization
  memory" lets circular outlive linear, and some media repolarize light.

- **Why E and not B?** The honest reason is measurement access, not that B is
  uninformative. Magnetic polarization carries real physics (magneto-optics,
  Faraday rotation, magnetometry); it is simply much harder to get at optical
  frequencies. The argument that `B = k̂×E/c` makes B redundant is weak - it
  holds only for a plane wave in vacuum.

- **The magnetic force on a bound charge** points along **k** (radiation
  pressure), not sideways, and runs at **2ω**, since `v ~ cos ωt` while
  `B ~ sin ωt`. Its smallness is the `v/c` factor. The doubled frequency makes
  it visibly a different thing from the electric drive, which is worth
  animating.
