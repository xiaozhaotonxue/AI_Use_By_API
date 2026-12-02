import yaml
from pydub.playback import play
from pydub.audio_segment import AudioSegment
import audioop

with open(file = "./config.yaml", 
          mode = "r", 
          encoding = "utf-8") as file:  # .yaml 文件中有中文时(包括注释，需要注明编码格式)

    config = yaml.safe_load(file)

{
    "header": {
        "task_id": "4ddc87edec2e48a2a945a5ced54a4833",
        "event": "result-generated",
        "attributes": {},
    },
    "payload": {
        "output": {
            "sentence": {
                "sentence_id": 1,
                "begin_time": 0,
                "end_time": None,
                "text": "",
                "channel_id": 0,
                "sentence_end": False,
                "sentence_begin": True,
                "words": [],
            },
            "text": "",
            "request_id": "4ddc87edec2e48a2a945a5ced54a4833",
            "output": {
                "sentence": {
                    "sentence_id": 1,
                    "begin_time": 0,
                    "end_time": None,
                    "text": "",
                    "channel_id": 0,
                    "sentence_end": False,
                    "sentence_begin": True,
                    "words": [],
                },
                "text": "",
                "request_id": "4ddc87edec2e48a2a945a5ced54a4833",
            },
        }
    },
}
