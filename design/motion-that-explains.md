# Motion that says what just happened

**What it is.** A small set of short movements, each answering a question: did it
save, where did it go, what changed? Anything that answers nothing is left out.

## The set

| Moment | Motion | It says |
|---|---|---|
| Saved | A tick draws in the button before the form closes | It worked |
| Card dealt with | It folds away; a skipped one slides off | It left the list, and how |
| Undo | The row glows once where it reappears | Here it is |
| Next or previous month | Content slides the way time moved | Which way you went |
| Two- or three-way switch | The thumb slides across | What is on now |
| Something new arrived | The badge bumps, only when the count goes up | Look here |
| Charts on opening | Bars grow from the baseline | Nothing new: keep it brief |

## Rules that held up

- **One motion per change.** If the total rolls, do not slide its card as well.
- **200 to 300ms for most,** and leaving is faster than arriving.
- **Ease out when arriving** (`cubic-bezier(0.16, 1, 0.3, 1)`), ease in when
  leaving.
- **At most one featured moment,** such as rings that draw themselves, and only
  the first time each day. Remember the date on the device.
- **Move `transform` and `opacity`** where you can. Animating height is fine for
  one closing row, not for a long list.
- **Never make someone wait.** Save first, then animate.
- **Reduced motion shows the finished state at once.** Any code that waits for an
  animation must then wait 0ms, or the app feels stuck.

```ts
const reduced = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const afterMotion = (ms: number) =>
  new Promise<void>((done) => setTimeout(done, reduced() ? 0 : ms));
```

## Choosing them

Show each idea moving, in a page of small demos, and let the person pick. Motion
cannot be judged from a description.

## Check

- Do each action twice quickly: nothing is lost and nothing stacks up.
- With reduced motion on, every action still works and ends in the same state.
