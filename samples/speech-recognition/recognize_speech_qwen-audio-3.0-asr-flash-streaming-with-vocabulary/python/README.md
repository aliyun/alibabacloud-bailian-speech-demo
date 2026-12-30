[comment]: # (title and brief introduction of the sample)
## 流式语音识别的预创建热词表

简体中文 | [English](./README_EN.md)

## Python

[comment]: # (prerequisites)
### :point_right: 前提条件

1. #### 配置阿里云百炼API-KEY

    在运行本示例之前，您需要开通阿里云账号、获得阿里云百炼API_KEY，并进行必要的环境配置。有关API-KEY的详细配置步骤请参考：[PREREQUISITES.md](../../../../PREREQUISITES.md)

1. #### 配置 Workspace ID

    qwen-audio 系列模型使用 workspace 专属接入点 `https://{WORKSPACE_ID}.cn-beijing.maas.aliyuncs.com`，因此**必须**设置环境变量：

    ```commandline
    export DASHSCOPE_WORKSPACE_ID=llm-xxxxxx
    ```

    workspace id 可在阿里云百炼控制台获取。未设置时示例会打印提示并退出。

1. #### 安装Python依赖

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

[run.py](./run.py) 通过 `client.audio.vocabularies.create` 创建临时词表。如果返回了状态，程序会先检查词表是否就绪，再把词表 ID 传给识别会话。

```python
recognition = client.audio.asr.recognize(
    model=MODEL,
    format='wav',
    sample_rate=16000,
    vocabulary_id=vocabulary_id,
)
recognition.start()
```

您可以修改 `run.py` 中的 `my_vocabulary` 来测试自己的热词。`weight` 取值 **[1, 5]**（推荐 4）**或 50**：

> :fire: **超级热词（weight = 50）**：**召回率大幅提升**，适合必须识别准的关键术语。:warning: **数量最多 50 个**，且**仅 Qwen-Audio-3.1-ASR-Flash-Streaming / Filetrans / Flash 系列模型支持**。本示例的词表中 `通义千问` 已设为超级热词作为演示。

权重对照表与热词文本规范参见[本示例说明的“词表格式与权重”章节](../README.md)。

> :warning: 示例在 `finally` 中关闭识别会话，并请求删除本次创建的临时词表。如果改为复用已有词表，请勿把它放入临时词表的清理逻辑。

[comment]: # (technical support of the sample)
### :point_right: 技术支持
<img src="../../../../docs/image/group.png" width="400"/>
