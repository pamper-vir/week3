query=input("请输入:")
def search(query):
    return "结果为:"+query
def calc(expr):
    return eval(expr)
def get_weather(city):
    return city+"今天25°C"
tools={
    "search":search,
    "weather":get_weather,
    "calc":calc
}
def decide_tool(query):
    if "天气" in query:
        return{
            "act":"tool",
            "tool":"weather",
            "args":{
                "city":"北京"
            }
        }
    
    elif "+" in query:
        return{
            "act":"tool",
            "tool":"calc",
            "args":{
                "expr":query
            }
        }
    
    elif "搜索" in query:
        return{
            "act":"tool",
            "tool":"search",
            "args":{
                "query":query
            }
        }
    
    else:
        return{
            "act":"finish",
            "answer":"结束"
        }
    
def agent_loop(query,max_steps=5):
    message=[
        {
            "role":"user",
            "content":query
        }
    ]

    for _ in range(max_steps):
        decision=decide_tool(message[-1]["content"])
        if decision["act"]=="finish":
            return decision["answer"]
        result=tools[decision["tool"]](**decision["args"])
        message.append(
            {
                "role":"tool",
                "content":str(result)
            }
        )
        return result
    
print(agent_loop(query))