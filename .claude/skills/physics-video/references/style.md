# House style

Settled conventions. Reach them through the `Typography` helpers on
`BaseScene` / `Base3DScene` (`shared/scenes.py`) - never hand-roll `Text()` in
a scene, because that is how size, face and colour drift apart between scenes.

## Structure of a scene

Every scene opens with a **Title Case question** pinned top and lands on a
**sentence case takeaway** pinned bottom. Captions sit wherever the drawing
needs them.

Titles are questions because each scene answers the one it opens with, which
gives the series a spine. Half questions and half statements reads as
accidental. The one sanctioned exception is a *mid-scene* title change that
delivers the answer (S9 of the polarization series does this).

```
What Does the Phase Control?          <- pin_title, Title Case, question
        ...the animation...
   δ = 100°   (elliptical)            <- conclusion, sentence case, pinned bottom
```

Title Case rule: capitalise everything except articles (a, an, the),
coordinating conjunctions (and, but, or, nor, for, so, yet) and prepositions of
three letters or fewer (to, of, in, on, at, by). So "How to Model
Polarization", "What Happens to Polarization With Matter?".

## Typography

| Role | Helper | Size | Colour |
|---|---|---|---|
| Scene title | `pin_title` | 36 | FG |
| Takeaway | `conclusion` | 32 | HIGHLIGHT |
| Caption | `caption` | 28 | MUTED |
| Annotation on a drawing | `annotation` | 22 | MUTED |
| Displayed equation | `MathTex` | `MATH_SIZE` 34 | |
| Symbol labelling a drawing | `MathTex` | `MATH_LABEL_SIZE` 30 | |
| The one hero equation | `MathTex` | `MATH_DISPLAY_SIZE` 72 | |

- **All prose is sans.** A serif face appears *only* inside mathematics, so an
  equation reads as a different kind of object from a caption. Use Unicode for
  the odd symbol in prose (δ, η, °, →, û) rather than dropping into LaTeX
  mid-sentence.
- **Case:** titles Title Case, everything else sentence case.
- **No dashes** in on-screen text, ever. Use a colon, a comma, or two
  sentences. Next to an equation a dash reads as a minus sign.
- **No terminal period** on a single-line caption or takeaway.
- **Definitions** use `definition(term, lines)`: term in bold, italic `def.`
  beside it, body centred underneath. One format for every term defined.

## Layout

### The three-band layout

A scene uses the whole frame in three bands:

- **top** - title, plus the beat's caption as a subtitle. Full width, centred.
- **middle** - the content. When a scene has a supporting visual *and* a block
  of maths, make these two columns: visual left, maths right of centre, so the
  content spans the frame instead of clustering in one half.
- **bottom** - the takeaway. Full width, centred.

The failure mode to look for is content crowding the top half with a dead
lower third, or filling the left two thirds with an empty right third. Watch
the *whole* scene for this: a band can be full early and empty later, as S3's
bottom was once its captions faded. If a caption is still true, keep it up. S4 had
both, plus a supporting plane floating at its own vertical centre, unrelated to
the maths it was recalling.

Note the deliberate asymmetry: top and bottom bands are screen-centred because
they span the frame; the maths sits right of centre to balance the visual on
the left. **A caption that labels a column sits on that column; a caption that
is a subtitle stays screen-centred.** Both are correct, and confusing the two
is what makes a layout look accidental.


**Centre things properly.** `caption()` takes `below=`/`above=` for vertical
placement - use those instead of calling `.next_to()` on the result, because
`next_to` sets *both* coordinates and silently undoes any column placement.

**Off-centre captions belong to a column**, not a hand-picked x:

```python
self.caption("Temporal coherence", column=(1, 3))        # column 1 of 3
self.caption("A detector integrates...", column=(1, 4, 3))  # cols 1-3 of 4
```

Two captions each sized to their own text and parked near their own drawings
will reach into each other. A column shrinks the line to fit and centres it, so
they cannot collide however the wording changes later.

**Repeated peers go side by side, not stacked.** Two objects of the same kind
(the Eₓ and E_y phasor dials in S3) read as a list when stacked and as peers
when placed side by side, and a horizontal pair balances a square panel
opposite it. Side by side also puts their readouts at the same height, which
matters when the point is to compare them.

**A row of captions gets one shared size.** `fit_columns(mobs, columns)` scales
the whole set by the single worst-case factor. Fitting each to its own column
independently keeps them apart but leaves them visibly different sizes, which
reads as sloppy. If the shared factor comes out small, the text is too long -
add a line break rather than accept tiny type.

**Multi-line text is centred automatically** because `_text_block` splits on
`\n` into one `Text` per line and arranges them. A single multi-line `Text` is
left-aligned inside its own block, which looks like a centring bug.

**Width guard.** The helpers shrink anything wider than `SAFE_WIDTH` (12.8). It
is a backstop, not a licence: a line that trips it is too wordy. Silent
clipping at the frame edge is invisible until someone watches that exact
second, which is why this is enforced in code.

## Text budget

Aim per scene: **one title, one takeaway, and at most two captions.** Equations
are separate and should also be few - S4 carries four short lines and that is
the upper end.

Cut in this order when a scene feels full:
1. Any caption that restates what an animation already shows (a caption naming
   a term the viewer just watched get boxed is pure redundancy).
2. Any second example of the same idea (the explicit 45° case was cut from S4
   for this reason).
3. Any line that belongs in the narration rather than on screen. The screen
   should never claim more than the animation demonstrates - if the honest
   version of an argument needs a caveat, the caveat goes in `SCRIPT.md`.

## Wording

- "project", not "mix".
- "depolarization", not "drift".
- American spelling (-ization).
- Correct English throughout, including in dictated lines: fix "driven
  stronger" to "driven more strongly" and say that you did.

## Ending a series

Close on the hero equation and the takeaway, then a **next-episode teaser**: a
framed thumbnail that quotes a scene the viewer has already watched, so it
reads as "more of that" rather than an unrelated card. The teaser keeps the
house structure - a Title Case title pinned top (morph the existing one) and a
takeaway pinned bottom.
