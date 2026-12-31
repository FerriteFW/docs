## 15. Transmitting: where, how much power, and the checks

### What it's for

Transmit works out of the box on the amateur bands of your region, at the power you pick. The firmware checks every transmission and refuses, saying why, when one would be out of band or unsafe for the radio.

### Using it

Press the slot's PTT (A, B or C) and talk; release to stop. The side connector's PTT transmits on the active slot. Hold 2 on home cycles power; MENU 2 sets it.

**Where you can transmit** = your region's amateur bands ∩ the calibration's TX windows ∩ what the hardware can do. Region is set in setup (page 3) or MENU 0 9 4 (MHz):

| Region | 2 m | 1.25 m | 70 cm | 6 m |
| --- | --- | --- | --- | --- |
| United States | 144–148 | 222–225 | 420–450 | 50–54 |
| Canada | 144–148 | 219–225 | 430–450 | 50–54 |
| United Kingdom | 144–146 | — | 430–440 | 50–52 |
| Europe (IARU Region 1) | 144–146 | — | 430–440 | 50–52 |
| Australia | 144–148 | — | 420–450 | 50–54 |
| New Zealand | 144–148 | — | 430–440 | 50–54 |
| Japan | 144–146 | — | 430–440 | 50–54 |
| China | 144–148 | — | 430–440 | 50–54 |
| Latin America (IARU Region 2 outside the US and Canada) | 144–148 | 220–225 | 430–440 | 50–54 |
| Philippines | 144–146 | — | 430–440 | 50–54 |
| Other (ITU common) | 144–146 | — | 430–440 | 50–52 |

Every region also has 17 m (18.068–18.168), 15 m (21.0–21.45), 12 m (24.89–24.99) and 10 m (28.0–29.7). Where your licence allows less, staying inside it is your call. **Extend TX** (MENU 0 8 8 4, off) widens this to everything the calibration and hardware allow, as stock: all of 18–64 MHz, and 136–174, 200–260 and 400–520 MHz within the calibration's windows, after a one-time warning: outside the amateur bands may be illegal where you are, and you are responsible. Every band uses the calibration's power curves at the level you pick, as stock does; on 1.25 m and HF that power isn't measured yet. Nothing is blocked outright, but on the emergency frequencies (406.0–406.1, 243.0 and 121.5 MHz) the first PTT only shows "Emergency frequency. PTT again to transmit" for 5 s; a second PTT within 5 s transmits.

**Where Extend TX reaches.** With Extend TX on, transmit is allowed on four ranges, each from its low edge up to just below its high edge:

- 18–64 MHz, all of it, CB included: FM only, on chip 1 through the HF relay, as stock's HF work mode.
- 136–174 MHz.
- 200–260 MHz, always at Low whatever level is set (TX-9).
- 400–520 MHz.

A frequency has to pass two checks: Ferrite's own list of ranges above, and the radio's calibration, which says where the radio may transmit and holds the power drive values. The factory calibration allows 136–174, 200–260, 400–520 and 330–400 MHz; 18–64 MHz always counts, as on stock. A radio whose calibration allows less gets the narrower range.

Still blocked with Extend TX on, and why:

- Below 18 MHz: only the SI4732 receives there, and it can't transmit.
- 64–136 MHz: neither check allows it. This is FM broadcast and the airband, and AM is receive only anyway.
- 174–200 MHz: the calibration doesn't allow it, and stock doesn't transmit there either.
- 260–400 MHz: 260–330 MHz has no calibration window and no power drive values. 330–400 MHz has both in the factory calibration (a window and a 350–400 MHz power row) and stock transmits there with Extend TX, but Ferrite leaves it out: no region's amateur band is there, and Ferrite's own range list and power lookup skip it.
- 520–1300 MHz: the UHF power values end at 520 MHz, and above 1000 MHz is receive only (VFO-21).

Inside the allowed ranges every other check still applies: the emergency frequencies' second PTT (243.0 and 406.0–406.1 MHz; 121.5 is outside the ranges), no AM transmit (the BK4829 has no AM modulator), no split across the band relay (receive on 6 m, transmit on 2 m, TX-37), receive-only channels, busy lockout, the battery, a receive-only build, and a blank or invalid calibration, which locks transmit everywhere.

The Transmit screen names the power level (LOW, MID, HIGH); its meter shows the mic level; no power or drive figure, never watts.

When transmit is refused, the screen names the reason and the menu path that fixes it: OK goes there (for a missing callsign, just the callsign page), BACK closes. Leaving the fix returns to where you were.

### Screens

| | | |
| --- | --- | --- |
| ![Transmitting](img/screens/Transmit.png) | ![Transmitting, daylight](img/screens/TransmitDay.png) | ![Transmit refused](img/screens/TxRefused.png) |
| Transmitting | Transmitting, daylight | Refused, with the fix |
| ![Transmitting, night red](img/screens/TransmitNight.png) | ![Setup, region and Extend TX](img/screens/SetupRegion.png) | |
| Transmitting, night red | Setup page 3: region, Extend TX | |

### Settings

| Menu | Setting | Values | Default |
| --- | --- | --- | --- |
| MENU 2 | TX power | Low, mid, high | Low |
| 0 8 1 | TX timeout | 30–600 s in 30 s steps (always on) | 120 s |
| 0 8 7 | Busy lockout default | Off, on | Off |
| 0 8 8 4 | Extend TX (0 8 8 alone in the terminal) | Off, on (warned once) | Off |
| 0 8 8 5 | Dry TX | Off, on: off at every power-on, never stored; on the radio's keys only | Off |
| 0 9 4 | Region | US, Canada, UK, Europe, Australia, New Zealand, Japan, China, Latin America, Philippines, Other | None until chosen in setup |
| Channel | RX only | On, off | Off |
| Channel | Busy lockout | Off, on | Off |

> **Spec: where you can transmit**
>
> - **TX-1** Transmit is allowed only where the region's band plan, the calibration's TX windows and the hardware range all allow it.
>     - **TX-1.1** Allowed = region band plan (table in code) ∩ calibration TX windows ∩ hardware range: outside the region's band plan, transmit is refused.
>     - **TX-1.2** Outside the calibration's TX windows (CAL-11), transmit is refused.
>     - **TX-1.3** Outside the hardware range, transmit is refused.
> - **TX-2** Extend TX: off by default; turning it on (setup or 0 8 8 4) shows its warning once; then allowed = calibration windows ∩ hardware range, and all of 18–64 MHz as stock (TX-41). Its state shows on Status, never in the status bar.
> - **TX-3** Emergency frequencies: nothing is always blocked, but they need PTT twice.
>     - **TX-3.1** Nothing is always blocked: on the emergency frequencies 406.0–406.1, 243.0 and 121.5 MHz (each ±25 kHz) the first PTT doesn't key and shows "Emergency frequency. PTT again to transmit" for 5 s.
>     - **TX-3.2** A second PTT within 5 s transmits.
>     - **TX-3.3** They lie outside the amateur bands, so in practice only Extend TX reaches them; 243.0 MHz is on the 200–300 MHz PA path, at the slot's level like the rest of it (TX-10).
> - **TX-4** HF (18–64 MHz), as stock: the region's amateur bands there transmit: 17 m (18.068–18.168), 15 m (21.0–21.45), 12 m (24.89–24.99) and 10 m (28.0–29.7 MHz) everywhere, and 6 m at 50–54 MHz in the US, Canada, Latin America, Australia, New Zealand, Japan, China and the Philippines, 50–52 MHz in the UK, Europe and Other (the national allocations; IARU Region 1's common 50–52 where countries differ). With Extend TX all of 18–64 MHz transmits, CB included (TX-41). HF always uses the HF path (chip 1, PE14) with the relay energised, the PA drive from the calibration's HF rows at the chosen level (0xF190, entry (MHz − 15)/5, at most 11), as stock. HF transmit (FM on chip 1; AM is receive only: the BK4829 has no AM modulator) works from a home slot on 18–64 MHz and from HF mode, with every rule here: region, Extend TX, calibration.
> - **TX-5** Refuse any frequency the BK4829 can't tune.
> - **TX-6** Check the final TX frequency, after offset or split, reverse, talkaround and trims: the carrier frequency itself against the band edges, with no half-bandwidth margin (as stock, decision 97).
> - **TX-7** The TX chip's registers are read back before the PA is driven.
>     - **TX-7.1** Before driving the PA, read back REG_38/39, REG_30, REG_36 and REG_3B from the TX chip.
>     - **TX-7.2** Refuse on any mismatch.

> **Spec: power**
>
> - **TX-8** Low, mid, high; default Low. PA drive comes only from the calibration curve for that band and level, clamped to the highest calibrated value.
> - **TX-9** 1.25 m (the 200–300 MHz PA path, 243.0 MHz included) always transmits at Low, whatever level is set (decision 260): the PA drive from the calibration's Low 200–300 MHz row, entry (MHz − 200)/5 (CAL-14). Mid and High draw more current there for no more RF out and only stress the finals. The setting keeps its level for other bands; the Transmit screen and the readback say LOW on 1.25 m. Output at Low not measured yet (TX-10.6).
> - **TX-10** The 200–300 MHz PA path is open as soon as the calibration is valid: no bench lock (decision 224).
>     - **TX-10.1** Retired (decision 224): until a 0.25 W ceiling was measured, a key-up in the 1.25 m band (219–225 MHz) was refused.
>     - **TX-10.2** Retired (decision 224): until then 243.0 MHz was refused too, the emergency double PTT included.
>     - **TX-10.3** Retired (decision 224): once measured, the path was to keep a 0.25 W cap.
>     - **TX-10.4** A key-up in the region's 1.25 m band (the US 222–225, Canada 219–225 MHz) transmits at the slot's level.
>     - **TX-10.5** 243.0 MHz (Extend TX) transmits after the emergency double PTT (TX-3), at the slot's level.
>     - **TX-10.6** The output on 1.25 m at each level is compared with stock's on the same radio, into a dummy load.
> - **TX-11** The PA lookup refuses any frequency outside its row's span; it never falls through or reads past a 16-byte row.
> - **TX-12** Power is a level name, never watts.
>     - **TX-12.1** Power shows as its level name only (LOW / MID / HIGH), 1.25 m too.
>     - **TX-12.2** The Transmit screen shows no power or drive figure, never watts.
>     - **TX-12.3** Its meter is the mic level, amber near full deviation (drive only ever read ~100%): the keyed chip's voice amplitude (BK4829 REG_64), so it shows whichever mic is in use, the speaker mic's too (decision 430; the PA0 tap stock's VOX reads never hears the speaker mic). It's in dB over REG_64's quiet floor, 1 dB a twentieth of the bar, full at 20 dB: REG_64 read 110–114 with the mic quiet and, for speech at a normal distance, a median of 263 and peaks of 700–1050 (black, Nov 22, 2026; decision 431).
>     - **TX-12.4** With a speaker mic plugged in, the meter's row names the mic in use at its right: "Spk mic", or "Radio mic" when the radio's own PTT picked the radio's mic (SND-12.7). Without one, nothing.
>     - **TX-12.5** The meter includes the gain the key-up applies: REG_64 reads the mic before the gain stages (black with a speaker mic, Nov 24, 2026: 108–112 silent at Mic gain 1, 8 and 12, while the noise on air rose 22 dB), so the reading in dB gets the gain against the scale's own (Mic gain 9: REG_7D 0x3F, REG_2C 34), half a dB a REG_7D count and about 1 dB a REG_2C count. Mic gain 12 reads about 8 dB higher than 9, Mic gain 1 about 16 dB lower. A reading at the quiet floor stays empty at any gain, so silence never lights the bar. (ferrite#180: the meter showed the same at any gain.)
>     - **TX-12.6** Keyed on the speaker mic (SND-12.7: its own PTT), the screen is drawn once and then left still until the unkey: the meter, mic level and timeout bar don't move. The panel bus's traffic as they redrew was heard as noise in the speaker mic's audio (a Discord report on 0.9.12 with a MIC-950, ferrite#549; other firmware for this radio cured it the same way). On the radio's own mic the screen keeps drawing. A quick fix until it's measured on the bench (SDR recordings of the TX audio, frozen against slower redraws). Test: `speaker_mic_key_up_keeps_the_screen_still`.

> **Spec: calibration and identity**
>
> - **TX-13** Calibration is checked, never replaced: stock's built-in TX limits and PA curves are never compiled in. A blank or invalid sector locks transmit on every band; receive still works.
> - **TX-14** Valid means: programmed flag (0xF0E0) not 0xFF; every PA byte plausible (not 0x00 or 0xFF); low < mid < high; a marked factory crystal trim within ±20 ppm (applied, CAL-12); tone gains fit 7 bits; TX windows not blank, each enable byte 0x00, 0x01 or 0xFF, each enabled window valid BCD with lo < hi (CAL-11); CRC unchanged since install.
> - **TX-15** Transmit is also locked unless the MCU reads as AT32F403AVGT7. About and Status name the failed check.
> - **TX-16** As SAFE-9: none of stock's power-on modes exist.

> **Spec: pressing PTT**
>
> - **TX-17** Every transmission (PTT, VOX, DTMF, APRS, KISS, remote KEY) runs one sequence in the Radio task, with the same checks.
> - **TX-18** PTT A transmits on the active slot and PTT B on slot B from any screen, returning to home first (exceptions: KEY-7); side-connector PTT uses the active slot. PTT works with the keys locked unless they were locked in "All" (hold #, then \*: KEY-13, KEY-14.3).
> - **TX-19** As SAFE-14: a PTT held at power-on is ignored until released.
> - **TX-20** Refusals beep and show the TX refused screen (reason + fixing menu path).
>     - **TX-20.1** Refuse with the TX refused screen (reason + fixing menu path) when: outside the allowed range; RX-only channel; another transmission in progress; no callsign (automatic transmit); TX needs the other band relay state from RX (TX-37); the slot is in AM ("AM is receive only": the BK4829 has no AM modulator).
>     - **TX-20.2** Refuse the same way on busy lockout.
>     - **TX-20.3** Refuse the same way with the battery below cut-off.
>     - **TX-20.4** Refuse the same way when the calibration or hardware check failed.
>     - **TX-20.5** Each refusal beeps.
>     - **TX-20.6** A slot in WFM (broadcast FM on the SI4732, BCR-33) refuses as AM does, saying why: "WFM is broadcast FM, receive only. For 25 kHz two-way FM pick FM, for 12.5 kHz NFM.", with MENU 3 Mode as the fix (the toast: "WFM is broadcast: RX only"). It said "Receive only here", HF mode's words. Decision 417.
>     - **TX-20.7** The refused screen's reason and the line before its fix come from the text pack (UPD-22, decision 571). Without the pack the reason reads "TX refused (code N)", N the refusal's place in `txplan::Refusal` counted from 0 (code 12: AM is receive only), and the line before the fix is left out; the refusal, its beep and its fix chip are the same.
> - **TX-21** Busy lockout is on or off, as nicFW: on refuses PTT while the channel's squelch is open (a carrier); there is no wrong-tone mode (the record keeps its one bit).
>     - **TX-21.1** Busy lockout default (0 8 7) is the three VFOs' busy lockout, set on all of them as it changes, and a new channel's from Add repeater or HF mode; a channel saved from a VFO takes the VFO's. Channels keep their own.
> - **TX-22** While keyed: the red LED and the Transmit screen.
>     - **TX-22.1** While keyed: red LED.
>     - **TX-22.2** While keyed, the Transmit screen (slot, frequency, power level name, mic level, tone sent, timeout, battery under load).
>     - **TX-22.3** MENU does nothing while keyed.
>     - **TX-22.4** With PTT held no key leaves the Transmit screen, nor a satellite's (which shows the transmission itself), in HF mode too: hold BACK is a long D (DTMF-11), and the RM-08's keys that open a page (hold "—", APRS) do nothing. It goes when the PTT is let go or the transmission ends (decision 650). A dialled DTMF call has no PTT to let go: hold BACK ends it and goes home (KEY-5).
> - **TX-34** Watched slots pause while any slot transmits and resume at unkey (WATCH-16).
> - **TX-37** RX and TX must need the band relay (PC4: chip 1's HF path below 64 MHz) in the same state; the relay never switches at key-up. A split or shift that crosses it is refused when set, on the radio (slot editor, MENU 5, channel editor), in the terminal's channel editor, `ch` and `load` ("Split TX needs the HF relay: not allowed with this RX frequency"); a VFO retuned under a split into a crossing pair is refused at PTT, with the TX refused screen and MENU 5 Offset as the fix. Cross-band pairs on the same side, such as RX 446.000 / TX 146.520, are allowed. The TX chip isn't flagged; PTT explains.
> - **TX-35** Automatic transmissions never key on an emergency frequency (TX-3); only a person's PTT pressed twice does.
>     - **TX-35.1** A remote `KEY` on an emergency frequency is refused: no carrier.
>     - **TX-35.2** An APRS beacon is refused on an emergency frequency.
>     - **TX-35.3** A KISS frame is refused on an emergency frequency.
>     - **TX-35.4** VOX is refused on an emergency frequency, and never opens the emergency prompt nor answers it.
>     - **TX-35.5** Each of these refusals shows a toast saying why ("No VOX: emergency frequency" for VOX).
>         - **TX-35.5.1** An automatic transmission's toast (a beacon, KISS, a message, a reply, SSTV, refused or not built) reads "Beacon not sent:" and the reason; where the reason doesn't fit the line after that, the head is the transmission alone ("Beacon: repeater running"), then "Not sent:". The reason is shown whole (WFM's, the longest, meets only SSTV, whose short head leaves it room).
>     - **TX-35.6** Only a person pressing PTT twice can transmit there.
>     - **TX-35.7** The APRS frequency on A or B while C is the APRS slot asks for PTT twice the same way, and refuses VOX and remote key-ups (APRS-21.3).
> - **TX-51** Automatic transmissions (APRS beacons, our messages, acks, digipeats, KISS frames) never key while HF mode, the band scope, the frequency counter, tone search, the satellite screen or ACARS runs (HF-6, SCOPE-13, SAT-14, ACARS-11; decisions 462 and 615). A person's PTT still keys. Home's scope strip doesn't hold them: it stops for the key-up (TX-24).
>     - **TX-51.1** Beacons (Beacon now too) and our messages wait, and go when the mode ends; a frame already waiting for a clear moment waits too.
>     - **TX-51.2** Acks owed and a waiting digipeat are dropped: they'd be stale by the time the mode ends.
>     - **TX-51.3** A KISS frame waits within KISS-13's 5 s; one still waiting then is dropped with a toast naming the mode ("KISS not sent: HF mode", HF-7).
>     - **TX-51.4** The pause holds through a person's key-up from the scope or HF mode.
> - **TX-52** While Console is connected over the cable (a link session on the cable, LINK-28), the radio's own PTT doesn't key: the TX refused screen says "Console is connected over the cable: PTT is off until it disconnects." A remote key-up over the link (LINK-20) still keys, and so does any PTT with Dry TX on (MENU 0 8 8 5, the PA at 0). A Bluetooth session doesn't block PTT. "Connected" is the cable's link session being active (a link frame within 10 s, `link::ACTIVE_MS`, LINK-28): a cable plugged in with no link session, the terminal or KISS on the cable don't block; PTT works again 10 s after Console's last frame (decision 528). A satellite's uplink follows the same rule (SAT-10.1).
> - **TX-36** HF transmit (18–64 MHz) always starts on Low: each time you tune onto an HF frequency, the power is Low until you raise it, because nothing on the radio measures the antenna match.

> **Spec: key-up and unkey**
>
> - **TX-23** The key-up runs in a fixed order.
>     - **TX-23.1** Key-up: PA drive 0 → all path pins clear → relay and its settle time → TX path → BK4829 TX → read-back (TX-7) → PA ramp.
>     - **TX-23.2** The PA ramps to the calibrated level.
> - **TX-24** The SI4732 input (PA7/PC5) is switched away and the SI4732 muted before key-up; PTT in FM broadcast exits it first, with a broadcast slot it stops the broadcast first and starts it again after (BCR-29), and in HF mode transmits from HF mode (HF-23).
>     - **TX-24.1** A data key-up (an APRS beacon or frame, a KISS frame, an SSTV picture) stops the broadcast before it and starts it again after, as PTT does: the Radio task refuses any key-up while broadcast plays, and a data key-up has no screen to say so (decision 435).
>     - **TX-24.2** An APRS or KISS frame due while another transmission is under way (an SSTV picture, a PTT, another data key-up) waits for it to end, without counting against the channel's busy wait; and a key-up refused because one is under way leaves that one keyed (decision 442).
> - **TX-25** Unkey only when every PTT input is released (PE3, PE2 and PE6). One of two PTTs let go, or VOX's end, leaves a transmission that another held PTT keeps; that one's release ends it.
> - **TX-26** Unkey: tail tone, roger and CW ID while still keyed → PA drive 0 → wait ≥ 100 ms → paths back to RX.
>     - **TX-26.1** The unkey's PA drive 0 is DAC2's data set to 0 with channel 2 left on, as stock (V0.30's unkey: one DAC2 = 0 write, then the 100 ms wait; stock's DAC2 is on from boot to power-off). PA5 is never switched to a GPIO at the unkey: from the first key-up it stays the DAC's output, at 0 V between key-ups. Beeps and playback on DAC1 change only channel 1's bits, and a beep's end resets the DAC only while channel 2 is off. Only the safe state (SAFE-7) resets the DAC and drives PA5 low as a GPIO (ferrite#354, decision 509).
> - **TX-27** Break before make: all path pins clear before one is set; RX and TX paths never on together (crossband's XB-6 is the one exception, on different chips).
> - **TX-28** The relay never switches while a chip is keyed or in the unkey wait.
> - **TX-29** Battery Save never writes path pins or sleeps a chip while either chip transmits or is in the unkey wait; the sleep itself refuses while keyed, whoever asks (decision 128).
> - **TX-45** Key-up writes the TX chip's bandwidth with every TX frequency, as stock: REG_43 0x3028 wide, 0x4008 narrow (0x0801DE38–0x0801DE52), from the keyed slot (HF mode: its NFM mode; crossband: the TX side's own, decision 95), whatever the chip last held.
> - **TX-47** Unkey in stock's order (PTT states 3 and 4, 0x08024D80 to 0x0801D224; decision 127), with a carrier hold that a cut skips: 400 ms with tail elimination, 100 ms without (TX-47.7).
>     - **TX-47.1** At every voice unkey the carrier is held after the end tone and CW ID: 400 ms with tail elimination on (stock's +0x07 = 40 at every unkey, 0x08024DD8; the tail plays inside it), 100 ms with it off (TX-47.7); each starts with the generator's 200 ms silent lead-in (TONE-10), so a Quindar end tone keeps the carrier up about 450 ms before the hold.
>     - **TX-47.2** The steps in stock's order: end tone and CW ID while keyed (TONE-8), the audio stage on (PB8, as stock), the hold, PA drive 0, the 100 ms unkey wait (V0.29), the chip out of transmit (PA control off, REG_30 0; receive is set up by the next tune, not before the wait), then the TX path clear and the receive path back.
>     - **TX-47.3** A remote key-up's lost keepalive is a cut (LINK-20): no hold, no end tone or CW ID.
>     - **TX-47.4** The other cuts (timeout, duty limit, battery under load, a remote key-up's session closing) skip the hold and the tones too.
>     - **TX-47.5** A data key-up (APRS, KISS) also turns the audio stage on after the PA ramp, as stock before its AFSK (0x080091BC), until the unkey.
>     - **TX-47.6** A data unkey (APRS, KISS) holds nothing and plays no tail: the PA goes to 0 as the frame ends, then the unkey wait, so the digipeat or ack that follows is heard (decision 296; stock holds 400 ms after its APRS bursts too).
>     - **TX-47.7** With tail elimination off (0 8 8 mode Off, or a channel's Off, TONE-7), a voice unkey holds the carrier only 100 ms, then drops it, so the other side hears no tail and the radio is back on receive sooner. With it on (TX or Both) the hold stays 400 ms, the tail inside it (decision 563, ferrite#72).
> - **TX-48** Dry TX (0 8 8 5, off): a switch in the full-power `tx` build for bench tests from the PC. While on, every key-up holds the PA drive at 0 at the one choke point (the firmware's `pa::set`); everything else runs as usual (the sequence, tones, the Transmit screen, timeouts, the duty limit). It is off at every power-on (but in the tx-bench build, TX-48.1) and never stored (not in the settings record, the saved state, `dump` or `load`), and it changes only with the radio's own keys: the terminal's and the link's `set` turn it on but never off (TX-48.2), the link's remote keys reach the row but never change it (greyed for them), `get 0 8 8 5` reads it. Greyed in a receive-only build ("no transmit in this build"). While on: "DRY" in the status bar (SBAR-22); on the Transmit screen while keyed "Dry TX: no RF" in place of "Battery under load" (the volts stay); the readback says `bar ... dry=1` and `transmit ... dry=1`; LINK-35's build byte says 3 (`tx+dry`); the cable sends while keyed (TX-43.2). The UI hands the switch to the PA's choke point before any command to the Radio task. `bench.py` and `tworadio.py` key a `tx` build only while it says `tx+dry` and its bar says `dry=1` before each key-up; what needs a bench command (`txtest`: the suites, the AFSK level sweep) is skipped with its reason.
>     - **TX-48.1** The bench radio's `tx-bench` build (full power with the bench commands) starts every power-on with Dry TX on and says so on the cable's boot report ("TX BENCH: Dry TX on at power-on"); turning it off by hand at 0 8 8 5 is the deliberate step before a real-power key-up. It replaced the `tx-dry` build (the PA held at 0 at build time; decision 193).
>     - **TX-48.2** `set 0 8 8 5 On` from the terminal or the link turns Dry TX on (it only takes power away; `bench.py --dry-on` asks for it), in every transmit build: a user build without the line commands (LINK-34) takes this one line over the link's `CMD`, after the PIN on Bluetooth as every request (LINK-30), and refuses every other ("Line commands: not in this build."; decision 597). Off is refused in every build ("Dry TX goes off only on the radio"): no PC can bring full power back. Still off at every power-on but in the tx-bench build.
> - **TX-49** No tone the user didn't ask for goes out: before every key-up the keyed chip's DTMF detection (DEC-6) is turned off (REG_70 = 0, the tone generator's register), and it is armed again by the receive tick after the unkey's retune (decision 306). Found on the bench Oct 27: with APRS mode off and 0 4 3 on (the default), every key-up carried 1000 Hz at 1.5 kHz and 3300 Hz at 1.2 kHz deviation under the voice.
>     - **TX-49.1** The transmit set-up turns REG_70 and the FSK modem off on the keyed chip, whatever set them, as stock's "tones off" does: the pager's modem (DEC-23, tone generator 2 on) or SAME's (DEC-19) left there went out as a steady tone under the voice (daily use, Nov 28, 2026: a tone mixed into clear's speaker-mic transmission; not confirmed on the radio yet). Both are set up again after the unkey; the end tone, a tone burst and DTMF turn the generator on again when they play.
>     - **TX-49.2** One owner for each chip (decision 492): each BK4829's tone register (REG_70), FSK modem (REG_58-5F, with DTMF detection's REG_24) and mode (REG_30) have one owner at a time, on the Radio task's owner table: transmit, the bench's FSK test (TERM-43), or one decoder (DTMF detection, DEC-6; the pager, DEC-23; SAME, DEC-19). A user writes its set-up only on a chip it owns. Every key-up (PTT, a beacon, a crossband pass, a satellite uplink) takes its chip from whoever had it, that set-up turned off first; every unkey (a release, a cut, a refusal after the set-up) lets it go with the tone generator off, as stock's "tones off" (a cut in the middle of a tone burst, a DTMF digit or the end tone otherwise left it on). REG_30 is transmit's while it owns the chip, the receive path's otherwise.
>     - **TX-49.3** Who takes a chip from whom: transmit from anyone; the bench's FSK test from a decoder; between decoders the first to claim keeps it, but DTMF detection stands aside on SAME's chip (DEC-6) and while the APRS slot is held (DEC-6.3), so SAME and the pager get theirs a tick later. Nobody turns off another user's set-up but by taking the chip: a user letting go turns off only its own. (Before, turning Pager mode on with DTMF detection on slot C's chip set the pager's modem up and then cleared its REG_70 with DTMF detection's off, in the same tick.)
>     - **TX-49.4** A decoder that wants a tuned chip nobody else holds is set up there by the end of the next tick: after an unkey, a crossband pass, a satellite key-up, the bench's test, a retune or a wake, an exclusive mode (HF, satellites, the repeater, the scope, the counter, tone search; the repeater's sides are home's own slots, so nothing retunes after it), and SAME after each burst. A chip asleep isn't written: its decoder keeps it, not set up, until it wakes. (Before, a satellite key-up turned DTMF detection off but left SAME and the pager thinking themselves set up.)
>     - **TX-49.5** While keyed, the keyed chip carries only transmit's own tones (the end tone, a tone burst, DTMF, CW ID, the bench's tests): no decoder's tone generator, detector or modem.
> - **TX-50** A refusal from the Radio task ends only a key-up made before it: the Radio task counts its refusals (the sequencer's cut-offs too), the screen notes the count at each key-up (PTT and a satellite pass alike), and a refusal still in the status from an earlier key-up is not this one's. Taking a refusal, the screen also sends an unkey, in case the Radio task keyed. (A review of Nov 20, 2026: an old refusal read as the new key-up's answer left the screen showing "Transmit refused" while the Radio task keyed, with no unkey to come: the carrier stayed up to the 605 s backstop.)
> - **TX-46** The TX chip's set-up at every key-up is stock's TX start (0x0801EAF8; decision 126), whatever receive left: REG_30 = 0 and about 50 µs, REG_47 0x6142 (stock's route while keyed), the frequency and REG_43 (TX-45), the sub-tone with the calibration's deviation (TONE-1, TONE-16), REG_7D's mic gain (VOX-15, VOX-6), then REG_40 = (REG_40 & 0xF000) | 0x50A (0x0801E9E0). Keying (after the TX path, TX-23) writes REG_30 0x0200 on a wide channel or 0 on a narrow one, about 50 µs, then 0xC1FE (0x0801E5CC); a tone while keyed (the end tone, CW ID, live DTMF, the tone burst) switches REG_30 straight to 0xC3FA and back, one write each way with no step, with REG_47 back to 0x6142 (decision 555: stock steps through 0x0200 here too, which took the chip out of transmit for 50 µs with the PA still biased, and shut the radio off at the unkey on UHF High, ferrite#354).
>     - **TX-46.1** After the deviation, REG_50 = 0x3B18, as stock V0.29 writes it at key-up (decision 431). It reads back 0 and made no difference measured on black; kept as stock's.

> **Spec: limits**
>
> - **TX-30** Every transmission has a timeout, always on (0 8 1).
>     - **TX-30.1** Timeout always on, 30–600 s in 30 s steps (0 8 1, as stock's TOT steps).
>     - **TX-30.2** No pre-alert setting: the Transmit screen's timeout bar shows the time left, in its warning colour for the last 10 s, and a beep warns 30 s before the timeout (TX-30.6). At the timeout (TX-30.3) the alert tone sounds once, about 0.4 s after the unkey, when the transmitter is off (a speaker mic hears it too), as most radios do.
>     - **TX-30.3** At the timeout, unkey by TX-26: the UI unkeys at the setting.
>     - **TX-30.4** The Radio task's sequencer, told the same setting, unkeys 5 s after it as the backstop.
>     - **TX-30.5** PTT must then be released before it transmits again; holding it does nothing. VOX doesn't key either while that PTT is held.
>     - **TX-30.6** With a timeout longer than 30 s, one short beep (1050 Hz, 150 ms) 30 s before it, while still keyed, at Beep volume (0 7 5 2), on the radio's own speaker (and a speaker mic's). A 30 s timeout gets none. The microphone is off for it, as for the talk permit (TONE-21.1): the transmitter goes to tone transmit with the generator silent, the beep plays from DAC1 to the speaker amplifier only (PC12 low, the PA drive untouched), the tone and the speaker go off, 30 ms of silence follow, then the microphone opens again. The far end hears about 0.2 s of quiet carrier. Only a voice key-up gets it: never a data key-up (APRS, SSTV: DAC1 may be theirs), a DTMF sequence being dialled, a bench test or the crossband repeater. The Radio task times it from its own key-up, 30 s before 0 8 1's timeout. No setting.
>     - **TX-30.7** The timeout runs whatever screen is up: a satellite's pass page (SAT-9) and under an alert's banner (INBOX-12) too. Until 0.9.20 the screens' own timeout ran on the Transmit screen alone, and elsewhere only the Radio task's limit (TX-30.4) ended it.
> - **TX-31** Long transmissions are duty-limited.
>     - **TX-31.1** Long transmissions step power down or stop after a duty-cycle limit.
>     - **TX-31.2** That limit is set on the bench (the board reached about 86 °C after 2 min at full power on 2 m).
> - **TX-32** Battery: a warning before the cut-off; refuse below it; sample during transmit and unkey (TX-26) below the under-load threshold, with hysteresis: the reading must stay under it for 500 ms without a break (10 or more samples at the keyed tick), so one low sample never unkeys.
> - **TX-33** Power switched off while keyed (a crossband pass too): the safe state runs first, before any chip sleeps or the SI4732 is touched: PA drive 0, the repeat audio off, the chip out of transmit, the unkey wait, every select off; no end tone, CW ID or tail. Then power is released (PA11). Stock unkeys nothing here.
> - **TX-38** The duty limit (TX-31), until the bench sets it: keyed time fills a 300 s bucket, weighted by power because heat follows power: High fills it at full rate, Mid at half, Low at a quarter (continuous transmit from cold: High 5 min, Mid 10 min (the longest timeout, TX-30, comes first), Low 20 min). It drains at half of real time while unkeyed; full, it unkeys (no end tone) and refuses with "The transmitter is cooling" until the bucket is half empty (about 5 min). The TX timeout (TX-30) is separate: it limits one transmission, this limits heat across many.
>     - **TX-38.1** A warning comes once a transmission when the bucket is 30 s from full at the keyed power's rate: TX-30.6's warning beep, the transmission going on, so a contact can be wrapped up before the limit cuts it. ferrite#681.
> - **TX-39** The Radio task's own refusals (TX-17) show the TX refused screen like the UI's: "AM is receive only" (fix MENU 3, Mode; HF mode's AM too), an emergency frequency without a person's second PTT on the prompt (TX-35), "Release PTT" after a timeout (TX-30), and the duty limit (TX-38). It also makes the UI's own refusals again from its own state, so no path to it skips them (decision 128): a receive-only channel (CHAN-4, sent with each slot), busy lockout with the squelch open (TX-21), HF mode on an SI4732 frequency or mode (HF-24), the SI4732 still playing a broadcast (TX-24), the relay in the other state (TX-37), and a frequency outside every PA curve row (TX-11).
>     - **TX-39.1** A key-up's slot outside A–C (satellite mode's, HF mode's) is named on the transmit and refused screens ("Satellite", "HF mode"), never looked up among the three slots: a refused satellite key-up faulted the radio there (ferrite#124, decision 438).
> - **TX-40** CW ID goes after voice transmissions only (as the end tone, TONE-11), at the first unkey after power-on and then once 10 min have passed since the last (VOX-12); it is skipped at a timeout, battery or duty cut-off and stays due for the next unkey.
> - **TX-41** With Extend TX on, all of 18–64 MHz transmits (CB included), as stock's HF work mode: stock's loader replaces the calibration's TX windows with 18–64 MHz there, so a valid sector counts as a window on all of 18–64 MHz (CAL-11). Below 18 MHz never transmits (the SI4732's, HF-24). HF transmit starts on Low (TX-36; `txplan::check`, tested).
> - **TX-42** As SAFE-14: no transmission until every PTT input has read released once after boot; held over 1 s at boot shows "PTT stuck".
> - **TX-44** The keyed checks run for every transmission, HF mode's included.
>     - **TX-44.1** TX-30's backstop timeout and TX-31's duty limit run for every transmission, HF mode's included.
>     - **TX-44.2** TX-32's battery check runs for every transmission, HF mode's included.
> - **TX-43** While keyed the cable is quiet, so no data reaches TX audio (decision 130).
>     - **TX-43.1** While keyed, nothing is sent on UART4 (the cable): the terminal, link, KISS(UART) output, the cable log and XON/XOFF wait, so a bias resistor from pin 11 never carries data into TX audio. The Radio task marks the radio keyed just before the key-up's plan runs and the cable asks before every byte, so at most the byte in flight overlaps. Bluetooth isn't held.
>     - **TX-43.2** Dry TX on (TX-48: PA drive held at 0) sends on, so the bench can read the chips over the cable while keyed (not with a speaker mic connected outside a link session: SND-14).
>     - **TX-43.3** PC10 stays a high GPIO whenever UART4 isn't sending, as stock.

### Under the hood


### Status

Mock-ups drawn Oct 2, awaiting review (0c). Built in roadmap 4a, measured in 4e. Done at the milestone 4 gate: power and frequency within stock's figures on every band and level, 1.25 m and HF included, no spurious worse than stock's.


### Settled details

- the mic meter reads PA0 (ADC2 ch 0), the mic-level tap stock's VOX samples (`analysis/audio_path.md` §2); the BK4829's REG_64 isn't needed (stock never reads it). Bench-confirm the scale. Written Oct 7, 2026 (decision 85): the `tx` build reads PA0 each tick while keyed into `TxLive::mic`, its top 8 bits with 160 counts as full deviation (`tonegen::mic_percent`, to confirm).
- After a timeout, PTT must be released before it transmits again: holding it does nothing (decided Oct 6, 2026).
- Band edge: the transmit check tests the carrier frequency only, as stock does; no half-bandwidth margin (decided Oct 8, 2026, owner: match stock). Staying clear of the very edge is the operator's call.
- tx-gotchas proposals now in the plan: PTT on AM is refused (33; TX-20; SSB and CW exist only in HF mode, on the SI4732, which never transmits, HF-24); automatic TX needing the other relay state waits, e.g. a beacon (12; APRS-20, SAFE-20). Settled (decision 76, Oct 7, 2026): the boot PTT guard (9) is adopted though stock has none (TX-42); UART4 stays quiet while keyed (30; TX-43); PB10 low during TX is copied from stock (31; GPS-22). An MCU temperature cut-back (14), which stock and nicFW don't have, is noted and skipped for now: the power-weighted duty limit (TX-38) budgets heat, and the MCU's sensor sits far from the PA (decision 77; roadmap's Later list).
- Rule history and comparisons with stock and nicFW (kept here so the rules state behaviour only):
  - TX-4: changed Oct 3, 2026; changed Oct 21, 2026 (decision 224): 17 m, 15 m and 6 m added, all of 18–64 MHz with Extend TX, as stock.
  - TX-6: the margin in its old wording ("half the bandwidth as edge margin") was dropped on Oct 8, 2026 (decision 97) but the rule kept it until Oct 15, 2026 (decision 176): a bench test written to the old words expected 144.002 MHz refused.
  - TX-7: decision 97, Oct 8, 2026. Stock reads nothing back before driving the PA (it only checks the nominal TX frequency against its band limits); the full read-back is Ferrite's deliberate addition, approved by the owner (`analysis/tx-gotchas.md` item 7). REG_3B is compared with each chip's value after start-up, since Ferrite never writes it. Built in `ferrite_radio::chip::key_mic`; a mismatch names the register in the cable log and refuses as Locked.
  - TX-9: the 0.25 W cap was decided Oct 2, 2026; dropped Oct 21, 2026 (decision 224): stock caps nothing on 200–300 MHz.
  - TX-10: decided Oct 3, 2026; changed Oct 13, 2026 (decision 122): the whole 200–300 MHz path, 243.0 MHz included, until measured. The lock dropped Oct 21, 2026 (decision 224): TX-10.1 – TX-10.3 retired, TX-10.4 – TX-10.6 new.
  - TX-12: decided Oct 5, 2026; decided Oct 3, 2026.
  - TX-14: the windows and the trim lock built Oct 13, 2026 (decisions 120, 122).
  - TX-20: decided Oct 6, 2026.
  - TX-21: decided Oct 7, 2026, decision 74.
  - TX-37: decided Oct 4, 2026.
  - TX-36: decided Oct 3, 2026.
  - TX-30: decided Oct 6, 2026.
  - TX-30.6: decision 582 (Dec 15, 2026, ferrite#537). Stock's menu has only the timeout itself (TOT); our analysis doesn't show whether stock beeps before the cut.
  - TX-38: decided Oct 7, 2026, weights to confirm on the bench.
  - TX-38: bucket doubled to 240 s and the drain from a quarter to half of real time (Nov 24, 2026, decision 451, ferrite#228).
  - TX-38, TX-38.1: the bucket to 300 s and the warning 30 s before it fills (Dec 20, 2026, ferrite#681: 10 W QSOs still reached the limit).
  - TX-41: decision 73, Oct 7, 2026 (Extend TX stopped at 64 MHz); changed Oct 21, 2026 (decision 224): 18–64 MHz as stock. nicFW transmits wherever its own band plan allows, with its own power table.
  - TX-42: decision 76; Stock has no such guard; adopted from `tx-gotchas.md` item 9.
  - TX-43: decision 76. TX-43.2 changed Oct 16, 2026 (decision 190): Dry TX on sends too.
  - TX-48: decided Oct 16, 2026 (Alex), built Oct 16, 2026, decision 190. Neither stock nor nicFW has a dry key-up; Ferrite's `tx-dry` build had it at build time only. 0 8 8 became a list (Extend TX 0 8 8 4, Dry TX 0 8 8 5): the Transmit group had no free number; the terminal's `0 8 8` alone still names Extend TX.
  - TX-48.2: in every transmit build since 0.9.17 (Dec 20, 2026, Alex; decision 597, ferrite#644): the `tx` build, without the line commands since decision 347, had refused it with every line.
  - TX-48.1: decided Oct 19, 2026 (Alex: "only build the full power tx... since the full tx has a drymode"; decision 193).
  - TX-47.7: Dec 9, 2026 (Alex, decision 563, ferrite#72): with tail elimination off, stock's 400 ms hold at every unkey let a short tail through on the other side's receiver; 100 ms is held now.
  - TX-33, TX-44, TX-45: decision 122, from the transmit audit (`research/tx-vs-stock.md`, M5–M7). TX-45 copies stock; TX-33's safe state is Ferrite's (stock unkeys nothing at power off).

### Open points

- Cross-band split (RX on one BK4829, TX on the other, e.g. RX 446.000 TX 146.520): verify on the radio that the RF path, the relay and the PA switch to the TX chip at key-up and back after (hwtest). Until then the UI and the TX checks treat it like any split.

---

