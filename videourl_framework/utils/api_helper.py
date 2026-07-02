import requests

def call_videourl_api(url, headers, payload):
    response = requests.post(url, headers=headers, json=payload)
    return response

def call_user_lang_api(url, headers, payload):
    response = requests.post(url, headers=headers, json=payload)
    return response
