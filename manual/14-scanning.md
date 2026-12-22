## 14. Scanning

### What it's for

Walk channels or a frequency range on the active slot and stop on activity.

### Using it

1. SIDE2 scans the zone or the band: the active slot's zone on a channel, its band on a VFO. `SCN` shows in the status bar.
2. On a hit, the scan stops and resumes by the resume rule. Press \* to skip a nuisance hit for the rest of this scan (hint bar "\* Skip").
3. On the scan screen, digits add or remove zones from the set being scanned.
4. SIDE2 stops. The slot returns to where it started, or stays on the last hit.

**Three kinds of skip:** a channel's Skip flag (kept); a range preset's skipped frequencies (up to 48, kept); a nuisance skip (this scan only).

### Screens

No mock-up yet.

### Settings

| Menu | Setting | Values | Default |
| --- | --- | --- | --- |
| 0 1 2 | Resume | 1–10 s after the carrier drops, when the carrier drops (2 s after), stop on hit | 5 s |
| 0 1 3 | Priority check | Off, every 1–5 s | 2 s |
| 0 1 4 | Range presets | Up to 16: name, start, end, step, mode, resume (Global or its own), 48 skips | 2 m, 70 cm, airband, marine |
| 0 1 5 | Skip list | View and clear this scan's nuisance skips | — |
| 0 1 6 2 | Direction | Up, down | Up |
| 0 1 6 3 | Scan inputs | Off, on: channel scans also listen on each channel's TX frequency (SCAN-22) | Off |
| 0 1 6 4 | Return to | Start, last hit | Last hit |

> **Spec: running a scan**
>
> - **SCAN-1** SIDE2 starts and stops a scan on the active slot; `SCN` shows in the status bar while it runs.
>     - **SCAN-1.1** BACK on the scan screen goes home with the scan still running. BACK on home, while a scan runs, opens its scan screen again with the scan untouched (no stop, no restart): the active slot's scan, or the first slot scanning if the active slot isn't. With nothing scanning, BACK on home does nothing (decision 607, ferrite#744).
> - **SCAN-2** Targets: current zone, a zone set, All, a band view, Nearby, or a range preset. The target setting (once 0 1 3) is out of the menu until it is judged worth building (MENU-33, decision 256): SIDE2 scans the active slot's zone, or its band on a VFO; a range preset is scanned with SIDE2 in its list (SCAN-27).
> - **SCAN-3** The zone set is the slot's zone and the zones picked with digits on the scan screen, numbered as the zone list and Console number them: 1–9 for zones 1–9, 0 for zone 10 (a toast says "Zone 3 added" / "removed"; a 2-byte mask in the App; ferrite#632, decision 586: 0.9.14 counted from 0, so 3 added the fourth zone). A channel scan walks the slot's zone first, then each added zone in turn, each in number order (decision 333: a list the UI answers position by position, SCAN-25). Zones marked "scan all" don't join it yet.
> - **SCAN-4** A channel scan walks channels in number order; a range scan walks start to end at the preset's step and mode (VFO-20).
    - **SCAN-4.1** A VFO's band scan walks the band at the slot's step when it differs from the band's own (8.33 kHz on airband: 118.000, 118.00833, 118.01667, ...), from the band's start to its end; a step under 2.5 kHz keeps the band's step, so a scan never crawls (ferrite#735).
> - **SCAN-5** Resume: the set time after the carrier drops, when the carrier drops, or never (stop on hit). A zone's own rule overrides the radio's.
>     - **SCAN-5.1** A timed resume (1–10 s) counts from the moment the carrier drops, not from the hit: the scan stays on the hit while the signal is there, and goes on once the set time has passed with no carrier. If the carrier comes back before then, the scan stays, and the time starts again at the next drop (decision 562).
> - **SCAN-6** Stopping with SIDE2 returns to the start or stays on the last hit, per Return to (0 1 6 4: Last hit by default, decision 434; a radio with saved settings keeps its choice). The last hit is the last frequency the scan stopped on: the slot's VFO moves there, or on a channel scan the slot goes to that channel, as a PTT on a hit does (SCAN-19).
> - **SCAN-7** The scan screen shows the target, resume rule, position, hits (time, frequency or name, signal) and skip count.
>     - **SCAN-7.1** A channel scan's target is "Zone NAME" ("No zone" for the implicit zone, CHAN-37), then the zones added with digits (SCAN-3) after one "+": the digits that add them, in zone order, for up to four ("Zone Repeaters +1230", 0 being zone 10), past four how many ("+7 zones"). It always fits its row: a long zone name is shortened to the room left, the added zones never (decision 513, ferrite#308).
> - **SCAN-8** Scanning keeps the receivers awake; it pauses while the crossband repeater runs.

> **Spec: skip, priority, speed**
>
> - **SCAN-9** A channel's Skip flag leaves it out of every scan.
> - **SCAN-10** A range preset's skipped frequencies (up to 48) are never stopped on. They are kept with the preset and read and written over the link (LINK-58).
> - **SCAN-11** \* skips the current hit (hint bar "\* Skip"). A nuisance skip lasts for this scan only, held in RAM, never stored; it works while stopped on a signal and during the resume wait.
> - **SCAN-12** Priority check: the zone's priority 1 and 2 channels, and any channel with the Priority flag (CHAN-24), are checked at the set interval (0 1 3).
> - **SCAN-13** (Smart scan, replaced by SCAN-23's hit list in decision 72.)
> - **SCAN-14** A scan never switches the relay: a range or band target that needs a relay state other than the active slot's is refused, naming the reason. Channel scans pass the channels the relay as it is can't receive (CHAN-26.3), so they never need it. The range preset editor refuses a start or end that would make a preset span 18 or 64 MHz: a toast ("Can't span 64 MHz, one side only"), the edge stays where it was and the editor stays open.
>     - **SCAN-14.1** A channel scan whose list mixes 18–64 MHz channels with ones above 64 MHz scans one side only (CHAN-26.3) and says so as it starts, in a toast: "CB channels only" (the active slot on 18–64 MHz) or "CB channels skipped" (decision 513, Alex). Channels below 18 MHz count for neither side. A zone of one side says nothing.
> - **SCAN-15** A list spanning both bands scans on both chips at once.

> **Spec: scan keys** (decided Oct 6, 2026, after nicFW's scan keys)
>
> - **SCAN-16** On the scan screen, ▲ and ▼ set the direction the scan goes from here; stopped on a hit (or in the resume wait after one) they also leave it at once and go on that way, without counting a skip.
> - **SCAN-17** # on a hit skips it for every scan: a channel scan sets that channel's Skip flag (SCAN-9), saved like any channel edit, and goes on; a range scan adds the frequency to the preset's skipped list (SCAN-10), refused with a toast when its 48 are full; a band scan keeps no list and says so ("\* skips it once").
>     - **SCAN-17.1** # on the Skip list (MENU 0 1 5) clears it all only after the shared confirm ("Clear the skip list?", MENU-23), as the lists beside it ask before deleting; OK still lets one back in. A range scan's # on a hit adds it to the preset's list for good; once the scan has stopped, # adds to no preset.
> - **SCAN-18** \* stays the skip for this scan only (SCAN-11): ▲▼ leave a hit, \* leaves it and counts it as skipped until the scan ends, # leaves it for good.
> - **SCAN-19** PTT on a scanning slot ends the scan. Stopped on a hit (squelch open, or still on it in the resume wait), the slot moves there, onto that channel or its VFO, and transmits; otherwise it transmits where the scan started.
>     - **SCAN-19.1** Stopped on a hit means the scan holds there (the Radio task says so, through the resume wait): passing the last hit's frequency again, or a busy step the scan doesn't stop on, isn't a stop, so the scan screen's hints, \* and PTT stay with the scanning case.
> - **SCAN-20** Scan timings (defaults, to confirm on the bench).
>     - **SCAN-20.1** Each step listens 70 ms (stock's watch dwell), and a carrier counts as a hit from 35 ms after the step's retune on, once the chip's squelch has settled; a priority look listens 70 ms on each priority channel; a range scan's fast pass reads each step for 15 ms (SCAN-21). The chip listens to a step with its squelch open delay at 0 (SQL-17).
>     - **SCAN-20.2** On a hit, a carrier-drop resume waits 2 s after the carrier drops; a timed resume waits its own time instead (SCAN-5.1).
>     - **SCAN-20.3** Up to 8 nuisance skips are held per scan (SCAN-11), and a further \* still leaves the hit and counts it.
>     - **SCAN-20.4** A channel scan stops on a channel with a receive tone (a CTCSS tone or DCS code, set up for the stop as SCAN-28 says) only when that tone is heard. A carrier there holds the step from the moment it counts (SCAN-20.1) while the chip listens for the tone, up to 250 ms for a CTCSS tone and 400 ms for a DCS code (the chip's response times are 75–125 ms and about 171 ms), and it counts as a hit as soon as the tone is heard. When the tone doesn't come in that time, or the carrier drops, the scan goes on to the next stop (decision 585). Channels without a receive tone, and range and band scans, stop on any carrier as SCAN-20.1 says, at the same speed. A priority look (SCAN-12) still stops on its carrier alone, and on a hit the resume follows the carrier (SCAN-20.2).
> - **SCAN-21** Range and band scans take a fast pass: each step reads only the RSSI, for 15 ms (bench-tuned), and a step over the noise floor is held for a full squelch check (the 70 ms step, SCAN-20.1) before it counts as a hit; a false alarm costs one step. The target is at least nicFW's 30 steps a second, measured on the bench. Channel scans keep the 70 ms step. While the active slot's range scan runs, the watch doesn't hop its chip to the other slots on it (but an APRS priority slot, APRS-21.1, keeps its turns), and the receive path stays with the scan's chip for 1 s between the other chip's watched turns (each a watched slot's 70 ms); while the other chip has an APRS priority slot among its slots, whichever slot it is on, the path takes WATCH-17.2's and WATCH-17.3's turns instead, so that slot is never deaf for the scan's 1 s (decision 450). A watched slot's own scan takes its turns as before.
> - **SCAN-22** Scan inputs (0 1 6 3, off by default): channel scans also stop on each channel's transmit frequency when it has a shift or split, right after its receive one, to catch users talking direct on a repeater's input. Simplex channels add nothing. As nicFW's scan of the TX frequency.
> - **SCAN-23** A frequency scan keeps its last 16 hits with how often each stopped it (newest first; a hit seen again moves up and counts). OK on the scan screen opens the list; OK there stops the scan and puts the slot's VFO on the hit, hold 9 opens the save form on it (KEY-23; hold V/M does nothing there). It replaces the smart scan setting (0 1 6 3 and the zones' flag). 16 × 12 bytes in the App, shared with the counter's and tone search's last hits.
>     - **SCAN-23.1** Each hit also keeps how long its last stop lasted (from the stop to the carrier's last moment): the scan screen's last hits show when, what, how long and how strong ("2 min · Club rptr · 14 s · S9"), the list "3x  14 s  2 min". 12 bytes a hit.
>     - **SCAN-23.2** A channel scan keeps the list too: OK on its scan screen opens it (▲▼ still set the direction, unlabelled), the rows are the channels' names, and OK there stops the scan and puts the slot on that channel (no save: it is one already).
> - **SCAN-25** A channel scan runs in the Radio task without a copy of the channels and without a bit per channel (decision 333): its list is the UI's (SCAN-3: the slot's zone from its member list, CHAN-36, Local's nearest first, CHAN-34.2, then the added zones paged through flash), and the Radio task holds only the list's length and its priority positions (the zone's priority 1 and 2 at their place in the list, or just after it when outside it; then flagged channels), sent with the resume rule and the start at the slot's place in its zone. It asks what is at a position a few stops ahead (`LiveAll::want`: the slot and the position); the UI answers with the receive frequency, or 0 for a position that is no stop (a Skip-flagged or HF channel, SAFE-20, or none there now), which the scan passes at once; it keeps 16 answers for all slots and holds a step until its frequency has come, so every stop gets its full listen. When the channels change under a running scan, its list goes again (length and priorities; the scan goes on where it is, its frequencies asked again). RAM: about 300 bytes in the Radio task.
> - **SCAN-26** Direction (0 1 6 2) is the way a scan starts, up (the default) or down; ▲ and ▼ on the scan screen still change it while it runs (SCAN-16).
> - **SCAN-24** A range preset's resume is Global (the default: it follows the radio's rule, 0 1 2) or its own: 1–10 s after the carrier drops, carrier drop, or stop on hit, as a zone's (SCAN-5). Airband wants carrier drop, a busy band a time. As nicFW, whose resume is global, plus a per-range override.
> - **SCAN-27** SIDE2 on a range preset in MENU 0 1 4 scans it on the active slot (decision 428, ferrite#83): the slot's VFO goes to the preset's start (or stays where it is, if that's inside the range), at the preset's mode and step, and the scan walks only the preset's range at its step, its skipped frequencies left out (SCAN-10), with its resume rule (SCAN-24) and 0 1 6 2's direction. A scan running there stops first; Low Power Mode and an off slot refuse it as SIDE2 on home does. The list's hint bar shows SIDE2 Scan (\* still deletes). The Scan menu's Range presets row says how many there are (None, 1 preset, N presets). The skips reach the radio a few at a time before the scan starts, so all 48 are left out from the first step.
> - **SCAN-28** A channel scan listens on each stop as its channel is set up: its mode (FM, NFM, AM, NAM), bandwidth and receive tone, not the ones of the channel the scan started on (decision 484). When the scan ends, the slot has its own again, or the channel it stays on (SCAN-6, SCAN-19). A stop whose channel's settings haven't come yet listens with the slot's own, and a mode, bandwidth or tone change made during the scan is the slot's own at its end. A scan that ends itself on a hit (resume "Stop", SCAN-5) stays there as that channel is set up, and the slot moves onto the hit, its channel or its VFO, as SIDE2 on a hit does (SCAN-6): the receiver, the slot and its card agree (a review of Nov 29, 2026: the start channel's tone and mode came back while the receiver stayed on the hit).

### Under the hood


### Status

No mock-up (scan screen not drawn). The screen and its keys (SCAN-16 – SCAN-19) are built in the simulators (Oct 6, 2026); the app's scans are zone and band scans so far, so SCAN-17's range-preset list waits for range scans. Built on the radio in 2d. Done when zone, zone-set and range scans with nuisance skip, priority, the fast pass, scan inputs and the hit list pass on the radio. The engine's fast pass and `WithTx` list are host-tested (Oct 7, 2026).


### Settled details

- Rule history and comparisons with stock and nicFW (kept here so the rules state behaviour only):
  - SCAN-2: the Scan target row (0 1 3) left the menu Oct 22, 2026 (user, decision 256, MENU-33); SIDE2 scans the zone or the band. Resume, priority check, range presets, skip list and Advanced moved up two (0 1 2 – 0 1 6).
  - SCAN-14: changed Oct 3, 2026; decided Oct 7, 2026.
  - SCAN-20.1: changed Oct 15, 2026 (user, decision 166): 50 ms steps, a hit from 25 ms, never stopped on a carrier on the radio (with the chip's open delay at stock's 7; at 0 it stopped on 2 m but not on a 70 cm channel after a 2 m one, which also lost 10 ms of its step to the tick order). Now 70 ms, stock's watch dwell (`analysis/watch.md` §2: stock settles 10–20 ms after a retune and polls for 70 ms, wanting three open polls), with the open delay at 0 (SQL-17).
  - SCAN-21: decided Oct 7, 2026; nicFW's Ultra Scan is its fast VFO scan. Oct 15, 2026 (decision 164): measured 27.2 steps a second on the radio; the Radio task now ticks at each fast step's end instead of waiting for its next 10 ms tick (a step took the second tick past its 15 ms plus the ticks' own time); about 17 ms a step expected. Oct 15, 2026 (decision 165): that change hung the radio in a range scan (keys and the link dead until a power cycle); the Radio task now wakes on a step's end only while it is still ahead of the last tick's start, and never within 2 ms of a tick's end, so a due time a tick didn't move can't run it every 1 ms (host-modelled at the same 58 steps a second). Oct 15, 2026, re-measured in the host model with that wake switched off (`SCAN_WAKE_OFF`: the radio still hung with it) and the 70 ms stop (decision 166): on the 10 ms tick alone 35–45 steps a second (a tick costing 1–4 ms), 30 or more with a false alarm in 20 steps (`scan.rs` `fast_pass_on_the_ten_ms_tick`), watch off; with a watched slot on the other band the hop takes the scan's chip for its turns and the rate falls to 24–30, as the radio's 27.2 and 27.5. The UI test now measures with watch off. Changed Oct 15, 2026 (user, decision 189): with watch on, the active slot's range scan keeps its chip, and the path but for the other chip's turn once a second (host model: 39 steps a second with B watched on the other band, against 30 with the plain hop; 33 with an APRS-priority C on the scan's chip, which keeps its turns). Nov 24, 2026 (decision 450): the 1 s turn was skipped only while the other chip was on its priority slot C itself; with C sharing that chip with a watched slot and the chip on that slot, C went deaf about 1.1 s at a time (found by the property tests). Now skipped while the other chip has a priority slot at all.
  - SCAN-22: decided Oct 7, 2026.
  - SCAN-19.1: Oct 19, 2026 (decision 192): the scan screen's hint bar flickered on a channel scan, flipping to the stopped hints each time the scan passed its last hit's channel or a busy step.
  - SCAN-23: decided Oct 7, 2026; nicFW's smart scan keeps 50 hits with a heat count. Changed Oct 14, 2026 (user, decision 159): hold 9 saves, not hold V/M (KEY-23).
  - SCAN-23.1, SCAN-23.2: decided Oct 19, 2026 (Alex, daily use; decision 192). The hit list was frequency scans' only; OK did nothing on a channel scan.
  - SCAN-25: decision 86. Changed Nov 1, 2026 (decision 333): positions in the UI's list instead of a bitmap of channel numbers, which at 4,000 channels would have taken 1.5 KB for the three slots.
  - SCAN-3: changed Nov 1, 2026 (decision 333): written as built (the digits' zones 0–9; "scan all" never joined the set).
  - SCAN-24: decided Oct 7, 2026, decision 75.
  - SCAN-5.1, SCAN-20.2: Dec 9, 2026 (Alex, decision 562, ferrite#493): a timed resume also went on 2 s after the carrier dropped, whichever came first, so 5 s and 10 s acted like 2 s on short transmissions. The time now counts from the drop alone.
  - SCAN-20.4: Dec 15, 2026 (decision 585, ferrite#585): a channel scan stopped on any carrier, even where the channel's receive tone wasn't on it, so another group on a shared frequency (PMR446, a multi-tone repeater) held the scan on a silent channel. Stock passes a carrier with the wrong tone in its scan (`analysis/watch.md` §2: the CTCSS/DCS check follows the three open polls). The tone waits are twice the chip's datasheet response times, to confirm on the bench.
  - SCAN-14.1: Dec 1, 2026 (Alex, on ferrite#372; decision 513): a mixed zone's scan passed one side without a word.
  - SCAN-7.1: decision 513, Dec 1, 2026 (ferrite#308, found by a fork's crash sweep): each added zone took " +N", so four or more cut the row.

### Open points

None.

---

