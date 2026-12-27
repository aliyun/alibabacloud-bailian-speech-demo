import asyncio
from pathlib import Path

import pytest


def test_file_stream_paces_short_final_chunk(tmp_path, monkeypatch):
    samples = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(samples / "conversation/fun-audiochat-realtime"))
    from demo_app.utils.audio_file import AudioFileStream
    from fun_realtime import write_pcm_as_wav

    path = str(tmp_path / "partial.wav")
    pcm = b"\x01\x00" * 880
    write_pcm_as_wav(path, pcm, sample_rate=8000)
    delays = []

    async def record_delay(seconds):
        delays.append(seconds)

    async def collect():
        stream = AudioFileStream(path, sample_rate=8000, chunk_duration_s=0.1)
        return [chunk async for chunk in stream]

    monkeypatch.setattr(asyncio, "sleep", record_delay)
    chunks = asyncio.run(collect())
    assert b"".join(chunks) == pcm
    assert [len(chunk) for chunk in chunks] == [1600, 160]
    assert delays == pytest.approx([0.1, 0.01])
