## 35. Calibration and trims

### What it's for

Ferrite reads each radio's factory calibration for power, squelch and frequency, checks it before trusting it, and never writes it. Two user trims, for frequency and the battery reading, are specified but not built yet.

### Using it

- **View:** MENU 0 9 9 2 shows calibration status, read only.
- **Crystal trim and battery reading trim:** not built; their rows left the menu Oct 23, 2026 until they are (decision 276). CAL-13, CAL-17, CAL-18 and PWR-14 stay as the spec for then.
- **Backup:** the installer saves the calibration sector with the full SPI backup (chapter 2).

### Screens

No mock-up yet.

### Settings

| Menu | Setting | Values | Default |
| --- | --- | --- | --- |
| 0 9 9 2 | Calibration | View only | — |

> **Spec: read-only**
>
> - **CAL-1** As SAFE-1: never erase or write 0x00F000–0x00FFFF.
> - **CAL-2** Erase only in 4 KB sectors, never block or chip erase.
> - **CAL-3** `CAL_READ` gives a read-only copy for backup.
> - **CAL-4** Never compile in or use stock's defaults (flat 200/150/100 PA; 136–174, 400–520, 220–260 MHz windows) or stock's power-on modes (super mode, all band test, the +0x49/+0x4A bytes).

> **Spec: validation**
>
> - **CAL-5** Check at every boot. Blank (0xF0E0 = 0xFF) or invalid: transmit locked on every band, receive still works, About says why.
> - **CAL-6** Valid means: programmed flag set; a factory crystal trim, when marked, within ±20 ppm (|k| ≤ 871; a bigger one also leaves receive untrimmed); tone gains fit their 7-bit fields; TX windows parse (CAL-11). A sector that fails one of these locks transmit on every band.
>     - **CAL-6.1** The power curves are checked per band (UHF, VHF, 200 MHz, HF, the entries the bands reach): every byte plausible (not 0x00 or 0xFF) and Low below High at every entry; Mid isn't checked against either (a Mid above High only gives that level more drive). A band that fails locks transmit on that band only: the rest of the radio transmits, About reads "HF TX locked" (or the band), the Calibration page names the check and the entry, and the refusal says "locked on this band" (decision 412, issue #40).
>     - **CAL-6.2** On the RM-08 an 0xFF in the High row is the factory's full drive, not an erased entry, when the row has a real value too: High keys there with the table's value, as stock does. A High row of nothing but 0xFF, an 0xFF in Mid or Low, and a 0x00 at any of the row's points (UHF 400–489 MHz) lock the band as CAL-6.1. On the RT-950 Pro an 0xFF stays a fault (decision 623).
>     - **CAL-6.3** The HF rows are read in stock V0.30's order, the RM-08's stock's too: 18–23 MHz entry 0, 24–31 MHz one entry a MHz (1–8), 32–39 MHz entry 9, and from 40 MHz one each 10 MHz from entry 10. Some RT-950 Pros have a High row tuned at the factory, where the order decides the power; on a flat row it makes no difference (decision 644). The RM-08's PA gain steps take the same entry, and its High's 0xFF is full drive on entries 0–11 (CAL-6.2) (decision 628).
> - **CAL-7** The sector's CRC-32 is recorded in the layout header (bytes 6–9, outside the header's own CRC) on the first boot that checks it, which is the first boot after install (and with the backup); at every boot a mismatch, or no store to check against, locks transmit and the cable log says why; About's Calibration row and the refusal name the check that failed (CAL-20). A format of the store records it again (decision 129), and so does the owner's acceptance (CAL-20).
> - **CAL-8** The level-to-row mapping is a type with a unit test: "low" reads the row whose default is 100.

> **Spec: use**
>
> - **CAL-9** PA drive comes only from the band's curve at the chosen level, clamped to the highest calibrated value.
> - **CAL-10** The PA lookup refuses any frequency outside its row's span, and any entry the factory left unprogrammed (0x00 or 0xFF), which stock would send to the DAC as it is (decision 222: both radios' 200–300 MHz rows end at 260 MHz, their UHF rows at 520 MHz). The RM-08's High 0xFF is the exception (CAL-6.2).
> - **CAL-11** The TX windows (0xF230, 0xF240) are equipment limits, intersected with the region plan and hardware range (chapter 15). Four windows of five bytes (0xF230 + 0, 5, 10; 0xF240 + 0): an enable byte, then the low and high edges, each two BCD bytes of whole MHz (01 36 = 136 MHz); a frequency is inside when low ≤ f < high, as stock checks it. Enable 0x01 is on, 0x00 or 0xFF off (an erased 0xF240); 0xF230 byte 0 = 0xFF (blank), any other enable byte, or an enabled window that isn't BCD with low < high locks transmit. 18–64 MHz counts as a window on any valid sector, as stock's loader replaces the windows with 18–64 MHz in its HF work mode (TX-41, decision 224).
> - **CAL-12** Factory crystal trim applies only when 0xF210 byte 11 = 0xA0 on a programmed sector, to both chips, receive (every receive set-up and the scope's points) and transmit, as stock: the chip is tuned to f + (f / 100) × k / 435500 (f in 10 Hz, rounded toward zero; k = bytes 12–13, signed; one unit about 0.023 ppm). The user crystal trim (not built yet, no menu number; CAL-17) adds to k. Everything else (squelch tables, PA row, TX windows, region plan, the display) uses the frequency itself, since the trim only corrects the crystal (decision 222).
> - **CAL-13** The TX-7 read-back expects the frequency word after trims (the one written to REG_38/39); the band checks use the frequency itself (CAL-12).
> - **CAL-19** Retired (decision 222): a sector with the trim marker and k ≠ 0 locked transmit until CAL-12 was built; the trim is now applied (CAL-12), and only one over ±20 ppm locks (CAL-6).

> **Spec: power on every band**
>
> - **CAL-14** No per-band cap in code: every band's PA drive is the calibration curve at the chosen level, as stock's lookup (decision 224). 1.25 m and 243.0 MHz read the 200–300 MHz row, entry (MHz − 200)/5; HF the HF rows, by CAL-6.3's entries. Their entries the allowed ranges reach (200–260 MHz, 18–64 MHz) are checked as the other bands' (CAL-6).
> - **CAL-15** Retired (decision 224): no transmit on the 200–300 MHz path until a 0.25 W ceiling was measured.
> - **CAL-16** Retired (decision 224): the power setting showed "0.25 W", greyed, on 1.25 m.

> **Spec: user trims**
>
> - **CAL-17** Trims live at 0x003000 (layout 3, decision 333; two alternating copies), apart from calibration; "reset trims" clears only them.
> - **CAL-18** Limits: crystal trim within ±20 ppm; battery reading trim within ±0.30 V.
> - **CAL-20** What locked transmit is shown, and a changed sector can be used as it is (decision 410, issue #40).
>     - **CAL-20.1** About's Calibration row shows the transmit check's verdict, not only that the sector isn't blank: Valid, "Blank: TX locked", "Invalid: TX locked" (a CAL-6 check failed) or "Changed: TX locked" (CAL-7), and its Transmit row "Locked: calibration" with it. The "Can't transmit" refusal names the same check (the MCU, blank, invalid, changed).
>     - **CAL-20.2** While it reads "Changed", OK on About asks "Use the calibration as it is?". OK there checks the sector against every CAL-6 check and, only if all pass, records its CRC as the accepted one; transmit unlocks without a restart and About reads Valid. A sector that fails a check stays locked and About reads "Invalid: TX locked". The calibration itself is never written (CAL-1).
>     - **CAL-20.3** The accepted CRCs are appended after the layout header in its sector (from byte 0x100, 4 bytes each, the last counts), never erased: a power cut can't lose the header, and one cut short reads as another change (accept again). A format clears them with the header.
>     - **CAL-20.4** The Calibration page (MENU 0 9 8, ◀▶ to it) names the check that failed: "Power byte" (a 0x00 or 0xFF the bands reach) or "Power order" (Low not below Mid, or Mid not below High), each with the band row, entry and level ("Power order: VHF 5, Mid"); "TX windows", "Crystal trim", "Sub-tone gain"; "Store not ready" when the CRC couldn't be checked (the store not mounted), which About shows as "Not checked: locked", not "Changed", and offers no OK for. The sector's own checks come before the CRC: a sector failing one that changed too reads Invalid with its check. The refusal names it too.
> - **CAL-21** The RM-08's calibration is at 0x00F000–0x00FFFF as on the RT-950 Pro (stock RM-08 reads its battery gauge's thresholds from 0xF200 and its chip gain rows from 0xF300), read only and never written (CAL-1).
>     - **CAL-21.1** The receive side is read as on the RT-950 Pro, by the same code: the RSSI offsets, the squelch thresholds and the tuning word, from the same places.
>     - **CAL-21.2** The layout is the RT-950 Pro's too (the PA curves from 0xF000, the TX windows at 0xF230 and 0xF240), but the UHF power row holds 9 points, 400 to 489 MHz, not 13 up to 520: a frequency past its last point has no power value and is refused. The gauge's thresholds at 0xF200 aren't used for the supply: its levels are fixed (SBAR-9.4).
>     - **CAL-21.3** The transmitter chip's PA gain (BK4829 REG_36) comes from the RM-08's own gain rows at 0xF300–0xF3BF, as stock RM-08 reads them: High, Mid and Low, each four rows matching the PA drive curves' rows and entries (the UHF and VHF rows used: the RM-08's bands), a step per entry into stock's table {0x3F, 0x36, 0x2D, 0x24, 0x1B, 0x12, 0x09, 0x00, 0x02, 0x03, 0x04, 0x08} (steps over 11 take the last), with bit 6 set; a step of 0 is 0x7F, full gain. The RT-950 Pro keeps its stock's fixed 0x7F on High and 0x57 on Mid and Low.

### Under the hood


### Status

No mock-up. Calibration backed up and its CRC recorded in 1b; validation and the transmit lock in 4a; power on 1.25 m and HF compared with stock in 4e. Done when every CAL rule passes in host tests against good, blank and corrupted dumps, and on the radio.


### Settled details

- CAL-21.3: Dec 16, 2026 (Alex, the RM-08's bench: stock gave 7, 15 and 20 W on VHF, Ferrite on the RT-950 Pro's fixed 0x7F / 0x57 gave Mid and Low too little). Read from stock RM-08's code (its "rowB", 0x0801F640 – 0x0801FD3C); with the rows Ferrite matched stock on VHF (Dec 17, 2026). CAL-21.1 and CAL-21.2 (the RM-08's receive side and its layout) written from the code, Dec 30, 2026.
- the programmed test is stock's: 0xF0E0 byte 0 = 0xFF means blank (0x08011DC8); 0xF200 has its own test (byte 0 = 0x00 or 0xFF). CAL-7's CRC covers the rest.
- The TX windows and the trim lock are built (`txcal::TxCal::read`, decisions 120, 122): a fault names itself in the boot report's cable log ("tx calibration: locked, ..."). The black radio's windows are 136–174, 400–520, 200–260 and 330–400 MHz, all enabled; Ferrite never allows 330–400, although the sector has a PA row for 350–400 (0xF030/70/B0) and stock transmits there: no region band is there, and `txplan::check` and `TxCal::row_of` leave it out, and has no trim marker (0xFF).
- REG_48 = 0xB00F | (0x2B << 4), as stock forces it; the stored bytes are ignored, as stock ignores them.
- What each value does in stock and in Ferrite, with the two radios' values: research/calibration-vs-stock.md (Oct 20, 2026).
- Not used, as stock doesn't use them at its defaults: 0xF210 byte 0 (stock's Mic Gain setting 2 only; VOX-15, decision 126: Mic gain 9 is about it, decision 415), bytes 3–4 (REG_48, see above), byte 10 (stock reads it nowhere); the RSSI offsets for the S-meter (stock's S-meter reads raw REG_67).
- `calibration.md` (corrected) is right: below 18 MHz and at 64–130 MHz stock uses entry 0 of the High row; 180–200 MHz clamps to entry 15 of the chosen level. Ferrite doesn't copy either (CAL-10 refuses outside a row's span).
- No band is capped in code (decision 224): stock caps nothing beyond its TX windows, and the region plan and CAL-11 cover the rest. Both radios' sectors are the same factory template, byte for byte: the 200–300 MHz rows about flat (High 225, Mid 147–155, Low 125, to 260 MHz) and the HF rows flat (250, 150, 100), so power on 1.25 m and HF is whatever that generic drive gives, unmeasured.
- Power stays on stock's factory calibration curves (measured per radio), three levels (Low, Mid, High); nicFW's own table (five levels per 5 MHz from generic defaults) was considered and not taken (decided Oct 7, 2026).

### Open points

- PA-byte plausibility: `tx-gotchas.md` adds a per-band ceiling from the bench.

---

