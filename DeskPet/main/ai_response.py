import os
import json
import urllib.error
import urllib.request
SYSTEM='随机生成一段二十字以内的桌宠与主人文字互动,要符合人物形象，体现傲娇可爱的性格，不要重复话术'
API_KEY=os.environ.get("DEEPSEEK_API_KEY","")
API_URL="https://api.deepseek.com/chat/completions"
def ask_api(messages,max_tokens=10000,temperature=1.3,timeout=20):
    if not API_KEY:
        raise RuntimeError("未设置环境")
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