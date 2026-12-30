[comment]: # (title and brief introduction of the sample)
## Conversation Context for Streaming Speech Recognition

English | [简体中文](./README.md)

## Python

[comment]: # (prerequisites)
### :point_right: Prerequisites

1. #### Configure the Alibaba Cloud Model Studio API-KEY

    Before running this example, you need to activate an Alibaba Cloud account, obtain the Model Studio API_KEY, and complete the required environment configuration. For detailed steps, see: [PREREQUISITES_EN.md](../../../../PREREQUISITES_EN.md)

1. #### Configure the Workspace ID

    The qwen-audio series models are served under the workspace-specific endpoint `https://{WORKSPACE_ID}.cn-beijing.maas.aliyuncs.com`, so you **must** set:

    ```commandline
    export DASHSCOPE_WORKSPACE_ID=llm-xxxxxx
    ```

    The workspace id can be found on the Alibaba Cloud Model Studio console. Without it the example prints a hint and exits.

1. #### Install Python dependencies

    Use Python 3.9 or later and DashScope 2.0.1 or later. Run the following commands from this directory with the same interpreter you use for the sample.
    ```commandline
    python3 -m pip install -r requirements.txt
    python3 -c "from dashscope import Client"
    ```

    The sample imports `Client` from `dashscope`. If the import fails, check the environment with `python3 -m pip show dashscope`.

[comment]: # (how to run the sample and expected results)
### :point_right: Run the Example
Run this example with:

```commandline
python3 run.py
```

The example runs 4 scenarios in sequence. Each one first prints the number of context messages actually sent, then streams the recognition result:

| Scenario | Description |
| --- | --- |
| 1. Without context | Baseline for comparison |
| 2. Dialog history | Two complete user / assistant turns |
| 3. Domain word list | A single `user` message carrying 6 domain terms |
| 4. Trimming | 7 user messages and an oversized text on purpose, to show automatic trimming |

In [run.py](./run.py), start the recognition session first. Send a nonempty context before the first audio frame so it applies to the following audio.

```python
input_context = {
    'context': [
        {'role': 'user',      'content': [{'type': 'input_text', 'text': '你好啊'}]},
        {'role': 'assistant', 'content': [{'type': 'text',       'text': '你好啊，我是通义千问。'}]},
    ]
}
recognition.start()
recognition.update_context(input_context)
```

You can edit `dialog_history` and `domain_terms` in `run.py` to test your own context. `build_context()` automatically trims the message count and text length according to the service constraints.

[comment]: # (technical support of the sample)
### :point_right: Technical Support
<img src="../../../../docs/image/group.png" width="400"/>
