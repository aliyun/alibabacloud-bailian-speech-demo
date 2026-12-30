[comment]: # (title and brief introduction of the sample)
## Stream a local WAV file to Qwen Audio ASR

English | [简体中文](./README.md)

## Python

[comment]: # (prerequisites)
### :point_right: Prerequisites

1. #### Configure Alibaba Cloud Bailian API-KEY

    Before running this example, you need to create an Alibaba Cloud account, obtain the Alibaba Cloud Bailian API-KEY, and complete necessary environment configurations. For detailed API-KEY configuration steps, please refer to: [PREREQUISITES.md](../../../../PREREQUISITES.md).

2. #### Configure the Workspace ID

    The qwen-audio series models are served under the workspace-specific endpoint `https://{WORKSPACE_ID}.cn-beijing.maas.aliyuncs.com`, so you **must** set:

    ```commandline
    export DASHSCOPE_WORKSPACE_ID=llm-xxxxxx
    ```

    The workspace id can be found on the Alibaba Cloud Model Studio console. Without it the example prints a hint and exits.

3. #### Install Python Dependencies

    Use Python 3.9 or later and DashScope 2.0.1 or later. Run the following commands from this directory with the same interpreter you use for the sample.
    ```commandline
    python3 -m pip install -r requirements.txt
    python3 -c "from dashscope import Client"
    ```

[comment]: # (how to run the sample and expected results)
### :point_right: Run Example
You can run this example using the following command:

```commandline
python3 run.py

```

The sample streams the local WAV file in chunks. The console shows partial and final recognition text, followed by the request ID and first packet delay. The script writes no result file.

> **Advanced capabilities** have been split into dedicated examples:
> - [Conversation Context](../../recognize_speech_qwen-audio-3.0-asr-flash-streaming-with-context)
> - [Precompiled Vocabulary](../../recognize_speech_qwen-audio-3.0-asr-flash-streaming-with-vocabulary)

[comment]: # (technical support of the sample)
### :point_right: Technical Support
<img src="../../../../docs/image/group.png" width="400"/>
