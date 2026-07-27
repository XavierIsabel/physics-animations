# Manim traps

Each of these cost a debugging cycle in this repo. Read before writing scene
code.

## Degenerate geometry

Anything driven by a sinusoid passes through zero twice a cycle, and several
mobjects break there.

- **Zero-length `DashedLine` raises `IndexError`** inside `DashedVMobject`.
  Guard it; see `dashed()` in `s3_phasors.py`. Symptom: the render dies partway
  with a bare IndexError and no obvious cause.
- **Zero-length `Arrow`** has no direction and renders as a stray blob. Guard
  it; see `arrow()` in `s2_why_electric.py` - return an empty `VGroup()`
  through the crossing.

## Text

- **A multi-line `Text` is left-aligned** inside its own block. Split on `\n`
  into one `Text` per line and `arrange(DOWN)` to centre them.
  `Typography._text_block` does this.
- **`next_to()` sets both coordinates**, so calling it after a column helper
  silently undoes the column's x. Apply column placement *last* - use
  `caption(..., below=, above=)`.
- **`MathTex` glyph order is not source order.** TeX emits a superscript before
  its subscript, so in `E_i^*` the `*` comes before the `i`. Splitting a
  `MathTex` into parts and indexing them colours the wrong glyph. Index the
  flattened glyph list instead, and confirm with `index_labels(mob[0])` on a
  still render before relying on the indices.

## Layout

- **`Mobject.width` is not always `right - left`.** For `NumberPlane` they
  disagree badly. Use `get_left()/get_right()/get_top()/get_bottom()` for real
  screen extents.
- **Shrinking an axis `x_range` does not shrink it on screen.** Manim maps
  whatever range you give onto the same screen length, so a smaller range just
  scales the contents up. Set `x_length`/`y_length`/`z_length` explicitly.
- **In a 3/4 camera the depth axis projects nearly along the screen
  horizontal.** Offsetting a label "into" the depth direction slides it
  sideways into your curves rather than away from them. Only the vertical axis
  buys real clearance. Probe several candidate positions with one still render
  rather than guessing.

## Updaters and animation

- **`always_redraw` mobjects fight animations.** `FadeOut`, `Transform` and
  friends are overridden by the updater. Call `clear_updaters()` (recursive by
  default) before animating such a group.
- **A `TracedPath` plus a vector that passes through zero can leave the screen
  empty.** S7 was blank on a large fraction of frames while its readout still
  quoted an angle. Draw the locus persistently and let the moving vector ride
  it.
- **Derive animated targets from `run_time`.** A pacing pass that stretches
  `run_time` while leaving a phase target alone silently halves the speed - S2
  ended up at one cycle per 6.2 s instead of 2.4 s and merely looked "sluggish".
  Use a helper that takes seconds once:

  ```python
  OMEGA = 2.6   # rad/s on screen
  def oscillate(seconds, *extra, rate=rate_functions.linear):
      self.play(ph.animate.set_value(ph.get_value() + OMEGA * seconds),
                *extra, run_time=seconds, rate_func=rate)
  ```

## 3-D scenes

- Typography helpers return screen-space mobjects; a `ThreeDScene` must pass
  them to `add_fixed_in_frame_mobjects` itself.
- Use `add_fixed_orientation_mobjects` for labels attached to 3-D positions so
  they stay readable.
- **Plotted states and axis labels collide.** If a state sits exactly on an
  axis end, the axis label lands on it at every camera angle. Put axis labels
  on the *unused* end (see `s8_poincare.py`).
- Make an animated point land on **exact** values. Stopping at `alpha = 0.12`
  instead of `0` left a dot 0.48 units short of the state it was travelling to,
  which reads as a bug.

## Performance

- Rebuilding `Arrow3D` cone meshes every frame is ~40x slower than stroke-based
  `Line`s; `shared/em.py` uses lines for the field comb for this reason.
- `always_redraw` on a group of dozens of mobjects is fine at `-ql`; check
  before committing to it at `-qh`.
