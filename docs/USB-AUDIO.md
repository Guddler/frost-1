# USB audio: the master and the stems

Connected to a computer, FROST-1 is a class-compliant USB audio input with ten channels at 44.1 kHz, 16 bit. No driver is needed. By default only the stereo master is sent. *Channels* on the USB AUDIO page switches on the stems, in one of two layouts. Channels 1 and 2 are always the master, as you hear it on the device.

## Stems L/R: two mono and three stereo stems

Each part keeps its place in the stereo image. Nothing needs to be panned in the DAW.

| Channels | Content | Track in the DAW |
|---|---|---|
| 3 | Drums | mono |
| 4 | Bass | mono |
| 5-6 | Guitar 1 left, guitar 2 right | stereo |
| 7-8 | Lead (in Nightwatch also the lead bell) and vocals | stereo |
| 9-10 | Atmo and FX: synth pad, wind, choir, bell. With *Wet* also the reverb of all parts | stereo |

Only the crash loses its place: it is slightly left in the master and in the centre here.

## Stems mono: eight mono stems

Every part has its own channel. The stereo width of vocals, choir and reverb is lost.

| Channel | Content | In the master |
|---|---|---|
| 3 | Drums | centre, crash slightly left |
| 4 | Bass | centre |
| 5 | Guitar 1 | hard left |
| 6 | Guitar 2 | hard right |
| 7 | Lead (in Nightwatch also the lead bell) | slightly right |
| 8 | Vocals (whisper) | stereo |
| 9 | Atmo: synth pad, wind, the choir of the style | pad slightly left, wind slightly right, choir stereo |
| 10 | FX: bell, Monk choir. With *Wet* also the reverb of all parts | bell slightly left, choir and reverb stereo |

These are the eight channels of the mixer (SEL), in the same order.

## Levels

In both layouts each part comes after its own level and sound. A part at level 0 is silent. The stems are 6 dB quieter than the master, which leaves room for loud parts. If LEAD and vocals are both near 100, channels 7-8 of *Stems L/R* can just reach full scale when dry: turn one down a little.

## Record in a DAW

1. On the USB AUDIO page (press GLO three times), set *Channels* to **Stems L/R** or **Stems mono**.
2. Connect the FM-1 by USB and choose **FROST-1** as the audio input device. Set the project to 44.1 kHz.
3. Make a stereo track for inputs 1-2, and tracks for the stems as in the table of the layout. For *Stems L/R* these are mono tracks for 3 and 4, and stereo tracks for 5-6, 7-8 and 9-10.
4. With *Stems mono*, pan guitar 1 hard left and guitar 2 hard right. Turn the stem tracks up by 6 dB to match the master.
5. Arm the tracks, start the recording, then press PLAY on the FM-1.

## The USB AUDIO page

Press GLO three times, or turn SELECT to the page after SETUP 2. Bold is the default. SAVE keeps the settings.

| Knob | Setting | Effect |
|---|---|---|
| K1 Channels | **Stereo** | Only the master on 1 and 2. Channels 3 to 10 stay silent and cost no CPU. The computer still sees ten channels |
| | Stems mono | Master and eight mono stems |
| | Stems L/R | Master, two mono and three stereo stems |
| K2 Stem FX | **Dry** | Stems before the effects that all parts share |
| | Wet | Stems through those effects |
| K3 Level | **MASTER** | The recording follows the MASTER knob |
| | Full | The recording is always at full level, MASTER only turns the speaker and headphones |

*Out level* on SETUP 2 also applies to the recording.

The *Computer* line shows the USB connection:

- **Not connected:** no computer.
- **Connected:** a computer is there, but no app has the FM-1 as its active input.
- **Streaming:** a DAW or another recording app has the FM-1 as its active input. It does not mean that a recording is running: most DAWs keep the input open all the time, and the FM-1 cannot tell the difference.

## Dry and Wet

**Dry** stems leave out the reverb, KVLT, Basement, Reverse and the limiter. Use them to mix the song yourself.

**Wet** stems go through KVLT, Basement and Reverse one by one and follow the gain of the master's limiter. FROST-1 has one reverb for all parts, so the reverb is on channel 10 (*Stems L/R*: 9-10) and not on each stem. Added together, the wet stems of *Stems L/R* come very close to the master. With KVLT above 50 or Basement they differ more, because distorting each part alone is not the same as distorting the mix.

Neither contains the bass treatment for the built-in speaker. The master does while the speaker is in use, so plug in headphones or set *Speaker* to Off for a full-range master.

## CPU

With *Channels* on Stems mono or Stems L/R, stems are calculated whenever the page shows *Streaming*, also when the DAW is not recording. Wet needs more than Dry, most of all with KVLT above 50 and Basement. If SETUP shows dropouts, choose Dry or Stereo.
