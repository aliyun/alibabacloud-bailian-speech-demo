import struct
import wave
from pathlib import Path

import pytest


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


@pytest.mark.parametrize("rate, duration", [(22050, 0.01), (44100, 0.015), (16000, 0.1)])
def test_pcm_chunks_keep_samples_intact(monkeypatch, rate, duration):
    samples = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(samples / "conversation/fun-audiochat-realtime"))
    from fun_realtime import pcm_chunks

    frames = int(rate * duration)
    pcm = struct.pack(f"<{2 * frames + 1}h", *range(2 * frames + 1))
    chunks = list(pcm_chunks(pcm, duration, rate))

    assert [len(chunk) for chunk in chunks] == [2 * frames, 2 * frames, 2]
    assert b"".join(chunks) == pcm


@pytest.mark.parametrize("channels", [1, 2, 6])
def test_read_wav_requires_mono(tmp_path, monkeypatch, channels):
    samples = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(samples / "conversation/fun-audiochat-realtime"))
    from fun_realtime import read_wav_as_pcm

    path = tmp_path / "input.wav"
    pcm = struct.pack("<hhh", -1000, 0, 1000) * channels
    with wave.open(str(path), "wb") as writer:
        writer.setparams((channels, 2, 16000, 0, "NONE", "not compressed"))
        writer.writeframes(pcm)

    if channels == 1:
        assert read_wav_as_pcm(str(path)) == pcm
    else:
        with pytest.raises(ValueError, match="mono"):
            read_wav_as_pcm(str(path))


def test_pcm_chunks_reject_subsample_duration(monkeypatch):
    samples = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(samples / "conversation/fun-audiochat-realtime"))
    from fun_realtime import pcm_chunks

    with pytest.raises(ValueError, match="at least one sample"):
        list(pcm_chunks(b"\x00\x00", 0.5 / 16000))
