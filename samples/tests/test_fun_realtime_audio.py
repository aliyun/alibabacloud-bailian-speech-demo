import struct
import wave
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    "width, samples, expected",
    [
        (2, struct.pack("<6h", 0, 2400, -1000, 1000, -32768, -32768), (1200, 0, -32768)),
        (1, bytes([128, 130, 126, 130, 0, 0]), (256, 0, -32768)),
    ],
)
def test_read_wav_combines_channels_before_resampling(tmp_path, monkeypatch, width, samples, expected):
    root = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(root / "conversation/fun-audiochat-realtime"))
    from fun_realtime import read_wav_as_pcm

    path = tmp_path / "stereo.wav"
    with wave.open(str(path), "wb") as writer:
        writer.setnchannels(2)
        writer.setsampwidth(width)
        writer.setframerate(16000)
        writer.writeframes(samples)

    assert read_wav_as_pcm(str(path)) == struct.pack("<3h", *expected)
    assert read_wav_as_pcm(str(path), target_sample_rate=8000) == struct.pack("<h", expected[0])


def test_read_wav_rejects_incomplete_stereo_frame(tmp_path, monkeypatch):
    root = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(root / "conversation/fun-audiochat-realtime"))
    from fun_realtime import read_wav_as_pcm

    path = tmp_path / "partial.wav"
    with wave.open(str(path), "wb") as writer:
        writer.setparams((2, 2, 16000, 0, "NONE", ""))
        writer.writeframes(struct.pack("<3h", 100, 200, 300))

    with pytest.raises(ValueError, match="Incomplete PCM frame"):
        read_wav_as_pcm(str(path))


@pytest.mark.parametrize("payload", [b"abc", b"abcd"])
def test_read_wav_skips_metadata_padding(tmp_path, monkeypatch, payload):
    samples = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(samples / "conversation/fun-audiochat-realtime"))
    from fun_realtime import read_wav_as_pcm

    def chunk(tag, data):
        padding = b"\x00" if len(data) % 2 else b""
        return tag + struct.pack("<I", len(data)) + data + padding

    fmt = struct.pack("<HHIIHH", 1, 1, 16000, 32000, 2, 16)
    pcm = struct.pack("<hhh", -1000, 0, 1000)
    body = b"WAVE" + chunk(b"fmt ", fmt) + chunk(b"JUNK", payload) + chunk(b"data", pcm)
    path = tmp_path / "with_metadata.wav"
    path.write_bytes(b"RIFF" + struct.pack("<I", len(body)) + body)

    with wave.open(str(path)) as reader:
        assert reader.readframes(reader.getnframes()) == pcm
    assert read_wav_as_pcm(str(path)) == pcm
