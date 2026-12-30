[comment]: # (title and brief introduction of the sample)
## 流式识别本地 WAV 文件

简体中文 | [English](./README_EN.md)

## Python

[comment]: # (prerequisites)
### :point_right: 前提条件

1. #### 配置阿里云百炼API-KEY

    在运行本示例之前，您需要开通阿里云账号、获得阿里云百炼API_KEY，并进行必要的环境配置。有关API-KEY的详细配置步骤请参考：[PREREQUISITES.md](../../../../PREREQUISITES.md)。

2. #### 配置 Workspace ID

    qwen-audio 系列模型使用 workspace 专属接入点 `https://{WORKSPACE_ID}.cn-beijing.maas.aliyuncs.com`，因此**必须**设置环境变量：

    ```commandline
    export DASHSCOPE_WORKSPACE_ID=llm-xxxxxx
    ```

    workspace id 可在阿里云百炼控制台获取。未设置时示例会打印提示并退出。

3. #### 安装Python依赖

    使用 Python 3.9 及以上版本和 DashScope 2.0.1 及以上版本。在本目录中，用运行示例的同一个 Python 解释器安装并检查依赖。
    ```commandline
    python3 -m pip install -r requirements.txt
    python3 -c "from dashscope import Client"
    ```

[comment]: # (how to run the sample and expected results)
### :point_right: 运行示例
您可以使用以下命令运行本示例：

```commandline
python3 run.py

```

示例分块发送本地 WAV 文件。控制台先显示中间文本和最终识别文本，随后打印请求 ID 和首包延迟。脚本不写入结果文件。

> **进阶能力**已拆分为独立示例：
> - [对话上下文（Context）](../../recognize_speech_qwen-audio-3.0-asr-flash-streaming-with-context)
> - [预创建热词表（Vocabulary）](../../recognize_speech_qwen-audio-3.0-asr-flash-streaming-with-vocabulary)

[comment]: # (technical support of the sample)
### :point_right: 技术支持
<img src="../../../../docs/image/group.png" width="400"/>

