import json
from pathlib import Path
import subprocess
import sys

import pytest

SCRIPT = (Path(__file__).resolve().parents[1] / 'speech-recognition' /
          'recognize_speech_qwen-audio-3.0-asr-flash-filetrans' / 'python' /
          'export_srt.py')


def export(tmp_path, transcripts, *args):
    source = tmp_path / '0_transcription_result.json'
    source.write_text(json.dumps({'transcripts': transcripts}), encoding='utf-8-sig')
    return subprocess.run([sys.executable, str(SCRIPT), str(source),
                           str(tmp_path / 'clip.srt'), *args],
                          capture_output=True, timeout=15)


def test_sentence_timings_and_multiline_text(tmp_path):
    sentences = [
        {'begin_time': 0, 'end_time': 123, 'text': '开场'},
        {'text': ' '},
        {'begin_time': 59999, 'end_time': 3600012, 'text': 'Hello\r\n\r\n字幕'},
    ]
    result = export(tmp_path, [{'channel_id': 4, 'sentences': sentences}])
    assert result.returncode == 0, result.stderr
    assert (tmp_path / 'clip.srt').read_text(encoding='utf-8') == (
        '1\n00:00:00,000 --> 00:00:00,123\n开场\n\n'
        '2\n00:00:59,999 --> 01:00:00,012\nHello\n字幕\n')


def test_pick_channel_by_id_and_protect_existing_file(tmp_path):
    channels = [
        {'channel_id': i, 'sentences': [{'begin_time': 1, 'end_time': 9, 'text': str(i)}]}
        for i in (3, 1)
    ]
    target = tmp_path / 'clip.srt'
    for options in ([], ['--channel', '5']):
        assert export(tmp_path, channels, *options).returncode != 0
        assert not target.exists()
    assert export(tmp_path, channels, '--channel', '3').returncode == 0
    before = target.read_bytes()
    assert before.endswith(b'\n3\n')
    assert export(tmp_path, channels, '--channel', '1').returncode != 0
    assert target.read_bytes() == before


@pytest.mark.parametrize('end', [None, True, -1, 5, 5.5])
def test_invalid_later_sentence_leaves_no_partial_file(tmp_path, end):
    sentences = [
        {'begin_time': 0, 'end_time': 4, 'text': 'valid'},
        {'begin_time': 5, 'end_time': end, 'text': 'invalid'},
    ]
    result = export(tmp_path, [{'sentences': sentences}])
    assert result.returncode != 0
    assert b'sentence 2' in result.stderr
    assert not (tmp_path / 'clip.srt').exists()
