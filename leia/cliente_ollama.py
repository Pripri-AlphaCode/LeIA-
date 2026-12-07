import ollama 

def consultar_model(modelo, mensagens):

    resposta = ollama.chat(
        model = modelo, 
        messages = mensagens,
        stream = True,
        options = {
            'num_gpu': 999,
            'temperature': 1,
            'num_predict': 1024,
            'num_ctx': 8192,
            'num_thread': 6
        }
        )
    
    return resposta