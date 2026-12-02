# Large Language Model (LLM)

import os
from openai import OpenAI

import yaml

# 获取 config.yaml 的内容并生成一个字典变量
with open(file = "./config.yaml", mode = "r", encoding = "utf-8") as file:
    config = yaml.safe_load(file)



class llm:

    def __init__(self):
        """
        创建 LLM
        """
        self.client = OpenAI(
            api_key=os.environ.get("DEEPSEEK_API_KEY"),
            base_url=config["LLM"].get("base_url"),
        )

    def chat_messages(self, send: list = None):
        """
        对话过程实现
        """
        llm_response = self.client.chat.completions.create(
            model=config["LLM"].get("model"),
            messages=[
                {"role": "system", "content": config["LLM"].get("system_content")[0]},
                {"role": "system", "content": config["LLM"].get("system_content")[1]},
                {"role": "system", "content": config["LLM"].get("system_content")[2]},
                {"role": "system", "content": config["LLM"].get("system_content")[3]},
                {"role": "system", "content": config["LLM"].get("system_content")[4]},
                *send
                # {"role": "user",   "content": send}
            ],
            stream=config["LLM"].get("stream"),
            reasoning_effort="high",
            extra_body={"thinking": {"type": "enabled"}},
        )

        receive = llm_response.choices[0].message.content

        with open(config["LLM"].get("output_txt_file"), mode="w", encoding="utf-8") as file:
            file.write(receive)

        # 返回AI模型的响应
        return receive


# 代码测试
if __name__ == "__main__":

    Memory = list()

    ds = llm()

    while True:
        Messages = input("User:(exit:-1):")
        Memory.append({"role": "user", "content": Messages})    # 增添记忆
        # print(Memory)

        if Messages == "-1":
            print("Finish Ask !!!")
            break
        else:
            receive = ds.chat_messages(Memory)
            Memory.append({"role": "assistant", "content": receive})    # 增添记忆
            print(f"AI:{receive}")
            
