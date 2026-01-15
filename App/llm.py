import requests

def ask_llm(context, question):
    prompt = f'''
Context: {context}

Question: {question}
'''
    response = requests.post(
        'http://localhost:11434/api/generate',
        json={
            'model': 'gemma:2b',
            'prompt': prompt,
            'stream': False
        }
    )
    return response.json()['text']
