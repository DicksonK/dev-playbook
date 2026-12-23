# Hold, then send: an undo for one-tap actions

**What it is.** A one-tap action (a check-in, "mark as done") that is saved at
once but **held back for a few seconds before it is sent**, with an Undo:

> Arrived, Fuel stop: saved. Sending in a few seconds. **Undo**

One tap is fast, and one tap is easy to get wrong with a phone in one hand.
Holding for a moment gives a free undo with no confirmation dialog.

## How it works

1. **Tap:** save the action to the device's queue at once (so it survives a
   crash or a lost signal), and start a timer (about 8 seconds).
2. **During the hold:** show the line above with Undo. Ignore a second tap of the
   same kind (a slip of the thumb, not a second action).
3. **Undo:** remove it from the queue. Say "taken back. Nothing was sent."
4. **Timer ends:** send it. Then say what happened, in words, with the time:
   "sent 9:41 am. Everyone following can see it." With no signal: "saved on this phone, not
   sent yet. It will send by itself when there is signal. **Undo**" (still
   undoable until it leaves the phone).
5. **A small stamp** (the kind, the place, the time) lands on the screen with a
   short vibration where the phone allows it, so the action feels done.

## Details that mattered

- The status line is a `role="status"` region, so it is announced.
- Never show "sent" in the success colour until the server has confirmed it.
- Keep the held item in the same queue as everything else; the hold is only a
  delay on sending, not a separate store.
- An action that must reach people at once should not be held. (Better still,
  ask whether the app can really deliver it at once; see
  [honest features](../patterns/honest-features.md).)

## Check

- Tap then Undo: nothing reaches the server.
- Tap with no signal, then go online: it arrives once, with the time it was
  tapped.

To take back something already saved or sent, see
[an undo that checks](../patterns/undo-that-checks.md).
