"""Isolated internal unit tests for stem-splitter."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import compile_stem_mixdown, plan_separation
from internal.models import SeparationModel, SeparationRequest, StemMixChannel, StemName


def test_separation_plan() -> None:
    req = SeparationRequest(
        input_path="song.wav",
        duration_sec=180.0,
        model=SeparationModel.HTDEMUCS,
        stems=[StemName.VOCALS, StemName.GUITAR],
    )
    plan = plan_separation(req)
    assert StemName.VOCALS in plan.requested_stems
    assert StemName.GUITAR not in plan.requested_stems
    assert len(plan.warnings) == 1
    assert plan.output_files["vocals"] == "song_vocals.wav"


def test_mixdown_mute_solo() -> None:
    channels = [
        StemMixChannel(stem=StemName.VOCALS, gain_db=0.0, solo=True),
        StemMixChannel(stem=StemName.DRUMS, gain_db=-3.0, solo=False),
        StemMixChannel(stem=StemName.BASS, gain_db=0.0, muted=True, solo=True),
    ]
    mix = compile_stem_mixdown(channels)
    assert mix.active_stems == [StemName.VOCALS]
    assert "amix=inputs=1" in mix.ffmpeg_filter_complex


if __name__ == "__main__":
    test_separation_plan()
    test_mixdown_mute_solo()
    print("OK internal: stem-splitter")
