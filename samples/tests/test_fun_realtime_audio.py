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
