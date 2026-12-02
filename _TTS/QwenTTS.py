# Text TO Speech (TTS)

import os
import dashscope

import yaml

with open(file = "./config.yaml", mode = "r", encoding = "utf-8") as file:  # .yaml 文件中有中文时(包括注释，需要注明编码格式)
    config = yaml.safe_load(file)

class tts:

    def __init__(self):
        """
        创建 TTS
        """
        self.client = dashscope.Client(
            api_key=os.environ["DASHSCOPE_API_KEY"],
            base_url=config["TTS"].get("base_url"),
        )        

    def text_to_audio(self):
        """
        文本转音频实现
        """

        # 获取文本内容
        with open(config["TTS"].get("input_txt_flie"), mode="r", encoding="utf-8") as file:
            chat_messages = file.read()

        
        with open(config["TTS"].get("output_audio_file"), "wb") as audio:
            # 分段发送文本，逐段接收音频
            with self.client.audio.tts.connect(
                model=config["TTS"].get("model"),
                voice=config["TTS"].get("voice"),
                format=config["TTS"].get("format"),
                sample_rate=config["TTS"].get("sample_rate"),
            ) as session:
                for text in chat_messages:
                    session.send_text(text)
                
                session.flush()    # 触发已缓冲文本的合成（不结束输入）
                session.stop()     # 结束输入，等待剩余音频返回
                
                for chunk in session.audio_chunks():
                    audio.write(chunk)



# 代码测试
if __name__ == "__main__":
    qw = tts()
    qw.text_to_audio()
