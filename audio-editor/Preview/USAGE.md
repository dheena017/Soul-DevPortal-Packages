# `@workspace/audio-editor` — Script Usage

Waveform editing, Pedalboard DSP effects, and SoundFile I/O.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_audio_editor.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_audio_editor.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_audio_editor.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_audio_editor.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "source_duration_sec": 5.0,
  "dsp_chain": []
}
```
