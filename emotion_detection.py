import requests

def emotion_detector(text_to_analyze:str) -> str:
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    body = {
        "raw_document": {
            "text": text_to_analyze
        }
    }

    res = requests.post(url=url, headers=headers, json=body)
    jRes = res.json()
    emotions = jRes['emotionPredictions'][0]['emotion']
    domemo = list(filter(lambda key: emotions[key] == max(emotions.values()), emotions))
    emotions['dominant_emotion'] = domemo[0]
    
    return emotions