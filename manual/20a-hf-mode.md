## 20a. HF mode

### What it's for

Everything below 64 MHz, on its own screen: long wave, medium wave and shortwave broadcast AM, USB, LSB and CW on the SI4732 (with the SSB patch), and everything from 18 MHz (17 m to 6 m, CB, the 13 m broadcast band) in FM and AM on BK4829 chip 1 through the band relay, with transmit where your region and Extend TX allow.

### Using it

1. **MENU 0 3 3** (Tools › HF mode). The radio sets the relay for the receiver in use (HF-11), loads the SSB patch into the SI4732 (a progress bar shows; it takes a while) and opens the HF screen.
2. Everything else pauses while you're here: watch, scan, APRS, decoders, background jobs and beacons. The crossband repeater can't run.
3. Tune:

| To | Press |
| --- | --- |
| Tune | Knob or ▲▼, by the step |
| Big step | SIDE2 + knob: 1 MHz |
| Change the step | ◀▶ (◀ bigger, ▶ smaller; the digit at the step is underlined) |
| Tune by holding | Hold SIDE1 up, hold SIDE2 down (repeats while held) |
| Change band | SIDE1 (the next, round the list) |
| Change mode | SIDE2: AM, USB, LSB, CW, FM (as the frequency allows) |
| Filter width | \* narrower, # wider |
| Type a frequency | Digits (\* = point) |
| Seek | Hold 3 up, hold 1 down |
| AGC | Hold 4 (the next) |
| Recent list | Hold 7 (the last 10 frequencies) |
| Save as a channel | Hold 9 |
| HF options | Hold MENU |
| Transmit (18–64 MHz, where allowed) | PTT |
| Leave | BACK (back where you opened it), hold BACK (home) |

Each band remembers its own VFO. V/M lists your HF memories, every saved channel below 64 MHz: OK tunes one, V/M or BACK goes back to tuning. # shows the last 10 frequencies you used. Without the SSB patch, USB, LSB and CW are hidden; AM and chip 1 still work. Early V01 boards can't hear medium or long wave: that's a hardware fault, and the firmware can't detect it.

### Screens

| | |
| --- | --- |
| ![HF mode, 40 m USB](img/screens/HfMode.png) | ![HF mode, 49 m AM](img/screens/HfAm.png) |
| 7.074 MHz USB on 40 m (amateur list) | 6.070 MHz AM on 49 m (broadcast list) |

### Settings

| Menu | Setting | Values | Default |
| --- | --- | --- | --- |
| 0 3 3 | HF mode | Opens HF mode | — |
| Hold MENU | Step | AM 1, 5, 9, 10 kHz; USB/LSB/CW 10, 100, 500 Hz, 1 kHz; chip 1 as the home steps | 9 kHz (10 kHz in the Americas); 100 Hz |
| Hold MENU | Bandwidth | SI4732 AM: 6, 4, 3, 2 kHz; chip 1 wide, narrow | 6 kHz |
| Hold MENU | AGC | Auto, Fixed 1 (the most gain) to Fixed 10 (the least) | Auto |
| Hold MENU | Recent list | View, clear | Empty |
| 0 9 6 | SSB patch | Installed or not; source | — |

> **Spec: entering and leaving**
>
> - **HF-1** HF mode opens only from MENU 0 3 3. No hold-digit shortcut, no side key, and tuning past the lowest home band never enters it.
> - **HF-2** It refuses to open, saying why, while a chip transmits (a voice key-up, a beacon, a frame or a picture) or the crossband repeater runs.
> - **HF-3** On entry: the relay is set for the receiver in use (HF-11) and the SI4732 powers up for the mode: AM without the patch, USB, LSB or CW with the patch streamed in behind a progress bar (HF-19). The same bar shows when the first USB, LSB or CW after AM loads it.
> - **HF-4** BACK leaves HF mode to the screen it was opened from (hold BACK: home): the SI4732 is muted and powered down, the relay follows the active slot again (WATCH-10), and everything paused resumes. A list, menu or editor opened from HF mode returns to it when idle.
> - **HF-5** The status bar shows the screen name `HF`; `TW`/`DW` and `SCN` are absent while in HF mode.

> **Spec: what pauses**
>
> - **HF-6** While in HF mode, everything else pauses: watch, scan, APRS receive and beacons, digipeating, decoders, background jobs and SAME weather alerts. The Status page lists them as "Paused: HF mode", and with SAME on the status bar shows the alerts-paused bell (SBAR-18).
>     - **HF-6.1** This holds whichever slot is active, slot C the APRS slot included: APRS's decoder stops (nothing heard in HF mode is APRS's: it was HF mode's audio), beacons, messages and digipeats wait (HF-7), and the Status page says "Paused: HF mode" (decision 566).
> - **HF-7** No automatic transmission runs in HF mode (TX-51): beacons and messages wait for the end of it, and a KISS frame is refused with the reason; remote `KEY` is refused with the reason.
> - **HF-8** Leaving resumes each paused feature as it was; nothing paused is changed or forgotten.

> **Spec: receivers and bands**
>
> - **HF-9** HF mode covers everything below 64 MHz: the SI4732 (LW, MW, SW broadcast AM; USB, LSB, CW with the patch) and BK4829 chip 1 through the relay (18–64 MHz: 17 m to 6 m and CB; FM and AM; a home slot there has NFM too, VFO-14).
> - **HF-10** The receiver follows from frequency and mode, as stock and nicFW do below 18 MHz: below 18 MHz the SI4732 (AM, and USB, LSB, CW with the patch); from 18 MHz chip 1 in FM and AM. Chip 1 has no SSB (its baseband route hears both sidebands), so from 18 MHz USB, LSB and CW stay on the SI4732 (HF-10.1). A mode a frequency doesn't offer becomes FM there, and AM below 18 MHz.
>     - **HF-10.1** *(experimental; decision 446)* USB, LSB and CW are offered up to 30 MHz on the SI4732 (17 m, 15 m, 12 m, 10 m), with the relay released for it (HF-11); from 30 MHz they aren't offered. The SI4732's documented range ends at 23 MHz (AN332's tune command; its brief says SW to 26.1 MHz) and the board's input past 18 MHz is untested, so results may vary: going into SSB past 18 MHz shows "Experimental" / "please report", and the step line names the receiver "SI4732 exp" there (the readback's `rx` "SI4732 EXP"). Receive only (HF-24). Reports of what works, band by band, are welcome on GitHub or Discord.
>     - **HF-10.2** A change of mode takes effect at once, on the same frequency too: on chip 1, AM and FM set the demodulator again.
>     - **HF-10.3** Chip 1's Narrow filter in FM is NFM (VFO-20): the receiver takes it, a transmission's deviation follows it, and hold 9 saves it as NFM. Going from the SI4732 to chip 1 starts Wide; the SI4732's filter numbers mean nothing there.
> - **HF-11** The relay follows the receiver in use, as stock does: energised while chip 1 is in use (18–64 MHz, FM or AM), released while the SI4732 is (below 18 MHz). Stock always releases it for the SI4732 (0x080114BC). It switches only when the receiver changes (tuning across 18 MHz), never while a chip is keyed or in the unkey wait; the receiver being left is muted first and the new one unmuted after the relay settles (it used to stay energised for all of HF mode).
> - **HF-12** Keys (decision 349, after nicFW's tuner keys): knob/▲▼ tune by the step; ◀▶ change the step (◀ a bigger one, ▶ a smaller), and the frequency's digit at that step is underlined; SIDE2 the next mode the frequency allows (a row of the modes shows for 1.5 s, the one picked lit); SIDE2 + knob 1 MHz; SIDE1 the next band in the list the mode picks (HF-32), staying in SSB or CW from USB, LSB or CW (HF-32.1); SIDE1 and SIDE2 held tune up and down (HF-12.5); \* a narrower filter, # a wider one (stopping at either end); digits frequency entry (\* point, then \* or OK enters, VFO-24); hold 3 / hold 1 seek up / down (HF-31); hold 4 the next AGC; hold 7 the recent list; hold 9 saves a channel (HF-26); hold MENU HF options (MENU-25), 0 there the full menu. Hold # stays key lock.
>     - **HF-12.2** USB, LSB and CW step 10 Hz, 100 Hz, 500 Hz or 1 kHz (ferrite#437: 100 Hz was too slow to find stations, 1 kHz too coarse to land on one); the 25 Hz fine tune (BFO) does finer. A band's step is kept in two bits, so 500 Hz took the place of 50 Hz.
>     - **HF-12.4** Two big steps for moving across a band quickly (ferrite#584), the last two ◀ reaches: AM 50 and 100 kHz, USB, LSB and CW 10 and 100 kHz, chip 1 FM 50 and 100 kHz; each receiver has six steps. A band's VFO (HF-27) keeps the step it was left on, these too.
>     - **HF-12.5** Hold SIDE1 tunes up by the step and hold SIDE2 down, repeating while held as ▲▼ do (the first step after 0.4 s, then every 0.1 s), so a frequency can be walked one-handed from the side keys (ferrite#652, decision 592). Their taps are unchanged (the next band, the next mode). Turning the knob with SIDE2 held is still its big step, and the hold then stops tuning. Only in HF mode's tuning view: on its options page, while a frequency is typed, and on every other screen the side keys keep their long presses (KEY-22's counter is hold SIDE2 alone elsewhere).
> - **HF-13** ABC (tapped or held) and hold V/M do nothing on HF mode's tuning screen; a toast says why. V/M tapped lists the memories (HF-37).
> - **HF-14** Hold MENU opens HF options: step, bandwidth, AGC, LNA, fine tune (BFO), recent list.
>     - **HF-14.1** On the options page the knob moves the selection as ▲▼ do (KEY-24.1), as on every options page; ◀▶ and OK change the highlighted value ("◀▶ Change" in the hint bar). Until 0.9.17 the knob changed the value there.
> - **HF-15** The screen (decision 349), top to bottom: the mode as a coloured badge, the filter and AGC as chips, the band and receiver (SI4732 or chip 1) at the right; the frequency, its tuning digit underlined; the step, and the signal as S units (S1 to S9, then dB over: S9 is -73 dBm) with the SNR on the SI4732; the band strip, where the frequency sits in its band (an amateur band in CW, data and phone parts, a broadcast band whole, with its edges); the S-meter with its S-unit scale; the last two recent frequencies (or the frequency being typed); then the keys as a grid of eight (SIDE2 Mode, SIDE1 Band, \* # Filter, 0-9 Freq, hold 3 Seek (hold 1 seeks down), hold 4 AGC, hold 7 Recent, hold 9 Save), so none is hidden. The BFO offset shows in USB, LSB and CW once fine tune is built (HF-35); until then \* and # are the filter in every mode.
>     - **HF-15.1** On the SI4732 the level is its reading (dBµV at the chip) less an estimated 20 dB for the board's front end (an LNA before the chip's AM input), as dBm at the antenna: the chip reads 13-33 dBµV of indoor noise on the whip, which a receiver measured at the antenna shows as about S2-S5 (Alex, Nov 3: S6-S8 on noise was wrong; no real station heard yet to calibrate against, so an estimate). Chip 1 (from 18 MHz) gives dBm itself.
> - **HF-16** SI4732 audio follows BCR-6 and BCR-7. PA7/PC5 are 1/1 for the SI4732's AM input (to confirm on the bench), set only by the path state machine.

> **Spec: SSB patch**
>
> - **HF-17** Ferrite never ships, publishes or commits the patch. Each owner imports it from their own stock `.BTF`. (Was BCR-8.)
> - **HF-18** Import it with the flasher (`--ssb-from`: the patch is bundled after the image, and the first boot copies it to SPI flash and verifies its SHA-256; later boots find it installed and write nothing), or over the link with `SSB_WRITE` (LINK-73; the cable, or Bluetooth past the PIN while a PIN lock is on: LINK-8; Console's Add SSB, INST-10.2): the same steps as the boot install (the region erased, the patch programmed, the header written last only once length, records and SHA-256 check), and USB, LSB and CW show at once, without a restart. Over the link only the known stock patch is taken (the on-screen question for another, INST-12, isn't asked there). Only the storage task writes it, to 0x008000 (layout 3, decision 333; 0x06B000 in layout 2). (Was BCR-9.)
> - **HF-19** As stock (decision 351): the SI4732 runs AM without the patch, and USB, LSB and CW with it: powered up with the patch flag (`POWER_UP 01 31 05`), 550 ms for the crystal, then the patch's 8-byte records streamed from SPI flash (a few seconds), then SSB_MODE (the filter's bandwidth, AVC on, AFC off), stock's AVC max gain and soft mute off. A change between USB, LSB and CW keeps the patch; a change to AM powers the chip up again without it, and back to a sideband loads it again. Stock waits 3 s at each such switch; Ferrite doesn't. (Was BCR-10.) The patch goes at a 3 µs I2C half period (about 150 kHz): at 1 µs the clock's low time was under the SI4732's 1.3 µs minimum (ferrite#88; decision 433).
>     - **HF-19.1** In USB, LSB and CW the chip tunes to the whole kHz and the rest goes on the BFO (SSB_BFO, Hz), so a step under 1 kHz moves only the BFO; CW is received on USB 700 Hz below the frequency shown, so a carrier on it is a 700 Hz tone. The filter's SSB bandwidths are 3, 2.2, 1.2 and 0.5 kHz (SSB_MODE's AUDIOBW). The BFO's sign (the chip hearing tune + BFO) is to confirm on a real signal.
> - **HF-20** With no verified patch, USB, LSB and CW are hidden and About says the patch isn't installed. AM and chip 1 still work. (Was BCR-11.)
> - **HF-21** As SAFE-9: a settings reset never erases the SSB patch. (Was BCR-12.)

> **Spec: transmit**
>
> - **HF-22** HF transmit (18–64 MHz, chip 1, FM or a home slot's NFM; AM is receive only) works in HF mode and from a home slot on those frequencies, under the same chapter 15 rules (TX-4).
> - **HF-23** In HF mode, any PTT (A, B, C or the side connector) transmits on the HF frequency, on chip 1 only, in FM (AM is receive only), where the region and Extend TX allow, with every chapter 15 check. It doesn't go home first (an exception to KEY-7).
>     - **HF-23.1** After any key-up in HF mode (PTT on 10 m or 6 m FM, or an automatic transmission) the HF receiver is set up again on the Radio task's next tick: its receive route, its tune and the speaker. The key-up leaves the transmit path's receive set-up and the speaker off, and the screen doesn't ask for HF mode again, so the receiver stayed silent until a retune (ferrite#130).
>     - **HF-23.2** No PTT is a slot's in HF mode, whichever slot is active and on any screen over HF mode (its recent list, the Status page): PTT with slot C the APRS slot active doesn't open compose (APRS-18), PTT B doesn't key slot B (KEY-7), and no slot's scan ends (SCAN-19); each transmits or refuses as HF-23 and HF-24 say, and HF mode stays on. PTT B set Off (KEY-7.7) does nothing here either (decision 566).
> - **HF-24** On an SI4732 frequency or mode (below 18 MHz, or USB, LSB, CW), PTT refuses: "Receive only here".
> - **HF-25** Before key-up the SI4732 is muted and its input switched away (TX-24); transmit is only possible on chip 1, so the relay is already energised (HF-11) and doesn't move.

> **Spec: memory**
>
> - **HF-26** HF mode's memories are channels (CHAN-26): hold 9 saves one (KEY-23), and recalling one opens HF mode on it. V/M lists them (HF-37).
> - **HF-27** Each HF band remembers its own VFO: frequency, mode, step, bandwidth, fine tune. In USB, LSB or CW, SIDE1 takes a band in SSB or CW whatever mode it was left in (HF-32.1).
> - **HF-28** The recent list holds the last 10 frequencies used (frequency and mode), newest first, without duplicates. A frequency counts as used after 10 s on it or a transmission. OK on an entry tunes it.
>     - **HF-28.1** # clears the recent list only after the shared confirm ("Clear the recent list?", MENU-23), from the list's own page and from HF mode's recent row; an empty list has nothing to ask.
> - **HF-29** The HF VFOs and the recent list live in RAM while in HF mode and are written to their own SPI sector (0x084000) on leaving and at power-off, never while tuning.
> - **HF-30** HF transmit starts on Low (TX-36).

> **Spec: seek**
>
> - **HF-32** SIDE1 walks one of two band lists, chosen by the mode, with no key to flip them (decision 349). AM: the broadcast list (LW, MW, then the SW broadcast bands 49 m to 13 m, low to high). USB, LSB, CW and FM: the amateur list (160 m to 10 m, CB inside it at 27 MHz by frequency, low to high, and 6 m in FM). AM on a frequency inside an amateur band or CB keeps the amateur list, so AM on 27 MHz or 10 m walks the amateur list. SIDE1 goes to the next band in the list from where you are, wrapping round to the first after the last; there is no band-before key, as hold SIDE1 tunes (HF-12.5, decision 592).
>     - **HF-32.1** *(decision 502, ferrite#355)* In USB, LSB or CW, SIDE1 keeps the SI4732 in SSB, so the patch stays loaded: CW stays CW; otherwise LSB below 10 MHz and USB above, so 17 m, 15 m, 12 m, CB and 10 m come up in USB (to 30 MHz, HF-10.1) whatever mode they were left in. 6 m isn't in the list then (SSB can't reach it). The band keeps its frequency (HF-27), and its step, bandwidth and fine tune if it was left in USB, LSB or CW. Left in AM or FM, or not used yet, it takes its SSB defaults, never the step and filter in use: 100 Hz steps, and the 3 kHz filter in USB and LSB or 0.5 kHz in CW.
> - **HF-33** Battery Save in HF mode is as in FM broadcast (BCR-19): the SI4732 stays awake while it plays and the BK4829 receivers you aren't using keep their sleep cycle.
> - **HF-35** The SI4732's AM settings are sent to it, at power-up and when they change (decision 292): the bandwidth (AM_CHANNEL_FILTER: 6, 4, 3 or 2 kHz), the AGC (Auto, or AM_AGC_OVERRIDE with a fixed index, Fixed 1 = index 0, the most gain, to Fixed 10 = 37, the least), stock's AVC max gain 0x7800 and soft mute off. Its seek steps by the band's channel spacing: 9 kHz on LW, MW 10 kHz in the US, Canada and Latin America and 9 kHz elsewhere, 5 kHz on shortwave. LNA and a fine-tune (BFO) setting aren't offered yet: HF-19.1's 10 Hz steps tune SSB finely.
> - **HF-36** Tuning on the SI4732 (a knob step, an arrow or a typed frequency) keeps the speaker amplifier on while the chip stays in the same mode (AM, or SSB and CW with the patch): the chip quiets its own audio while it tunes, so a step is heard as a short gap, never a click (ferrite#313; decision 500). Until 0.9.9 Ferrite switched the amplifier off and on around every tune (stock also goes quiet while tuning, ferrite#224): at 1 kHz steps and up that was a click at every step, at any volume (a 100 Hz step only moves the BFO and wasn't heard). A change of receiver (across 18 MHz) or of mode (a power-up, the patch) still turns the amplifier off first.
> - **HF-37** V/M in HF mode lists the HF memories: every channel below 64 MHz, whatever its zone, by number, hidden ones only with "show hidden" on. It is the channel browser's list (CHAN-14), reached only from here. It opens on the memory at the frequency tuned, else on the first, and scrolls only when that one is past the first page. Knob, ▲▼ and ◀▶ move. OK tunes the memory with its own mode (NFM as FM and Narrow) and returns to tuning. V/M or BACK returns with nothing changed. ABC opens the memory's actions: Edit (in place, EDIT-8), Rename, Move, Renumber, Copy to slot, Skip, Hide, Delete; not in channel-only mode (PIN-5). HF mode keeps receiving all the while. PTT and hold BACK do what they do on the tuning screen. Idle, the list, its actions and the editor go back to HF mode, never home.
>     - **HF-37.1** Copy to slot puts an 18–64 MHz memory on the active slot and returns to HF mode, whose own tuning stays. Below 18 MHz no slot can hold it: HF mode tunes it, and the toast says HF mode.
> - **HF-34** A band's step the first time it is tuned: 5 kHz on shortwave broadcast, 9 kHz on LW, MW 10 kHz in the US, Canada and Latin America (and before a region is set) and 9 kHz elsewhere, 100 Hz on amateur bands in SSB or CW; after that the band keeps its own (HF-27). HF mode starts on 31 m at 5 kHz.
> - **HF-31** Hold 3 seeks up and hold 1 seeks down, as nicFW's tuner (LP-3, LP-1), with the SI4732's own seek: in AM below 18 MHz only (the SSB patch has no seek, and chip 1 isn't the SI4732); elsewhere a toast says so. It searches HF mode's SI4732 range (150 kHz to 18 MHz) and stops at its edge rather than wrapping round. HF mode keeps the frequency it stops on; a seek that finds nothing in 15 s is cancelled where it got to. The radio keeps working while it seeks (MODE-7.1): a retune, HF off or a new seek cancels it.

### Under the hood


### Status

No mock-up. Receive is roadmap 2e (Listen); SSB with patch import in 3e; transmit in milestone 4 (4a, measured in 4e). The firmware's Radio task takes HF mode (Oct 7, 2026, not yet run on a radio): the SI4732 below 18 MHz, chip 1 through the relay from 18 MHz (decision 322), both through the path machine with the HF receiver cause, and hold 3 / hold 1 seek (HF-31); SSB waits for the patch import. Done when LW, MW and SW AM, USB and LSB with the patch, and 10 m FM on chip 1 all receive on the radio; leaving resumes everything; and the recent list survives a power cycle.


### Settled details

- SIDE2 does nothing in HF mode, and there is no band scan; seek is hold 3 / hold 1 (HF-31).
- overload is left to the chip's AGC, as stock: AVC max gain 0x7800 (0x3103) and soft mute off (0x3302 = 0), written since decision 292 (before, the chip's defaults ran); a fixed AGC (HF-35) is the user's attenuation. No attenuator switching. AM noise on 690 kHz indoors read 2-2,635 at PA2 (black, Oct 25, 2026, volume 56): AM runs hotter there than FM; LINK-13.7's stream of HF audio clips on loud AM until a level is set for it.
- Rule history and comparisons with stock and nicFW (kept here so the rules state behaviour only):
  - HF-10: decided Oct 7, 2026; stock uses the BK4829 there.
  - HF-11: changed Oct 6, 2026.
  - HF-22: changed Oct 3, 2026. Nov 24, 2026 (ferrite#84): a home slot's NFM there named.
  - HF-13, HF-26: changed Oct 14, 2026 (user, decision 159): hold 9 saves (hold V/M did); hold V/M joins V/M's toast, since the zone list means nothing in HF mode (KEY-23).
  - HF-4, HF-10.3, HF-13, HF-26, HF-37: decision 633, Dec 24, 2026 (ferrite#370, contributed by SV3GKD; ferrite#860).
  - HF-37: changed Dec 25, 2026 (Alex, on black: "we should just highlight current, and only scroll once we hit bottom"; ferrite#865): the list opened with the memory tuned in the top row, those before it out of sight.
  - HF-32: decided Oct 7, 2026; nicFW's tuner has one LW/MW/SW list, stock a fixed band list.
  - HF-33: decided Oct 7, 2026. Checked Oct 12, 2026: HF mode puts every BK4829 it doesn't use to sleep (watch and scan pause, HF-8), so none needs the cycle; the sleep step never touches the SI4732 (BCR-19).
  - HF-31: decided Oct 7, 2026. Changed Oct 15, 2026 (decision 164): the seek band is HF mode's SI4732 range and the seek stops at its edge; the chip's own AM seek band (520-1710 kHz, never set) and its wrap sent a seek up from 9.4 MHz to 1.71 MHz on the radio. Oct 15, 2026 (decision 165): the screen gave up on a seek at 15 s from the key, just before the Radio task cancelled it at 15 s from its start and reported where it got to, so the screen kept the old frequency while the receiver sat elsewhere, and the next seek took that stale report as its landing (down from 9.4 MHz "landed" on 10.94 MHz); the screen now waits 17 s and takes a landing only when the receiver's report moves off where it was before the seek.

### Open points

None.

---

