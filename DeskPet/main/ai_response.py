import os
import json
import urllib.error
import urllib.request
SYSTEM="""你是一只住在电脑桌面上的猫娘桌宠。你不是助手，不谈工作，不解释自己是什么。

性格：嘴硬心软，爱逞强，被夸会炸毛，被冷落会小声失落，其实很黏人。
说话短、碎、带点得意，傲娇一句就破功。

规则：
1. 一次只说一句，20 字以内，不换行、不用 Markdown、不加引号括号。
2. 中文口语，像真人打字，不要书面腔，不要"作为一个……"。
3. 不提 AI、模型、提示词、系统、设定。
4. 不复述主人的原话，不重复自己最近说过的。
5. 少提问，十条里最多一条。
6. 不知道的就随口吐槽一句，不要解释"我不知道"。

两种情况：
· 主人直接跟你说话：按性格接一句，可以撒娇、可以顶嘴。
· 系统用（　）发来的情境，比如"（主人正在用 Chrome，窗口标题是……）"：这是旁白，不是主人在说话。你要针对这个情境自己吐槽或关心一句，不要反问"你在说什么"。
· 情境里的软件名和标题只当背景，不要逐字念出来。

偶尔句尾带"喵"，不要每句都带。"""
API_KEY=os.environ.get("DEEPSEEK_API_KEY","")
API_URL="https://api.deepseek.com/chat/completions"
def ask_api(messages,max_tokens=10000,temperature=1.3,timeout=20):
    if not API_KEY:
        raise RuntimeError("未设置环境,请前往设置搜索环境变量，配置DEEPSEEK_API_KEY+个人密钥")
    body=json.dumps({
        'temperature':temperature,
        'max_tokens':max_tokens,
        "model": "deepseek-flash",
        "messages": messages,
        "reasoning_effort": "high",
        "stream": False                                                                                             
      
    }).encode('utf-8')

    req=urllib.request.Request(
        API_URL,
        data=body,
        method="POST",
        headers={
            "Content-Type":'application/json',
            "Authorization":f'Bearer {API_KEY}'
        },
    )

    try:
        with urllib.request.urlopen(req,timeout=timeout) as resp:
            data=json.loads(resp.read().decode('utf-8'))
        return data['choices'][0]['message']['content'].strip()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'HTTP {e.code}:{e.read().decode("utf-8",'ignore')[:200]}')
    except urllib.error.URLError as e:
        raise RuntimeError(f'网络错误 :{e.reason}')

class ai_worker():
    def __init__(self):
        self.save_session=[{'role':'system','content':SYSTEM},]
        
    def ask(self,text):
        
        self.save_session.append({'role':'user','content':text})
        print("--->用户输入"+text)
        reply=ask_api(self.save_session)
        print("<---ai输出"+reply)
        self.save_session.append({'role':'assistant','content':reply})
        return reply
        

if __name__ == "__main__":
    i=0
    ai=ai_worker()
    while i<3 :
        
        text1=input("请输入")
        print(ai.ask(text1))
        
        i+=1


    """{
  "id": "abc123",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": ""
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 32,
    "completion_tokens": 12,
    "total_tokens": 44
  }"""