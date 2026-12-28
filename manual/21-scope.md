## 21. Band scope

### What it's for

Shows signal strength across a range of frequencies so you can find activity and tune to it.

### Using it

1. Hold **1** on home, or MENU 0 3 1 6. The screen name is **Scope**. It sweeps around the active slot's frequency; nothing is heard while it sweeps.
2. **◀▶** move the marker, the **knob** moves the centre, and **OK** (Go) tunes the active slot to the marker. To type a new centre, press **0**, **4**, **6**, **7** or **8**: the entry opens empty (the key isn't typed), so a 2 m centre starts with any of those keys, then 1 4 6.
3. **#** centres on the strongest signal. **SIDE1** listens to the marker, **SIDE2** to the strongest; press it again or BACK to go back to sweeping. **\*** changes the mode (FM, NFM, AM).
4. **1** steps through the Bars values and **3** through the Step values, the same lists as the scope's settings (and saved the same way). Each press shows the new value, stops listening, puts the marker back in the centre and sweeps again around the same centre.
5. **The scale** shows top left as min/max in dBm, such as `-120/-64 dBm`. Grey means autogain: the bottom is the weakest bar of each sweep and the top 56 dB above it (`auto` until the first sweep). **▲▼** slide the scale 5 dB (▲ makes the signals rise; hold to repeat), **2** zooms in and **5** zooms out, 5 dB at each end. The first of those presses sets the scale by hand, starting from what autogain showed, and the readout turns amber. **9** goes back to autogain. The scale set by hand isn't saved: the scope always opens in autogain. The waterfall uses the same scale as the bars.
6. **Hold a digit** sets the trigger line (1 low to 9 high, hold 0 clears it). What the trigger does is the Trigger setting: listen to the strongest, or just mark and log.
7. The marker box shows the marker's frequency and its level in dBm (while listening, the level of what you hear; `- dBm` with no reading).
8. While you're listening to a signal, **PTT** transmits on it from the active slot.
9. **Hold MENU** opens the scope options (MENU-25; a short press is OK, which tunes to the marker).
10. A remote head can open the scope too (LINK-84). The radio says so as it opens. BACK leaves it as usual, and PTT goes home and transmits.

The home layout *single + scope* shows a small scope strip under the active slot. It pauses while you tune, so you hear the frequencies you pass, and comes back half a second after the last step (MODE-4). It keeps an ear on your own frequency: a call there holds it so you hear it, and it sweeps on once the call ends. With broadcast FM playing on another slot it sweeps beside it, and a call mutes the broadcast as usual (MODE-5).

### Screens

| | | |
| --- | --- | --- |
| ![Band scope](img/screens/Scope.png) | ![Band scope, listening](img/screens/ScopeListen.png) | ![Band scope, daylight](img/screens/ScopeDay.png) |
| Scope: trigger line at 3, waterfall on | Listening to the marker (SIDE1) | Daylight, defaults |

### Settings

| Menu | Setting | Values | Default |
| --- | --- | --- | --- |
| 0 3 1 1 | Bars | 30, 60, 120, 240 (span = bars × step) | 60 |
| 0 3 1 2 | Step | The tuning step list (MENU 6) from 5 kHz | 25 kHz |
| 0 3 1 3 | Sweep speed | 0.1–1 ms in 0.1 ms steps, then 2–10 ms | 10 ms (stock's) |
| 0 3 1 4 | Trigger | Off, monitor, log | Off |
| 0 3 1 5 | Waterfall row | Off, on | On |
| 0 3 1 6 | Open band scope | Opens the scope (home: hold 1) | — |

> **Spec: scope**
>
> - **SCOPE-1** Hold 1 opens the scope from home; MENU 0 3 1 6 from the menu. BACK leaves it. Its centre starts on the active slot's frequency.
> - **SCOPE-2** The scope shows bars across the span, MHz labels under the graph, a centre marker, the marker readout (frequency, and the level in dBm: "-90 dBm", "- dBm" with no reading; while listening, the level of the bar listened to), the trigger line, the scale (SCOPE-15), and an info line: bars, step, the time per sweep, and the trigger's action when one is set ("60 bars · 25k · 10.0 ms · Mon", Mon short for Monitor).
> - **SCOPE-3** Keys: ◀▶ marker; knob centre by one step; 0, 4, 6, 7 and 8 open the centre's entry empty (18 MHz and up; the key isn't typed); 1 steps Bars and 3 steps Step through their settings' lists, wrapping (saved as the settings are; each stops listening, puts the marker in the centre, sweeps again around the same centre and shows the new value in a popup); ▲▼ move the scale 5 dB (▲ lowers both ends, so the signals rise; repeating while held), 2 zooms in, 5 zooms out, 9 is autogain again (SCOPE-8); OK tunes the active slot to the marker and goes home; # centres on the strongest; SIDE1 monitors the marker, SIDE2 the strongest (again or BACK: sweep again); \* the listening mode (SCOPE-3.1); hold 1–9 sets the trigger line, hold 0 clears it; hold MENU the scope options (MENU-25: OK is the same key, and tunes); hold \* does nothing here.
>     - **SCOPE-3.1** Listening starts in the active slot's mode when the scope opens: FM, NFM, AM or NAM (WFM and HF mode's modes: FM). \* steps FM, NFM, AM, NAM, shows the new mode in a popup and, while listening, listens again in it. The mode lasts while the scope is open; it isn't saved.
> - **SCOPE-4** One BK4829 sweeps, the active slot's, with its audio off; the other chip and the active slot's audio are not used while sweeping. Per point, as stock (V0.27 0x08023808 / 0x080235E8): frequency set (REG_38/39), REG_30 0x0200 then 0xBFF1 (the VCO recalibration), the dwell (0 3 1 3; stock's is about 10 ms, its tick), then RSSI read (REG_67); each bar is the average of this sweep and the last. The chip gets its full receive setup once on the centre, muted; the other chip sleeps. They share nothing with the decoder waterfalls.
> - **SCOPE-5** A sweep never switches the band relay or the chip: points that need the other chip (across 64 or 300 MHz) or the other relay state are left blank (SAFE-20).
> - **SCOPE-6** Waterfall row (0 3 1 5, on by default): each sweep adds one 240-pixel row under the graph. The history stays in panel memory, never in MCU RAM. Its colours follow the bars' scale (SCOPE-8) as it is when the sweep comes in: dark blue at min and under (and blank points), through teal and green, to amber at max and over.
>     - **SCOPE-6.1** With the waterfall on, the graph is drawn 72 px high (its base at y 122, the MHz labels under it) and the waterfall has 26 rows of 3 px (y 144–222), down to just above the marker box; off, the graph is full height (112 px) and nothing is under the labels. Bar and trigger-line heights are counted on the full graph and only drawn scaled, so the trigger (SCOPE-10) fires at the same level either way. Turning it on or off redraws the area between the header and the marker box once.
>     - **SCOPE-6.2** The newest row is painted in place and the band wraps; the row after it is drawn dark, marking where the next one goes. Through the ST7789 hardware scroll the rows would move instead (DISP-5's target); not built yet.
> - **SCOPE-7** Only changed bars are redrawn.
> - **SCOPE-8** Bars are drawn on a scale, min to max: min is no bar (a non-blank bar at or under it keeps a 1 px stub), max the full graph, in proportion between; blank points stay as SCOPE-5 has them. Autogain (the default): min is the lowest bar of the last sweep and max 56 dB over it (2 px a dB), so weak signals stand out. Manual gain starts at the first ▲, ▼, 2 or 5 press, from the scale autogain showed (from −120 dBm before a sweep): 5 dB a press, within −150 to +40 dBm, max at least 10 dB over min (a zoom in past that does nothing), a move at a limit stops there with the span kept. Manual gain isn't saved: the scope opens in autogain, and the scale is kept through the centre's entry. The trigger line stays a fraction of the graph judged on the scale showing; bars over it are drawn red. No peak hold.
> - **SCOPE-9** Bars 30, 60, 120 or 240 (8, 4, 2 or 1 px each); span = bars × step, step from the tuning step list from 5 kHz up (finer steps aren't offered; a saved step under 5 kHz is 5 kHz on the scope).
> - **SCOPE-10** Trigger (0 3 1 4): Monitor listens to the strongest bar once it has been over the line for 3 sweeps in a row (skipping scan-ignored frequencies), until its squelch closes, then sweeps again; Log marks it and writes it to the event log, at most once a minute per frequency, without stopping.
> - **SCOPE-11** Monitoring sets the chip's receive path, filter and mode for the marker's frequency before it opens audio. Opening or using the scope never clears the scan ignore list.
> - **SCOPE-12** PTT on the band scope (like HF-23, an exception to KEY-7).
>     - **SCOPE-12.1** PTT works only while monitoring: the active slot goes to VFO on the monitored frequency (as OK does) and transmits there, with every chapter 15 check; it doesn't go home first.
>     - **SCOPE-12.2** While sweeping, PTT is ignored with a toast "Listen first: SIDE1 at the marker". On a scope a remote head opened, PTT leaves it and transmits as from home instead (LINK-84.4).
> - **SCOPE-13** While the scope is open, watch, scan, background jobs and Battery Save pause, and automatic transmissions (beacons, KISS, digipeating) wait (TX-51); leaving resumes them.
> - **SCOPE-14** Input first: a key or knob step on the scope, or on home while its strip sweeps, stops the bars' redraw in progress (the rest is drawn on the next pass) and holds the sweep for 200 ms after the last step, its pass starting again from the first point. The input is handled and drawn first; the bars catch up after.
> - **SCOPE-15** The scale readout, top left of the header: "min/max dBm" (such as "-120/-64 dBm"), grey in autogain and amber in manual gain; "auto" in autogain before the first sweep. The band name sits right of it, before the centre frequency. A gain change redraws the bars and the readout (SCOPE-7, SCOPE-14 still hold).

### Under the hood


### Status

Screen built to SCOPE-1 – SCOPE-13 in the simulator (Oct 6, 2026); the mock-ups are its renders. The Radio task's sweep (SCOPE-4, SCOPE-5, SCOPE-11) built Oct 12, 2026 after it did nothing on the black radio; the bring-up log prints each sweep's time to tune the dwell down from stock's 10 ms on the bench. Not built yet: SCOPE-6.2's waterfall through the ST7789's hardware scroll; today each row is painted in place and the band wraps (DISP-5 is the target). Bars and Step on 1 and 3, manual gain, the scale readout (SCOPE-15) and dBm in the marker box in 0.9.16 (ferrite#654, from a Discord user's write-up; not yet tried on a radio). The taller waterfall, on by default (SCOPE-6.1), from galenoferreira's proposal (#292, decision 533), tried on a radio by them; in 0.9.11. The radio's sweep is milestone 2e. The milestone 0 gate needs an approved scope mock-up.


### Settled details

- Rule history and comparisons with stock and nicFW (kept here so the rules state behaviour only):
  - SCOPE-3: decided Oct 6, 2026, after nicFW.
  - SCOPE-5: Stock measures them on the wrong path.
  - SCOPE-3, SCOPE-8, SCOPE-9, SCOPE-15: Bars and Step on 1 and 3, manual gain, the scale readout and dBm in the marker box from a Discord user's write-up (ferrite#654, decision 590, 0.9.16); the keys as proposed (Alex). The dBm level replaces the S-unit there, as the user asked.
  - SCOPE-3.1: added Dec 18, 2026 (ferrite#680, from the Discord): the scope listened in its own saved mode, so airband in NAM played as FM, and its list had no NAM.
  - SCOPE-14: added Oct 13, 2026 (UI backlog 7): on the radio, keys and the knob lagged behind the scope's redraw and the sweep, which runs above the UI.

### Open points

- The BK4829's real settle time per point: the default 1 ms dwell is a guess to confirm on the bench (nicFW allows 0.1 ms; stock uses about 20 ms).

---

