import json
import math
from rag import ask, rag_answer
 
def remaining(a, b):
    return round(a - b, 2)
 
def run_agent(client, question, history=None):
    rules = ('Выбери инструмент. Если явно просят '
             'посчитать остаток бюджета и даны оба числа, '
             'верни {"tool":"remaining","a":1000,"b":300} '
             'с числами пользователя. Иначе {"tool":"search"}. '
             'Только JSON без Markdown.')
    call = json.loads(ask(client, rules, question, history))
    if not isinstance(call, dict):
        raise ValueError("Ожидался объект JSON")
    if call.get("tool") == "search":
        answer, sources = rag_answer(client, question, history)
        return "search", answer, sources
    if call.get("tool") == "remaining":
        a, b = call.get("a"), call.get("b")
        if any(type(x) not in (int,float) or not math.isfinite(x)
               or not 0 <= x <= 1e9 for x in (a,b)):
            raise ValueError("Некорректные числа")
        return "remaining", str(remaining(a,b)), []
    raise ValueError("Неизвестный инструмент")
