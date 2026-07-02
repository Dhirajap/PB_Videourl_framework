BASE_URL = "https://apiv2.sonyliv.com/AGL"
USER_LANG_BASE_URL = "https://apiv2.sonyliv.com/AGL"

# pp_url = "https://apipreprod.sonyliv.com"
# farme_url = "https://apifarme.sonyliv.com"
# prod_url = "https://apiv2.sonyliv.com"
# https://origin-api-playback-pp.int.sonyliv.com
clusters = ["SR"]
versions = ["4.7", "4.8", "4.9", "5.0"]
platforms = ["MWEB", "APPLE_TV", "ANDROID_PHONE", "WEB"]
audios = ["TAM"]

deeplinkLangs = ["TEL"]
pinnedLangs = ["HIN"]

# Only VOD content IDs
VOD_CONTENT_IDS = [
    "1090499050" #1090505024
]

LIVE_CONTENT_IDS = [
    # "1090595450", "1090485522" #1090504806
]

# Headers
COMMON_HEADERS = {
    "Content-Type": "application/json",
    "device_id": "2345"
}

# Auth headers for USER LANG API

AUTH_HEADERS = {
    "Authorization": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJjaGFubmVsUGFydG5lcklEIjoiTVNNSU5EIiwiY29udGFjdElEIjoiNDAwOTM4MjQ2IiwiZGF0ZU9mQmlydGgiOjc2NTY3NjgwMDAwMCwiZW1haWwiOiIiLCJleHAiOjE4MDU4ODM2MjcsImV4cGlyYXRpb25Nb21lbnQiOiIyMDI3LTAzLTE4VDA1OjUwOjQ1Ljk4M1oiLCJmaXJzdE5hbWUiOiJTYXVyYWJoVCIsImdlbmRlciI6Ik1hbGUiLCJpYXQiOjE3NzQzNDc2MjcsImlzQ3VzdG9tZXJFbGlnaWJsZUZvckZyZWVUcmlhbCI6ZmFsc2UsImlzRW1haWxWZXJpZmllZCI6ZmFsc2UsImlzTW9iaWxlVmVyaWZpZWQiOnRydWUsImlzUHJvZmlsZUNvbXBsZXRlIjp0cnVlLCJsYXN0TmFtZSI6IiIsIm1vYmlsZU51bWJlciI6IjczMDQxMDkyNDIiLCJwcm9maWxlUGljIjoiaHR0cHM6Ly9vcmlnaW4tc3RhdGljdjIuc29ueWxpdi5jb20vVUlfaWNvbnMvQXZhdGFyL213ZWIvQ3VzdG9tX0ltYWdlX0FkdWx0X21hbGUucG5nIiwic2Vzc2lvbkNyZWF0aW9uVGltZSI6IjIwMjYtMDMtMThUMDU6NTA6NDUuOTgzWiIsInNvY2lhbExvZ2luSUQiOm51bGwsInNvY2lhbExvZ2luVHlwZSI6bnVsbCwic29jaWFsUHJvZmlsZVBpYyI6Imh0dHBzOi8vc29ueWxpdi1wcm9maWxlcGljLWUyZS5zMy5hbWF6b25hd3MuY29tLzIwMDUyMjA5MTc5MDI5ODZfaW1hZ2VfMTU5MTg1MzQxMTU4Nl8xMjAwLTM1ODUxOS01MTcxMzQ2NzMuanBnIiwidG9rZW4iOiJWNzFWLXRwZk4tZHkyaS1tYXNlLVphWE4tTEZpUC10aSIsInVzZXJJZCI6IjIzMDkyMTEyMDAxODE0OTQ2NzMifQ.pIX0bQKjnrr9FitXOWeCKSipCv1bN5DS_rMROOmhlD0",
    "x-via-device": "true",
    "Content-Type": "application/json",
    "deviceId": "1234"
}
# Contact ID for USER LANG API
contactId = "2553272"  #"2553272","53304175

# -------------------------------
# USER LANG API PAYLOAD TEMPLATE
# Can add multiple entries under the list
USER_LANG_PAYLOADS = {
"1700001477": {
        "parentId": "1700001477",
        "selectedLanguage": "KAN",
        "lang_label": "KAN AD",
        "lang_code": "KAN",
        "lang_type": "main",
        "lang_identifier": "AD"
    }
    # You can add more entries dynamically
}
CONTENT_PARENT_MAPPING = {
     "1090499050": "1700001477"
}