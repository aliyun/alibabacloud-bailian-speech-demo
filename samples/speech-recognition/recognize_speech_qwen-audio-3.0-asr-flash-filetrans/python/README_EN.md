[comment]: # (title and brief introduction of the sample)
## Speech Recognition of a Local Single File

English | [简体中文](./README.md)

## Python

[comment]: # (prerequisites)
### :point_right: Prerequisites

1. #### Configure Alibaba Cloud Bailian API-KEY

    Before running this example, you need to create an Alibaba Cloud account, obtain the Alibaba Cloud Bailian API-KEY, and complete necessary environment configurations. For detailed API-KEY configuration steps, please refer to: [PREREQUISITES.md](../../../../PREREQUISITES.md).

2. #### Install Python Dependencies

    The Alibaba Cloud Bailian SDK requires Python 3.8 or higher. You can install the dependencies for this example using the following command:
    ```commandline
    pip3 install -r requirements.txt
    ```

[comment]: # (how to run the sample and expected results)
### :point_right: Run Example
You can run this example using the following command:

```commandline
python3 run_asyn_query.py
python3 run_syn_waiting.py
```

Both scripts print the transcript and download a JSON result for each file.
The first result is saved as `0_transcription_result.json` in the current directory.

### Export SRT subtitles

Run this command in the same directory to turn sentence start and end times
into UTF-8 subtitles. The converter works offline with the Python standard library.

```sh
python3 export_srt.py 0_transcription_result.json subtitles.srt
```

For multiple channels, pass a `channel_id` from the result, for example
`--channel 0`. The script skips blank sentences, keeps text on separate lines
and numbers cues in order. Choose a new output name if the file already exists.

[comment]: # (technical support of the sample)
### :point_right: Technical Support
<img src="../../../../docs/image/group.png" width="400"/>