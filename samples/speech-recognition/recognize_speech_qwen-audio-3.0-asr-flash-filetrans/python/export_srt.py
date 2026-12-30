"""Convert a downloaded Filetrans result to a UTF-8 SubRip subtitle file."""

import argparse
import json
from pathlib import Path


def timestamp(milliseconds):
    seconds, millis = divmod(milliseconds, 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f'{hours:02}:{minutes:02}:{seconds:02},{millis:03}'


def subtitles(result, channel=None):
    """Use sentence times from a single transcript, in milliseconds."""
    tracks = result.get('transcripts') if isinstance(result, dict) else None
    if not isinstance(tracks, list) or not tracks or not all(
            isinstance(track, dict) for track in tracks):
        raise ValueError('Expected a Filetrans result with transcripts.')
    if channel is None and len(tracks) > 1:
        raise ValueError('Multiple transcripts. Select a channel_id with --channel.')
    if channel is not None:
        tracks = [t for t in tracks if t.get('channel_id') == channel]
        if len(tracks) != 1:
            raise ValueError(f'Expected one transcript for channel {channel}.')

    sentences = tracks[0].get('sentences')
    if not isinstance(sentences, list):
        raise ValueError('Expected a list of sentences.')
    cues = []
    for index, sentence in enumerate(sentences, 1):
        if not isinstance(sentence, dict) or not isinstance(sentence.get('text'), str):
            raise ValueError(f'Invalid text in sentence {index}.')
        # A blank line ends an SRT cue, even inside a multiline transcript.
        lines = [line for line in sentence['text'].splitlines() if line.strip()]
        if not lines:
            continue
        start = sentence.get('begin_time')
        end = sentence.get('end_time')
        if type(start) is not int or type(end) is not int or not 0 <= start < end:
            raise ValueError(f'Invalid millisecond timestamps in sentence {index}.')
        cues.append(f'{len(cues) + 1}\n{timestamp(start)} --> {timestamp(end)}\n' +
                    '\n'.join(lines))
    if not cues:
        raise ValueError('No non-empty sentences to export.')
    return '\n\n'.join(cues) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('result', type=Path, help='Downloaded transcription JSON')
    parser.add_argument('output', type=Path, help='New .srt file')
    parser.add_argument('--channel', type=int, help='Select a transcript by channel_id')
    args = parser.parse_args()
    try:
        result = json.loads(args.result.read_text(encoding='utf-8-sig'))
        data = subtitles(result, args.channel).encode('utf-8')
        with args.output.open('xb') as output:
            output.write(data)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
