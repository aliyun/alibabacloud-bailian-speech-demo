[comment]: # (title and brief introduction of the sample)
## 语音识别本地的单个文件

简体中文 | [English](./README_EN.md)

## Python

[comment]: # (prerequisites)
### :point_right: 前提条件

1. #### 配置阿里云百炼API-KEY

    在运行本示例之前，您需要开通阿里云账号、获得阿里云百炼API_KEY，并进行必要的环境配置。有关API-KEY的详细配置步骤请参考：[PREREQUISITES.md](../../../../PREREQUISITES.md)。

2. #### 安装Python依赖

    阿里云百炼SDK运行环境需要Python 3.8及以上版本。您可以使用以下命令来安装本示例的依赖：
    ```commandline
    pip3 install -r requirements.txt
    ```

[comment]: # (how to run the sample and expected results)
### :point_right: 运行示例
您可以使用以下命令运行本示例：

```commandline
python3 run_asyn_query.py
python3 run_syn_waiting.py
```

两个脚本都会打印识别文本，并按输入文件顺序下载转写结果。第一个文件的结果保存在当前目录的 `0_transcription_result.json` 中。

### 导出 SRT 字幕

在同一目录下运行以下命令，使用已下载结果中的句级起止时间生成 UTF-8 字幕。转换只使用 Python 标准库，可离线运行。

```sh
python3 export_srt.py 0_transcription_result.json subtitles.srt
```

如果结果包含多个声道，请加上 `--channel 0` 等参数，按结果中的 `channel_id` 选择一个声道。脚本会跳过空白句子，保留原文换行，并按顺序重新编号。输出文件已存在时，请换用新文件名。

[comment]: # (technical support of the sample)
### :point_right: 技术支持
<img src="../../../../docs/image/group.png" width="400"/>

