# "wss://maas.qianwenaiapi.com/api-ws/v1/inference"
# "./_TTS/audio/output.wav"

import os
import dashscope



class asr:

    def __init__(self):
        self.client = dashscope.Client(api_key=os.environ.get('DASHSCOPE_API_KEY'))

    def trans_local_file(self):
        for event in self.client.audio.asr.recognize_file(
                path="./_TTS/audio/output.wav",
                model='qwen-audio-3.1-asr-flash-streaming',
                format='wav',
                sample_rate=16000,
                ws_url='wss://maas.qianwenaiapi.com/api-ws/v1/inference'):

            print(event)


if __name__ == "__main__":
    test = asr()
    test.trans_local_file() 




