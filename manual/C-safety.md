## Appendix C. Safety rules that apply everywhere

This appendix is the one home of the safety rules. A rule elsewhere that says the same thing keeps its ID, so tests and the test plan still find it, and reads "As SAFE-n" with a one-line summary: GOAL-8, INST-4, INST-6, BACKUP-6, BACKUP-10, BOOT-1, BOOT-2, BOOT-3, KEY-8, TX-16, TX-19, TX-42, PIN-8, HF-21, UPD-6, UPD-7, CAL-1, LINK-3, LINK-4 and DEC-1.

> **Spec: protecting the radio**
>
> - **SAFE-1** Calibration (0x00F000–0x00FFFF) is read-only: the SPI driver refuses any erase or write whose erase unit overlaps it, and offers only 4 KB sector erase and page program.
>     - **SAFE-1.1** The SPI flash runs as stock runs it: 15 MHz (or the fastest divider under it at another core speed), SPI mode 3 (stock's SPI2 CTRL1 0x34F; Ferrite used mode 0 until Nov 19, 2026), the plain read (0x03), page program (0x02) and 4 KB erase (0x20).
>     - **SAFE-1.2** At least 1 µs after every chip-select edge, as stock waits around each flash command, so the chip always sees its select high between commands (tSHSL, 50-100 ns by maker) and never misses a write enable.
>     - **SAFE-1.3** A read during a program or erase suspends it (0x75, resumed with 0x7A) only on a Winbond or Zbit chip (JEDEC maker 0xEF or 0x5E; decision 429). Winbond keeps one suspend flag, status 2's bit 7; Zbit two, SUS1 (bit 7) for an erase and SUS2 (bit 2) for a program (ZB25VQ32D 6.2.8), so its mask is 0x84. A resume always follows a suspend once sent, whatever the flags read, and the next suspend waits the maker's tRS after it: Winbond 20 µs, Zbit 200 µs (decision 433: a Zbit program suspended and never resumed failed every later write until a power cycle); on any other chip, and whenever a suspend doesn't take, the read waits for the program or erase to end (at most 2 s), as stock does. Stock never suspends.
>     - **SAFE-1.4** Every page programmed is read back and every sector erased is checked blank; a mismatch fails the write, whatever the chip's status said. (A user's radio, Nov 19, 2026: Console's writes were "applied" and never stayed; another maker's chip suspected.)
>     - **SAFE-1.5** At start-up, before the store is read, a program or erase still running from before a restart is waited for (busy-polled, at most 2 s), before the chip's ID is read (a busy chip ignores it): a restart (a fault, a hang, the updater) doesn't reset the chip, and a busy chip reads as garbage (ferrite#73). A suspend left by a restart is resumed (Winbond and Zbit only), in the firmware and the restorer (decision 433).
> - **SAFE-2** The bootloader update area (0x300000 up) is never written, with no exception, not even to clear a stale header: the storage driver refuses it; a 0xA55A header found there at boot is shown on About, and the installer refuses to install over one (INST-5).
> - **SAFE-3** The firmware never writes MCU flash, the bootloader or the option bytes (EOPB0 included); nor does the installer. The marker sector (0x080F0000) changes only through the stock bootloader: under a Ferrite image that reaches it, or on the way back to stock, which puts the recorded word back or leaves it erased (BACKUP-12, decision 338).
> - **SAFE-4** Install saves and verifies the full 4 MB first (through the hwtest reader); Ferrite then erases every sector except calibration (0x00F000–0x00FFFF) and the update area (0x300000 up) on its first boot, only after the verified backup exists, and records the calibration CRC; a CRC mismatch at boot locks transmit.
> - **SAFE-5** The link has no calibration write (only `CAL_READ`, a read-only copy for backup; no `CAL_WRITE`, ever): no message writes the calibration sector (0x00F000–0x00FFFF) or the update area (0x300000 up), and any request touching them is refused; it can't change TX limits; `STOCK_RESTORE` skips both areas.
> - **SAFE-6** Link writes come from the cable, or from Bluetooth past the radio's PIN while a PIN lock is on (LINK-7, LINK-30); every write is validated for its band. KISS transmit needs only KISS mode on (KISS-7).
> - **SAFE-7** Safe state first, before RAM init after reset, and on any panic or fault: PA5 low as a GPIO (PA drive 0), then RF paths clear, then the relay; audio amp off.
> - **SAFE-8** The independent watchdog is on; a hang ends in a reset into the safe state. It runs from the moment the tasks start, about 6.5 s (4.4 to 8.7 s, the watchdog's own clock varies), fed each time the main loop turns (at least every 10 ms); any reset stops it again, so the bootloader and the updater never meet it (decision 364).
>     - **SAFE-8.1** A fault (a crash: a bad instruction, a bad memory access, a panic) puts the radio in the safe state with the red LED, then restarts it, as a hang does. Three restarts without a minute of running between them stop the radio in the safe state with the red LED until it is turned off, so a fault at start can't loop for ever.
>     - **SAFE-8.2** The start after a fault or a hang says so: a toast ("Radio restarted", "after a fault" or "after a hang"), a cable log line with the fault's address, and the readback's `restart` line (Console). The address survives the restart but not a power cut (the battery out).
>     - **SAFE-8.3** The main stack's last 64 bytes, just above the statics, stay unused: when the main loop finds them used (the stack has run into the statics or nearly), it is a fault, recorded with the address 0x2 (`restart after=fault pc=0x2`), so a stack overflow restarts the radio and says so instead of running on with what it overwrote. Every image's build checks the interrupt tasks' share of the stack (`tools/stackcheck.py`): the DSP task's path on a block of audio at most 6 KB, and at most 8 KB while APRS's decoder is put in or taken out (ferrite#73, decision 496).
>     - **SAFE-8.4** A hang says where it was. As it runs, the radio keeps four bytes in RAM that a restart doesn't clear: the main-loop task running and its step (the UI task's pass by section: ports, link, aprs, store, gps, draw, lights, input, tick, sat; storage, link and GPS: work or wait), the interrupt task running (radio, dsp, input, or none), and the Radio task's step (cmd, tick, squelch, decoders, scan, watch, path, audio, apply, or a mode's own: hf, sat, acars, xb, tx, scope, counter, tsearch, sleep; wait when idle). After a hang the readback's `restart` line adds them, `restart after=hang in_a_row=1 at=ui.draw irq=radio radio=decoders`, and the cable log's restart line says the same. A task names itself only at those points, so the place is the last one marked, a lead rather than an address. Lost, like the rest, to a power cut (decision 547).
>     - **SAFE-8.5** A clock speed switch (PWR-26) can't hang the radio. Each wait in it has a bound: the timer tick it starts on (20 ms), and SYSCLK moving to the crystal and back to the PLL (milliseconds; the PLL lock already had one). If the tick never comes or SYSCLK never reaches the crystal, the switch is put back (SYSCLK on the PLL, the old speed and its timings kept) and no more switches are tried until the next start: the radio runs on at the speed it had, as with MCU clock Fixed, and the readback's `bar` line adds `clock_stuck=` and the step (`clock.tick`, `clock.crystal`). If SYSCLK never comes back to the locked PLL there is nothing to go back to: a fault (SAFE-8.1), not a hang. While a switch runs, the hang marks (SAFE-8.4) name its part (`at=ui.clock.tick`, `ui.clock.crystal`, `ui.clock.lock`, ...) and then the UI step again (decision 554).
> - **SAFE-9** No reset touches calibration, the update area or the SSB patch, and no stock power-on mode exists.
>     - **SAFE-9.1** The reset from 0 9 7 2 (BOOT-14) never touches calibration, the update area or the SSB patch.
>     - **SAFE-9.2** Nor does the reset reached by holding MENU at power-on.
>     - **SAFE-9.3** No other power-on combo exists: none of stock's power-on modes (super mode, all-band test, +0x49/+0x4A).

> **Spec: transmit**
>
> - **SAFE-10** One owner: only the Radio task keys the transmitter; everything else asks it (TX-17).
> - **SAFE-11** One path state machine owns the six path selects, the relay and PA7/PC5; break before make (TX-23 – TX-29). Only the active slot's band or HF mode's receiver decides the relay (SAFE-20 – SAFE-22); watching, scanning and sweeps never move it (WATCH-10, HF-3).
> - **SAFE-12** Where: the band plan holds everywhere; emergency frequencies need a second PTT (TX-1 – TX-12, XB-2, XB-3).
>     - **SAFE-12.1** The band plan holds in every mode: a key-up outside it is refused, whatever starts it.
>     - **SAFE-12.2** Retired (decision 224): the 1.25 m cap held in every mode the same way; there is no cap now (TX-9).
>     - **SAFE-12.3** It holds in crossband (XB-2, XB-3).
>     - **SAFE-12.4** With Extend TX on, transmit still stops at Extend TX's range (TX-2, TX-41): 18–64, 136–174, 200–260 and 400–520 MHz within the calibration; airband, 64–136 MHz, below 18 and above 520 MHz stay refused.
>     - **SAFE-12.5** Nothing is always blocked, but emergency frequencies need a second PTT.
> - **SAFE-13** Blank or invalid calibration, or the wrong MCU: transmit locked, receive works (TX-13 – TX-15).
> - **SAFE-14** Unintended transmit: a PTT held at power-on, VOX, KISS and remote PTT are all guarded.
>     - **SAFE-14.1** A PTT held at power-on is ignored until released: no transmission until every PTT input (PE3, PE2 and PE6) has read released at least once after boot.
>     - **SAFE-14.2** One held longer than 1 s from boot shows "PTT stuck" with its name ("PTT A", "PTT B", "side PTT" for the connector's PE6, joined with " + ") as a popup in the middle of the screen, over any other toast, from home's first draw, kept up while held and 2 s after it is let go (one let go before home first showed is named once for 2 s) (transmit builds).
>     - **SAFE-14.3** And a cable log line naming them ("ptt stuck: PTT A 1", then "ptt stuck: let go 0") (transmit builds).
>     - **SAFE-14.4** A PTT held at power-on is not a key at boot: it never opens the bring-up build's key test or skips the owner card (decision 149).
>     - **SAFE-14.5** VOX, KISS and digipeating are off by default.
>     - **SAFE-14.6** Remote PTT needs a 2 s keepalive (LINK-20).
> - **SAFE-15** Automatic transmissions need a callsign, are ≥ 30 s apart unless the user presses PTT (excepted, APRS-9: a message's first try, acks, digipeats, which keep their own 5 s gap, and KISS frames, KISS-2), have a capped length, and never go while the user transmits or the channel is busy.
> - **SAFE-16** Decoders have no path to the transmit command.
> - **SAFE-17** Every transmission is limited in time and duty; crossband is never on at power-up.
>     - **SAFE-17.1** Every transmission has a timeout (TX-30, XB-9).
>     - **SAFE-17.2** Every transmission has the duty limit (TX-31, XB-10).
>     - **SAFE-17.3** Crossband is never on at power-up (XB-1).
> - **SAFE-18** Battery cut-off refuses transmit, and power-off unkeys cleanly first (TX-32, TX-33).
> - **SAFE-19** Nothing keys the transmitter as an alarm or by remote command: no SOS remote alarm, no kill or stun.
> - **SAFE-20** The band relay (PC4, an Omron G6K) is a mechanical wear part, so only a deliberate user action moves it: tuning or switching the active slot, HF mode moving between its receivers (HF-11), or PTT on a slot that needs the other state (WATCH-12). Nothing automatic moves it: watch, scan (priority and smart checks included), background jobs, band scope and sweeps, tone search, the frequency counter, the crossband repeater, decoders, or link, KISS and terminal commands other than tuning the active slot. Anything that would need it is refused or cancelled, saying why (WATCH-11, SCAN-14, TX-37).
> - **SAFE-21** It never moves with RF present: not while keyed, in the unkey wait, or with any TX select on. Before it moves, the receiving chip is muted and its RX select cleared; after, the path state machine waits 10 ms (the G6K datasheet gives 3 ms operate and release) before selecting the new path and unmuting.
> - **SAFE-22** A guard in the path state machine: more than 10 relay switches in a minute is treated as a bug. The relay holds where it is and further switches that minute are refused except to the safe state; the radio says so on screen (SAFE-22.1). Nothing is logged (decision 519).
>     - **SAFE-22.1** *(decision 510, ferrite#94)* When the guard refuses a switch, the receiver stays on the path it had (HF mode can go silent), and the screen says so: the toast "Relay / wait a moment, then retune". Nothing switches again on its own: the user retunes once the minute has room.
> - **SAFE-23** This matches stock: it never moves the relay during transmit, and runs the SI4732 only with it released (`docs/hardware.md` §7.3).
> - **SAFE-24** A bench test (decision 114, TERM-29) or the frequency counter while it is open (TSRCH-10.3, decision 420) may hold both band receive selects on, VHF RX (PB0) and UHF RX (PE12), the one case of two receive selects at once: the receive path moving between VHF and UHF then switches no pin, and Battery Save's sleep leaves both on. Never the HF select and never with the relay energised: refused there, and HF mode and the safe state drop it. Every key-up clears both before any TX select (the crossband repeater's clears the transmitting chip's band select and keeps the receiving one, XB-6); the hold stays asked for and the unkey sets both again. RAM only, off at boot; the counter turns its hold off when it closes.

### Under the hood


### Settled details

- Rule history and comparisons with stock and nicFW (kept here so the rules state behaviour only):
  - SAFE-9: installing has already erased the rest of stock's data.
  - SAFE-20: decided Oct 6, 2026.
  - SAFE-24: decision 114, Oct 13, 2026. Stock never holds two receive selects on to listen, but its crossband repeater runs one band's receive select beside the other band's keyed PA through the same diplexer (`analysis/crossband_repeat.md` §5, noted Oct 24, 2026), a harsher case than two receive selects.

---

