# Pull to see the sync status, pull further to sync

**What it is.** On a phone, the "All changes synced" line is hidden while all is
well, so every screen starts higher. A small pull down shows it, a longer pull
syncs, and it appears by itself when something needs a look.

```
 resting        small pull                   past the mark        let go
┌──────────┐  ┌───────────────────────┐  ┌──────────────────┐  ┌──────────┐
│ Title    │  │ ◔ Pull to sync        │  │ ● Release to sync│  │ ✓ Synced │
│ …        │  │ All synced · 5 min ago│  │ …                │  │ just now │
└──────────┘  └───────────────────────┘  └──────────────────┘  └──────────┘
```

## How it works

- **The pull:** start only with one finger, at the top of the page. Move the band
  half as far as the finger, up to a maximum, so it feels like it resists. The
  mark at about 64px worked well.
- **A ring fills** as the pull nears the mark, turns while syncing and becomes a
  tick. Words sit beside it at every stage.
- **Letting go early** just closes the band. Looking costs nothing.
- **Passive listeners** on the window, so scrolling and the system's own bounce
  are never blocked.
- **Ignore pulls that start** in a field, a sheet or a drag handle.
- **Lists only.** Leave it off forms, where a stray pull is likely.

## When it shows by itself

- Offline, with how many changes are waiting.
- A change still unsent after about 5 seconds. A quick send is not news.
- A sync that failed, in plain words, saying it will retry.
- An edit that was replaced by someone else's.

## Also

- A gesture is invisible, so put a **Sync now button** and the same line
  somewhere findable, such as settings.
- On wide screens there is room: keep the line visible.
- Use `aria-live="polite"` on the band, and stop the spinner turning with reduced
  motion.

## Check

- Pull a little, pull far, and pull while offline. Drag a sheet and a sortable
  row from the top of the page: neither starts a sync.
- Try it on a real phone, installed to the home screen, where the system's own
  bounce is in play.
