## 31. Display, themes and the look

### What it's for

How every screen looks: frame, fonts, colours, backlight and LEDs. Looks may change; what a key does never does.

### Using it

| To | Go to |
| --- | --- |
| Change theme: dark, daylight (high contrast for sun), night red, cyberpunk, colour | MENU 0 7 1 1 |
| Pick the colour theme's colour | MENU 0 7 1 2 |
| Change home layout (chapter 6) | MENU 0 7 2 |
| S-meter style, power-on message, boot screen | MENU 0 7 3 |
| Set backlight timeout, brightness, light on transmit, what wakes the screen, the keypad light, dim instead of dark | MENU 0 7 4 |
| Set the LEDs (and the battery heartbeat) | MENU 0 7 6 |

### Screens

| | | |
| --- | --- | --- |
| ![Home, daylight](img/screens/HomeADay.png) | ![Quick settings, daylight](img/screens/MenuQuickDay.png) | ![Transmit, daylight](img/screens/TransmitDay.png) |
| Home, daylight | Quick settings, daylight | Transmit, daylight |
| ![Home, night red](img/screens/HomeNight.png) | ![Transmit, night red](img/screens/TransmitNight.png) | ![Scope, night red](img/screens/ScopeNight.png) |
| Home, night red | Transmit, night red | Scope, night red |
| ![Home, cyberpunk](img/screens/HomeCyber.png) | | |
| Home, cyberpunk | | |

### Settings

| Menu | Setting | Values | Default |
| --- | --- | --- | --- |
| 0 7 1 1 | Theme | Dark, daylight, night red, cyberpunk, colour | Dark |
| 0 7 1 2 | Colour | The colour theme's colour: Phosphor, Amber, Aurora, Ice, Plasma, Neon, Xenon, Sodium, Radium, Ultraviolet | Phosphor |
| 0 7 2 | Layout | Watch, single + scope, watch + activity | Watch |
| 0 7 3 1 | S-meter | Bars, dBm | Bars |
| 0 7 3 2 | Power-on text | Off, callsign, 16-character text | Callsign |
| 0 7 3 3 | Boot screen | Logo, owner card, picture (BOOT-20) | Logo |
| 0 7 3 4 | Picture time | 2.5 s, 5 s, 10 s (BOOT-20.3) | 2.5 s |
| 0 7 3 5 | Airband 8.33 | ICAO name, frequency (VFO-18.3) | ICAO name |
| 0 7 4 1 | Backlight timeout | 5, 10, 15, 30 s; 1, 2, 5, 10 min; always on | 1 min |
| 0 7 4 2 | Brightness | 1–10; night red keeps its own level | 7 (night red 3) |
| 0 7 4 3 | Backlight on transmit | Off, on | On |
| 0 7 4 4 | Wake on | Keys; keys and RX; keys, RX and TX | Keys and RX |
| 0 7 4 5 | Key light | Off, with the screen, on key press, always | With the screen |
| 0 7 4 6 | Dim | Off, on (DISP-15.8) | Off |
| 0 7 4 7 | Dark after | Never, 1, 5, 15, 30 min, 1 h (with Dim on, DISP-15.9) | Never |
| 0 7 6 | LEDs | Off; RX and TX; RX, TX, heartbeat (DISP-21) | RX, TX, heartbeat |

> **Spec: frame**
>
> - **DISP-1** Portrait 240 × 320, always (MADCTL 0xC0); never drawn or described as 320 × 240.
> - **DISP-2** Every screen: status bar rows 0–19, content 20–299, hint bar 300–319; 4 px grid, 8 px side margins.
> - **DISP-3** The hint bar says what \*, # and MENU do on this screen.
> - **DISP-4** Redraw only changed rectangles, through a 240 × 40 strip buffer and ST7789 window writes.
> - **DISP-5** Waterfalls use the panel's hardware scroll: one new 240 px row per line, no history in MCU RAM.

> **Spec: look**
>
> - **DISP-6** Text: JetBrains Mono, regular and bold, 12 and 15 px; the menus' rows (MENU 0) at 14 px regular in 25 px rows, every name and value whole (decision 372). Frequency digits: Ferrite Mono Tight, 46 px (active slot) and 26 px (watched), one digit width so frequencies never shift. Barlow Semi Condensed only for the FERRITE wordmark.
> - **DISP-7** Fonts are 4-bit anti-aliased, compiled into MCU flash, English only; nothing depends on stock's font data.
> - **DISP-8** No text under 12 px; text contrast at least 4.5:1 in dark, daylight, cyberpunk and colour (in each of its colours). Night red draws all text at full red on black (DISP-18); dark adaptation comes first.
>     - **DISP-8.1** The contrast is each text's as drawn, against the ground it is drawn on (the screen, a card, the selected row, a toast, a screen's own tint), in the colours the theme shows, not only the palette's pairs. Greyed text (a setting that doesn't apply, a pass too low to work) is an inactive control, outside the 4.5:1, but keeps 2:1, where grey stops reading as text; icons and symbols keep 3:1 (WCAG 2's graphical objects). The host tests draw every screen state they reach in every theme and check every text and icon (decision 614); a colour that isn't a token needs a reason to stay (DISP-9). In the colour theme the darker colours draw secondary text, warnings, the accent and slot C's letter (and greyed text) brighter to keep this on the selected row and on toasts as well as on black; daylight's warning amber is #875A00 and its receive green #0D7327 (4.5:1 on the RM-08's selected row too).
> - **DISP-9** Colours come only from named tokens: background, surface, text, secondary text, accent, receive, transmit, warning, info, slot A, B, C. A theme is one token table; views never use literal RGB.
> - **DISP-10** Colour never carries meaning alone: transmit is red and says TX; every colour state also has a shape.
> - **DISP-11** Colour by exception: amber needs attention, red is critical.
> - **DISP-12** Icons fit a 16 × 16 px box, one colour, drawn from their state's token.
> - **DISP-13** No decorative animation; only live values move (meters, scan position, clock).
> - **DISP-14** Theme and layout never change a key's meaning.
> - **DISP-18** Themes (0 7 1 1: dark, daylight, night red, cyberpunk, colour) change colours where they enter the drawing primitives (fill, text, masks), once per call. Dark is the token table as drawn; daylight swaps each token for the daylight boards' colour (a colour that isn't a token, such as the scope's waterfall, stays as drawn); cyberpunk swaps each for the owner's cyberpunk palette (ground #0A0414, surface #120826, lines #3A2466, text #F2E9FF, secondary #B9A6D9, dim #6C5A8E; cyan #00F0FF for the accent, slot A, the active card's frequency, key names and the clock; magenta #FF2BD6 for receive, the meter, slot B, warnings and the status and hint bars' rules; yellow #FFE600 for slot C and the battery; colour only, no glows, the corners as in the other themes). Night red is red or black only: grounds, surfaces, card backgrounds and dim fills black; text, digits, lines, outlines and meters full red; a filled highlight (a selected row, the active slot's letter badge, a tag such as RX) solid red with black text on it; the active card marked by a 2 px outline; an empty meter segment or a bar's track a red outline, black inside. No dim red anywhere except the scope's spectrum and waterfall gradient, which keeps red levels at each colour's own brightness. Text is blended from the themed colours. A change redraws the whole screen at once, the boot screen and owner card included; the VT100 terminal is unaffected. The quick menu's PTT B switches to night red and back to the theme in use before it (HOME-17).
>     - **DISP-18.1** In Night Red, compose's focused field and its lists (quick messages, the address book) have no filled ground: red text on black, and the selected row the one red bar. Night Red turns the focus fill solid red, which hid the selection (ferrite#119). Other themes keep their fill.
>     - **DISP-18.2** Colour (0 7 1 1's fifth theme) is one colour on black, like a monochrome terminal, in the colour picked at 0 7 1 2: Phosphor (a green-screen terminal's #00FF00), Amber (#FFB000), Aurora (#00FFD0), Ice (#00A0FF), Plasma (#B850FF), Neon (#FF00A0), Xenon (white), Sodium (#FF8400), Radium (#C8FF00) or Ultraviolet (#FF68FF, a blacklight's magenta, Dec 2, 2026, Alex: as deep as DISP-8 allows, #FF00FF fails); Sodium and Radium added Dec 1, 2026 (Alex), at the list's end so no saved choice moves, and the others renamed from Terminal, Teal, Purple, Pink and White (the setting keeps the position, not the name); red is left to night red. Every token is that colour at a level of its own: text, receive and transmit at full; the accent and the slot letters a step or two down; secondary text mid; lines dim; the ground and the cards black. A colour that isn't a token (the scope's spectrum and waterfall) is the colour at its own brightness. Text on a bright fill (the transmit banner, a filled tag) is black, like inverse video. As in night red, hue carries no meaning (DISP-10 gives every state a shape and a word). Text, secondary text and the state colours keep 4.5:1 on black in every colour (DISP-8): Ice, Purple and Pink draw secondary text brighter to stay above it. Picking a colour doesn't change the theme. MENU 0 7 1 is a list of the two; the terminal's `0 7 1` alone still names the theme (`get 0 7 1`, `set 0 7 1 Dark`), so older dumps and scripts keep working. The colour is stored at the settings record's end: a record from before it reads Terminal and keeps every other setting.
>     - **DISP-18.3** On the radio's menu, 0 7 1 2 (Colour) is greyed unless the theme is Colour: "Colour theme only", and the knob doesn't change it (MENU-14). The terminal, its dumps and Console still set and save it, so a dump made in another theme keeps the colour picked (Alex, Dec 1, 2026: an editable colour that does nothing in the other themes was confusing).
> - **DISP-19** Corners suit a pixel screen: 1 px on slot badges, chips, tags and small keys; 2 px on fields and medium boxes; 3 px on cards and full-width boxes. Only dots, pills, rings and icons are fully round (the radii were halved, as 3–6 px looked soft at 240 x 320).
> - **DISP-20** Text in a box is centred on its drawn pixels, not its advance widths (the fonts store whole cells). A box holding one line of 9 px capitals has an odd height (13, 15, 17, 23, 25, 33 px) so they sit evenly; slot badges are 13 x 13. `cargo sim` renders checked by measuring every outlined box.

> **Spec: backlight and LEDs**
>
> - **DISP-15** When the backlight goes off, and what wakes it.
>     - **DISP-15.1** Backlight goes off after the timeout (never with "always on"). Keys and the knob always wake it and start the timeout again. A key or knob step on the radio that wakes it does nothing else; one from the link (LINK-19) wakes it and acts (decision 162). The timeout (0 7 4 1) defaults to 1 min (decided Oct 12, 2026: 15 s felt short on the radio).
>     - **DISP-15.2** A key press wakes it either way, PTT included, and a remote PTT (`KEY`, LINK-20.1) is a PTT press: it lights a dark screen whatever 0 7 4 4 says (decision 175).
>     - **DISP-15.3** A slot receiving wakes it and holds it lit while it lasts with "keys and RX" (the default) or "keys, RX and TX" (0 7 4 4), not with "keys".
>     - **DISP-15.4** A transmission wakes it and holds it lit while it lasts only with "keys, RX and TX".
>     - **DISP-15.5** Broadcast FM isn't receiving here: it never wakes the screen or lights the LED.
>     - **DISP-15.6** Auto power off counts receiving and transmitting whatever 0 7 4 4 says.
>     - **DISP-15.7** The APRS slot receiving (APRS mode's C, and a slot deferring to it, APRS-21.2) never wakes the screen or holds it lit, whatever 0 7 4 4 says: on a busy APRS channel packets come every few seconds and would keep the backlight on (decision 255). A message to us (APRS-6) wakes it as receive would, with "keys and RX" or "keys, RX and TX". Auto power off still counts it (DISP-15.6); the receive LED is unchanged.
>     - **DISP-15.8** Dim (0 7 4 6, off by default): when the backlight timeout runs out the screen dims to brightness level 1's duty (4.5 %, DISP-16) instead of going dark. It stays drawn and the panel stays awake; the keypad light goes out as it does with a dark screen, and the LED heartbeat (DISP-21) flashes as it does while dark, so a dimmed radio still shows it's on (decision 603, ferrite#567; until 0.9.17 it waited for dark). Whatever wakes a dark screen (DISP-15.1 to DISP-15.4) brings back full brightness, and a key or knob step that does it only wakes, as from dark. Dimmed holds the MCU's fast clock no more than dark does (PWR-26.1). Off: the timeout darkens the screen as before. (Decision 560, ferrite#346.)
>     - **DISP-15.9** Dark after (0 7 4 7, with Dim on; greyed otherwise): how long the screen stays dimmed before it goes dark, counted from the dim: never (the default), 1, 5, 15 or 30 minutes, or 1 hour. A wake from dark is as DISP-15.1. (Decision 560.) On the RM-08 both are greyed ("full only") and do nothing: its light is only on or off (DISP-16), so the screen goes dark when the backlight timeout runs out.
>     - **DISP-15.10** A slot with a receive tone (CTCSS or DCS) whose squelch opens for a carrier without that tone (another station sharing the frequency) wakes the screen and holds it lit as DISP-15.3 says only the first few times: until at least 3 such signals have been heard and a minute has passed since the first ended. After that such a signal doesn't wake the screen or hold it lit; the slot still shows it heard (its card, the receive LED, auto power off as DISP-15.6). The right tone always wakes it, once the radio hears it (a fraction of a second into the signal). The count is the slot's own and starts afresh when the slot's frequency or receive tone changes, when its tone is heard, and after 30 minutes with no signal on it. A slot without a receive tone, and keys, behave as before. (ferrite#902.)
> - **DISP-16** Brightness 1–10 (0 7 4 2).
>     - **DISP-16.1** Brightness 1–10 (0 7 4 2, default 7) dims the backlight, and the keypad light with it (DISP-22), by PWM (DISP-23): the steps on a geometric curve (each about 1.41 times the last): 4.5, 6.5, 9, 12.5, 18, 25, 35.5, 50, 71 and 100 % duty. Dark is 0.
>     - **DISP-16.2** 10 is full on, 1 the dimmest still readable indoors, and the steps look even.
>     - **DISP-16.3** On home, the quick menu's knob changes the same level (HOME-17).
> - **DISP-17** The LEDs show transmit and receive, per 0 7 6.
>     - **DISP-17.1** Red LED while transmitting.
>     - **DISP-17.2** Green while receiving.
>     - **DISP-17.3** Per 0 7 6: with it Off, neither lights.
> - **DISP-21** Heartbeat (0 7 6's third value, the default): while the screen is dark or dimmed (DISP-15.8), the LEDs flash in the battery's colour (SBAR-9.1's: green above 80 %, yellow down to 31 %, red at 30 % and below or at the low warning): one short flash every 5 s; while a message to you or an alert is unread (INBOX-3.1), red, green, red instead, one after another, every 2 s (DISP-21.1). Yellow assumes the two LEDs blend (bench).
>     - **DISP-21.1** The unread pattern lights one LED at a time: red, green, red, 120 ms each with 120 ms between (red and green together read as a dim blur, not yellow: Alex, Oct 22, 2026).
>     - **DISP-21.2** A heartbeat flash lasts 120 ms, full on (the LEDs have no dimming): 80 ms looked dim (Alex, Oct 22, 2026).
> - **DISP-30** Link transfers (decisions 332, 537): while a link client (Console or Pocket) reads or writes records over the cable or Bluetooth (channels, zones, range presets and their skips, settings, the quick messages, waypoints and DTMF memories, APRS heard and messages, the event log, the way back to stock: `READ`, `WRITE`, `DELETE`, `BEGIN`, `USED`, `READ_MANY`, `WRITE_MANY`, `LOG_READ`, `HEARD`, `MSGS`, `STOCK_RESTORE`, and a `STREAM` of any of them), the LEDs don't change: a transfer counts as one until 1 s after the last such frame (for the update's busy note, UPD-16.1), but lights nothing. Only the way back to stock, on its own screen, flashes the green LED, 120 ms on and 120 ms off, until 1 s after the last frame; with 0 7 6 Off nothing lights (DISP-17.3). The screen readback and Live View (`UI`, a `STREAM` of it), keys, commands, events and audio don't count, nor a request refused for want of `AUTH` (LINK-30). A firmware update is the bootloader's own (UPD) and unchanged.
> - **DISP-31** The screen always shows what drawing the same state from scratch would: drawing only what changed never leaves anything stale (a value not updated, a line erased, an old layout or row left behind). Allowed only while a region waits on purpose: the knob turning (HOME-13), home under a shortcut's popup (HOME-8) or the quick menu (HOME-17); the band scope's waterfall rows hold earlier sweeps, which a fresh drawing can't have, so they are left out (SCOPE-6.2, decision 533). Checked in the simulator on every frame of every screen and of seeded random walks. Decision 423.
>     - **DISP-31.1** A table never draws into the hint bar: when its rows would end past it, rows that wrap onto two lines go on one (cut to fit) from the last one up until it fits, and a row that still doesn't fit isn't drawn. The hints aren't drawn again when the next page is shorter, so anything that crossed into them stayed (APRS station pages, ferrite#575). Test: `no_station_reaches_the_hint_bar`.
> - **DISP-22** The keypad light (PB3) has its own setting, 0 7 4 5: off, with the screen (lit while the screen is), on key press (5 s after any key or knob step, the one that wakes the screen too, while the screen is lit), or always. Lit, it shines at the screen's brightness: the same duty as the screen's current level (night red's in night red), also while the screen is dark ("always"), so one level dims both (DISP-16, DISP-23). Off is duty 0.
>     - **DISP-22.1** The keypad light runs on the screen's curve scaled to a 50 % top: half the screen's duty at every level (2.25 % at 1, 25 % at 7, 50 % at 10), to save power (Alex, Oct 22, 2026; a launch default to review).
>     - **DISP-22.2** The keypad light is off while the radio transmits, any key-up (PTT, VOX, a beacon, KISS), whatever 0 7 4 5 says and with the screen held lit (0 7 4 3); it comes back at the unkey. Its 2 kHz PWM got into the transmitted audio, about 70 Hz deviation at full brightness (black, Nov 29, 2026; decision 507).
> - **DISP-24** A list or table with more rows than fit shows a scroll cue at its right edge: a 3 px track (LINE) beside the rows, x 236–238 right of the values, and a thumb (SUB) sized to the page and placed at the first shown row's share, at least 12 px, with 1 px corners (DISP-19). It shows only while there are rows above or below the page, on every scrolling table (the Status page, settings lists) and list (channels, zones, APRS heard and messages, the event log, waypoints, range presets and skips, Recent, quick messages).
> - **DISP-23** Brightness is PWM (DISP-23.1: the screen's at about 31.7 kHz, dithered, the keypad light's at 2 kHz; above flicker, not heard), the screen's and the keypad light's from one level table. The screen's is on PC6 from TMR8 channel 1, PC6's own timer function (no remap). The keypad light's is on PB3 from TMR2 channel 2, PB3's only timer function, on TMR2's partial remap (IOMUX_REMAP TMR2_MUX = 01, written with JTAG kept off); only channel 2's output is enabled, so PA15 (TMR2 channel 1 on that remap) stays the GPIO output it is. The audio capture's ADC trigger is therefore TMR4 channel 4 (ADC1 OCTESEL = 0101), not stock's TMR2 channel 2; its pin PB9 stays the Bluetooth power GPIO. Ferrite's TMR3 is the Embassy time driver. Night red has its own level: 0 7 4 2 sets the level of the theme in use, so night red's (default 3) is kept apart from the others' (default 7).
>     - **DISP-23.1** The two lights' PWM differ (decision 472). The keypad light's runs at 2 kHz (TMR2's period 60000 at 120 MHz, 12000 at 24; decision 427): its 25 kHz edges on the line to the keyboard board were heard as noise on 2 m in crossband repeat (ferrite#74: 146.075 MHz, a multiple of 25 kHz; gone with the key light off). A twelfth of the edges: about 11 dB less noise in any channel. The pins are already at the AT32's weakest drive (IOMC 11, normal), so no slower edge can be picked in firmware. 2 kHz is above the flicker guidance (IEEE 1789: 1.25 kHz at full modulation), and no keypad frequency from 25 kHz down to 500 Hz was heard in the audio (black, Nov 22, 2026). The screen's light runs above the audio band instead: at 2 kHz some radios heard a 4 kHz tone (its second harmonic) in the receive audio that followed the screen's brightness, the light's supply ripple reaching the audio amplifier (a BJ9000 variant, 0.9.6 and 0.9.7; quiet at 25 kHz in 0.9.5). Its frequency is 120 MHz / 3787, about 31.69 kHz (24 MHz / 757 in Low Power Mode, about 31.70 kHz): an odd period (3787 = 7 x 541, 757 prime, neither sharing a factor with 2, 3 or 5), so no harmonic lands exactly on a 5, 6.25, 8.33, 12.5 or 25 kHz channel or a 9 or 10 kHz broadcast channel (other than the timer clock's own multiples, there whatever the PWM), and no multiple of it up to the 24th comes within 1 % of a grid step (no family of harmonics creeping across the channels). Each period is dithered by up to ±1 %, in turn from a fixed shuffled table of 32 (one turn about 1 ms, the mean the nominal period): DMA2 channel 1 writes TMR8's buffered period register at every overflow (TMR8_UP's fixed request), no CPU; the compare stays put, so each period's duty moves with it (±1 %, unseen). The n-th harmonic is spread over ±n % of its frequency instead of sitting still where it could open squelch: about ±1.5 MHz on 2 m (146 MHz), ±4.4 MHz on 70 cm (446 MHz). At full brightness (and dark) the light is plain on (off), as in stock: the compare beyond the period, no edges at all, the dither stopped and DMA2 unclocked unless the playback uses it. Stock dims neither light (plain outputs switched together). Not yet confirmed on a radio that had the tone.
> - **DISP-26** Backlight on transmit (0 7 4 3, default on): on, a lit screen stays lit for the whole transmission, however long, and the timeout starts again at unkey; off, the backlight and a keypad light following it are dark while keyed and come back at unkey, the timeout where it was. Whether a transmission lights a dark screen is 0 7 4 4's (DISP-15).
> - **DISP-27** While the screen is dark (the backlight's timeout, or dark while keyed, DISP-26) the panel sleeps: display off, then the ST7789's sleep in, and nothing is drawn. Waking, it leaves sleep, waits the panel's 120 ms, turns the display on and redraws the whole screen before the backlight comes back; sleep in and sleep out are at least 120 ms apart. Measured Oct 21, 2026: the panel costs about 7 mA awake (power bench, `docs/dev/power.html`).
> - **DISP-25** No blank-then-draw on live updates: a region that changes while its screen stays up (a frequency, a meter, a list row, a card, a box) goes from its old picture to its new one with no background or partial layer shown between. Each part redraws in place over what it covers, or the region is drawn off the screen in bands a few rows tall and each band sent once. Only a change of screen, page or theme (DISP-18) paints the whole area afresh (with no clear first, DISP-29). Every live update also keeps to its screen's budget of pixels written.
> - **DISP-28** A step through a list repaints only the rows that changed (two, unless it scrolls) and its position line, and reads what the list shows only when the step or the data changed: compose's address book and quick messages as the channel list (until Oct 22, 2026 they rebuilt from flash and repainted their whole box on every step: "slower then grandma at the buffer line", Alex).
> - **DISP-29** Drawing does each piece of work once (decision 267): (1) a region drawn off the screen in bands (DISP-25) runs its drawing once, recorded (fills, rounded boxes, text, masks and the regions inside it, with their arguments), and each band replays the recording; a drawing too big to record runs once per band as before. (2) A new screen (one opened, a page or theme change, the panel woken, DISP-27) isn't cleared first: its drawing is recorded, the background goes only where nothing opaque of it paints, then the drawing goes over it, regions inside it in bands, so each pixel of the content area is written once (twice only under outlines and rounded corners); the few screens too big to record clear first as before. (3) A frame where nothing on the screen changed sends nothing to the panel. (4) After ABC the new large card is drawn first, then the others top to bottom. The pictures are the ones clearing first and drawing per band give; a bench build's `lcd paint old` (TERM-40) brings that way back to compare by eye.
> - **DISP-32** The panel keeps its look however long the radio runs (issue #182: after hours with the APRS tracker on, every colour showed inverted until a restart). (1) Its chip select is low only while a command, its data or a run of pixels is being sent and high between them, as stock's (which raises it after every byte): a deselected panel ignores glitches on its bus. (2) Its mode registers, the ones that decide how drawn pixels look (16-bit colour, orientation, inversion on), are sent again each time it wakes (DISP-27), before the display goes on, and every 10 s while it is awake: six bytes, a few microseconds, nothing on the screen changes when they already hold. A panel that lost one shows right again within 10 s or at the next wake. The board can't read the panel back (its bus is write-only), so the setting is sent blind.
>     - **DISP-32.1** The 10 s resend also sends sleep out first (then the panel's 5 ms wait) and display on last: a panel that reset itself (a brown-out or an upset on its flex) comes back asleep with its display off, which shows black until a power cycle; within 10 s it shows again. Both change nothing on a panel that is awake. What it showed before its reset comes back with the next redraws, all of it at the next wake (decision 520).
>     - **DISP-32.2** The panel's write strobe has room for slower panels: each byte's write low for 14 cycles and high for 24 at 120 MHz (as long above it), each after a read-back, about 0.44 µs a byte (0.24 at 10 and 8; 6 and 4 left grey specks on our radios, Oct 12, 2026). Two users' radios (a Radtel and a Radioddity) showed striped noise in redrawn areas at 10 and 8 (decision 520); a radio with its display flex extended by 20 cm needed the high time longer than 12 (decision 548). A full-screen redraw (153,600 bytes) spends about 68 ms on the bus, about 15 ms more than at 12.
>     - **DISP-32.3** Each byte goes out in stock's order: the write strobe goes low, then the byte goes on the data lines while it is held low, then the strobe rises (the panel latches on the rise). Never the data and the strobe's edge in one write: eight data lines switching on the strobe's own edge can look like a stray extra strobe to some panels, a byte written twice and all after it shifted, which shows as noise in redrawn areas and fills in the wrong place (three users' radios on 0.9.9, decision 529; stock's timing in `analysis/lcd_stock.md`). The strobe stays low 14 cycles at 120 MHz, the byte set 5 cycles in, and high 12.

### Under the hood


### Status

Dark theme, fonts and logo approved (0a, 0b); daylight boards drawn, awaiting approval (0c). Daylight and night red are built and switch live in both simulators (Oct 4, 2026); 7a finishes them on real glass. Display and backlight in 1c. Not built yet: DISP-5's hardware scroll for waterfalls (software scroll today; the scope's Status). Done when every DISP rule passes in the simulator and on real glass.


### Settled details

- A key press that wakes a dark screen only wakes it; PTT and the volume knob act at once (decided Oct 6, 2026; PTT is refused only by the key lock's "All", KEY-14.3). A remote key from the link wakes it and acts (decision 162, Oct 14, 2026).
- LEDs: red while transmitting, green while a slot receives, green flashing fast during the way back to stock (DISP-30). While the screen is dark a heartbeat flashes in the battery's colour (green above 80 %, yellow down to 31 %, red at 30 % and below): one short flash every 5 s, or red, green, red every 2 s while a message or alert is unread. A setting turns the heartbeat off (decided Oct 6, 2026; 0 7 6, DISP-21); yellow assumes the two LEDs blend (bench).
- Rule history and comparisons with stock and nicFW (kept here so the rules state behaviour only):
  - DISP-18: decided Oct 4, 2026. Changed Oct 13, 2026 (decision 109): night red on the quick menu's PTT B. Changed Oct 15, 2026 (user, decision 186): night red strict, red or black only (it turned every colour into red at its own brightness, so surfaces and cards were dark-red fills), as the owner's strict mock-up. Changed Oct 15, 2026 (user, decision 188): the cyberpunk theme.
  - DISP-18.2: decided Dec 1, 2026 (decision 527): proposed and implemented by whoschandler (ferrite#381).
  - DISP-8: changed Oct 15, 2026 (decisions 186, 188): night red's secondary text is full red too; cyberpunk meets 4.5:1. Changed Dec 1, 2026 (decision 527): the colour theme in each of its colours meets it too. DISP-8.1 added Dec 22, 2026 (decision 614): measured as drawn on every screen, every theme; greyed text 2:1, icons 3:1.
  - DISP-15.10: Dec 28, 2026 (ferrite#902): on a shared frequency the other users' signals lit the screen all day though the channel stayed silent. The numbers (3 signals and a minute, 30 minutes) are first choices.
  - DISP-15.8, DISP-15.9: decided Dec 9, 2026 (decision 560, ferrite#346): a user keeps the screen on to see the channels and dims it to save power. Neither stock nor nicFW dims on a timeout.
  - DISP-15.8: changed Dec 20, 2026 (decision 603, ferrite#567 by DK1DA): the heartbeat flashes while dimmed too.
  - DISP-19: decided Oct 6, 2026.
  - DISP-20: decided Oct 6, 2026.
  - DISP-21: decided Oct 6, 2026.
  - DISP-22: decided Oct 6, 2026.
  - DISP-24: decided Oct 8, 2026, decision 91.
  - DISP-23: decision 76. Changed Oct 12, 2026: TMR8 channel 1 instead of TMR3 (Ferrite's time driver), 25 kHz; night red's own level is 0 7 4 2 while night red is on (no separate item).
  - DISP-23.1: both lights at 2 kHz Nov 22, 2026 (decision 427); the screen's moved to 31.7 kHz, dithered, Nov 26, 2026 (decision 472).
  - DISP-15.2: the remote PTT spelled out Oct 15, 2026 (decision 175): a bench test took a remote key-up for a transmission no key started (DISP-15.4).
  - DISP-15, DISP-16, DISP-22, DISP-26: built Oct 12, 2026 (brightness, wake screen on, backlight on transmit; "on key press" now lights for the waking key too). The shown values of 0 7 4 4 and 0 7 6 shortened to fit the menu and the terminal's `set` (RX, TX).
  - DISP-16, DISP-22, DISP-23: changed Oct 12, 2026, after the first radio test: level 1 was too dark, so the old level 2 (4.5 %) is the new floor and levels 2–10 follow a geometric curve (was 2, 4.5, 8, 12.5, 18, 26, 36, 50, 70, 100 %); the keypad light, on/off until then, is dimmed with the screen by PWM on PB3 (TMR2 channel 2, partial remap), and the audio capture's trigger moved from TMR2 channel 2 to TMR4 channel 4 to free TMR2.
  - DISP-16: changed Oct 12, 2026 (user, decision 108): hold 0 + knob on home stepped it too (HOME-16). Changed Oct 13, 2026 (decision 109): the quick menu's knob instead (HOME-17).
  - DISP-30: decided Oct 31, 2026, decision 332 (Alex: a transfer should be visibly running); Dec 3, 2026, decision 537: transfers light nothing (Pocket's catch-up at power-on looked like a fault), the way back to stock still flashes.
  - DISP-31: Nov 19, 2026, decision 423.
  - DISP-32: Nov 25, 2026, decision 473 (issue #182). DISP-32.1: Dec 1, 2026, decision 520 (a user's screen black until a power cycle, twice, on 0.9.8). DISP-32.3: Dec 2, 2026, decision 529. DISP-32.2's high time 24: Dec 6, 2026, decision 548.
  - DISP-29: decided Oct 23, 2026, decision 267: black's cable log had a ABC redraw at 187 ms (131 KB, about 40 ms of it the bus: the rest the card drawing, run once per 8-row band from the slow flash) and every screen open at 263-281 KB for a 153 KB screen (a clear, then the content over it).
  - DISP-25: decided Oct 12, 2026: blanking a region before drawing it flickered on the radio's slow display bus (the scope, home's cards). Changed Oct 13, 2026 (decision 109): a theme change counts as a new page (the quick menu changes it on home).

### Open points

- The token values live in `ferrite-ui` (`gfx.rs` for dark, `theme.rs` for daylight); daylight still needs approval on real glass.

---

