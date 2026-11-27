"""Isolated internal unit tests for motion-2d."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import evaluate_bezier, interpolate_property, sample_timeline, validate_lottie_payload
from internal.models import AnimatedProperty, Keyframe, MotionLayer


def test_bezier_and_interpolation() -> None:
    mid = evaluate_bezier(0.5, 0.42, 0.0, 0.58, 1.0)
    assert abs(mid - 0.5) < 0.01

    prop = AnimatedProperty(
        name="position",
        keyframes=[
            Keyframe(time_sec=0.0, value=[0.0, 0.0], easing="linear"),
            Keyframe(time_sec=2.0, value=[100.0, 200.0]),
        ],
    )
    assert interpolate_property(prop, 1.0) == [50.0, 100.0]

    layer = MotionLayer(id="box", duration_sec=1.0, properties=[prop])
    frames = sample_timeline(layer, fps=10)
    assert len(frames) == 11
    assert frames[0].frame == 0


def test_lottie_validation() -> None:
    ok = validate_lottie_payload({"v": "5.7.4", "fr": 30, "ip": 0, "op": 60, "w": 512, "h": 512, "layers": [{}]})
    assert ok.valid
    assert ok.duration_sec == 2.0

    bad = validate_lottie_payload({"v": "5.7.4"})
    assert not bad.valid
    assert len(bad.errors) > 0


if __name__ == "__main__":
    test_bezier_and_interpolation()
    test_lottie_validation()
    print("OK internal: motion-2d")
