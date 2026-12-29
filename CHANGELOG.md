# Changelog

## Unreleased

**New**
- USB audio with ten channels at 44.1 kHz: the master on 1-2, stems on 3-10. *Stems mono*: drums, bass, guitar 1, guitar 2, lead, vocals, atmo, FX. *Stems L/R*: drums, bass, and in stereo guitars, lead with vocals, atmo with FX. The stems are off by default.
- A USB AUDIO page (GLO, third page): stereo (the default), Stems mono or Stems L/R; stems dry or with the global effects, level with MASTER or full.
- Hold PLAY to stop at once and go back to the start of the song.
- The mood screen can show the chord that plays and the next one, like "C → Em". Switch it on with *Mood chord* on SETUP 2.

**Changed**
- If a song was stopped partway, PLAY continues it when you release the button, not when you press it.
- A computer sees the FM-1 as a new audio device. Choose it again in your DAW.
- *Mood after* is on SETUP 2 now, and *Lights* moved to the third knob of SETUP.

## 1.0.1

Same firmware as 1.0. Only its internal package number changed: The Firmware Hub had already given the number of 1.0 to another firmware and showed 0.6-beta instead.

## 1.0

Your album, styles and settings carry over. Songs you already stored sound the same as before.

**New**
- Song back: on the album page, OCT- brings back the previous song, up to eight songs. OCT+ goes forward again.
- A stored song now brings back its key, scale, progression, Chaos, Lead and Fills.
- The album selects the first free slot. A slot in use asks before it is replaced.
- After switching on, the first song stays the same, then every session brings new songs.
- Battery level on SETUP 2, a warning when it is low.
- Turning a knob shows the Frenzy level, or when the value takes effect.

**Changed**
- HOME changes the page when you let go, so HOME + SELECT sets the tempo without leaving the page.
- Fill, Bell and Pick slide play once when tapped. Hold them to keep them on.
- PLAY after a stop starts on the downbeat, with kick and crash.
- In new songs, automatic effects start on the downbeat.
- Turning PRESETS or ALGORITHM forward and back keeps the song that is playing.
- After Sleep has faded out, the screen and the lights go dark.

**Fixed**
- A second SAVE after a failed one stored the next song instead of the first.
- LOOP stayed on in a new song, so its intro never ended.
- Hold with grid 32nd picked twice as fast.
- A held effect could stay on after letting go.
- The chord display could show the wrong chord.
- Cymbals played with Frenzy at 0.
- Force min changed the chord names but not the guitars.
- Turning Sleep off during the fade left the music quiet.
- Holding SEL did not reset the ROOM page.
- The device could start in update mode after two installs without switching off.
- The install page stopped on Linux and ChromeOS.
