import ast, operator, math
from datetime import date
OPS={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,ast.Mod:operator.mod,ast.FloorDiv:operator.floordiv,ast.Pow:operator.pow}
def calcular(expresion: str) -> str:
    """Evalúa una expresión aritmética con números y operadores básicos."""
    if len(expresion)>150: raise ValueError('Expresión demasiado larga')
    tree=ast.parse(expresion,mode='eval')
    if len(list(ast.walk(tree)))>50: raise ValueError('Expresión demasiado compleja')
    def visit(n):
        if isinstance(n,ast.Constant) and type(n.value) in (int,float): v=n.value
        elif isinstance(n,ast.UnaryOp) and type(n.op) in (ast.UAdd,ast.USub): v=visit(n.operand)*(1 if isinstance(n.op,ast.UAdd) else -1)
        elif isinstance(n,ast.BinOp) and type(n.op) in OPS:
            a,b=visit(n.left),visit(n.right)
            if isinstance(n.op,ast.Pow) and abs(b)>10: raise ValueError('Exponente fuera de límite')
            v=OPS[type(n.op)](a,b)
        else: raise ValueError('Operación no permitida')
        if not isinstance(v,(int,float)) or abs(v)>1e15 or not math.isfinite(v): raise ValueError('Resultado fuera de límite')
        return v
    return str(visit(tree.body))
def dias_hasta(fecha: str) -> int:
    """Calcula días desde hoy hasta una fecha ISO YYYY-MM-DD."""
    return diferencia(fecha,date.today())
def diferencia(fecha, hoy): return (date.fromisoformat(fecha)-hoy).days

def agent(model, messages):
    from core.common import client
    funcs={'calcular':calcular,'dias_hasta':dias_hasta}; history=list(messages); trace=[]
    for _ in range(8):
        r=client().chat(model=model,messages=history,tools=list(funcs.values()),options={'temperature':0})
        history.append(r.message)
        if not r.message.tool_calls: return r.message.content,trace
        for call in r.message.tool_calls:
            name=call.function.name; args=call.function.arguments
            try: result=str(funcs[name](**args)); error=None
            except Exception as e: error=str(e); result='ERROR: '+error
            trace.append(dict(tool=name,args=args,result=result,error=error))
            history.append({'role':'tool','tool_name':name,'content':result})
    raise RuntimeError('Límite de llamadas alcanzado')
