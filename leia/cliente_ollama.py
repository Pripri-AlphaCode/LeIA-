import ollama 

dict_modelos = {"GPT-OSS": "GPT-OSS:20b", "QWEN3.5": "QWEN3.5:0.8b", "QWEN2.5-CODER": "QWEN2.5-CODER:7b-INSTRUCT"}

def consultar_model(modelo, mensagens):

    resposta = ollama.chat(
        model = dict_modelos[modelo], 
        messages = mensagens,
        stream = True,
        options = {
            'num_gpu': 999,
            'temperature': .3
        }
    )
    
    return resposta