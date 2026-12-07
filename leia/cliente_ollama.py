import ollama 

dict_modelos = {"GPT-OSS": "GPT-OSS:20b", "QWEN3.5": "QWEN3.5:0.8b", "QWEN2.5-CODER": "QWEN2.5-CODER:7b-INSTRUCT"}

def consultar_model(modelo, mensagens):

    resposta = ollama.chat(
        model = dict_modelos[modelo], 
        messages = mensagens,
        stream = True,
        options = {
            'num_gpu': 999,
<<<<<<< HEAD
            'temperature': 1,
            'num_predict': 1024,
            'num_ctx': 8192,
            'num_thread': 6
=======
            'temperature': .3
>>>>>>> b60fde4e0336fcdcd501ec3ff746c9e84b6fefdc
        }
    )
    
    return resposta