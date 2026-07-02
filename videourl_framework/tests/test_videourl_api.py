import pytest
import pandas as pd
import os
import json
from datetime import datetime

from videourl_framework.Multiaudioconfig.config import (
    BASE_URL,
    USER_LANG_BASE_URL,
    COMMON_HEADERS,
    AUTH_HEADERS,
    clusters,
    versions,
    platforms,
    audios,
    deeplinkLangs,
    pinnedLangs,
    USER_LANG_PAYLOADS,
    VOD_CONTENT_IDS,
    LIVE_CONTENT_IDS
)

from videourl_framework.utils.api_helper import (
    call_videourl_api,
    call_user_lang_api
)

results = []

# =====================================================
# ================= CONTENT BUILD =====================
# =====================================================

def clean_content_ids(content_ids):
    if not content_ids:
        return []
    return [cid for cid in content_ids if cid and str(cid).strip()]


VOD_CONTENT_IDS = clean_content_ids(VOD_CONTENT_IDS)
LIVE_CONTENT_IDS = clean_content_ids(LIVE_CONTENT_IDS)

ALL_CONTENT = []

if VOD_CONTENT_IDS:
    ALL_CONTENT.append(("VOD", VOD_CONTENT_IDS))

if LIVE_CONTENT_IDS:
    ALL_CONTENT.append(("LIVE", LIVE_CONTENT_IDS))

if not ALL_CONTENT:
    pytest.skip("No VOD or LIVE Content IDs provided", allow_module_level=True)


# =====================================================
# ================= COMMON HEADERS ====================
# =====================================================

def get_headers():
    headers = {}
    headers.update(COMMON_HEADERS)
    headers.update(AUTH_HEADERS)
    headers.setdefault("Accept", "application/json")
    headers.setdefault("User-Agent", "Mozilla/5.0")
    return headers


# =====================================================
# ================= HELPER METHODS ====================
# =====================================================

def format_data(data):
    if data is None:
        return "NOT_FOUND"
    return json.dumps(data, indent=2)


# =====================================================
# ================= CORE EXECUTION ====================
# =====================================================

def execute_test(
        content_label,
        test_name,
        cluster,
        version,
        platform,
        contentId,
        audio="",
        deeplinkLang="",
        pinnedLang="",
        test_type="POSITIVE"
):

    if not contentId:
        return

    headers = get_headers()

    user_pref_request_body = "NOT_FOUND"
    user_selected_lang = ""

    # =====================================================
    # USER PREF LOGIC
    # =====================================================

    if test_name == "Only User Selected Language":

        user_payload = None
        parent_id = None

        for pid, payload in USER_LANG_PAYLOADS.items():
            if str(payload.get("parentId")) == str(pid):
                parent_id = pid
                user_payload = payload
                break

        if user_payload:
            user_selected_lang = user_payload.get("selectedLanguage")
            user_pref_request_body = format_data(user_payload)

            user_lang_url = (
                f"{USER_LANG_BASE_URL}/{version}/{cluster}/ENG/"
                f"{platform}/IN/AP/USER/LANG/PREFERENCE?contactId={parent_id}"
            )

            call_user_lang_api(user_lang_url, headers, user_payload)

    # =====================================================
    # VIDEOURL PAYLOAD
    # =====================================================

    videourl_payload = {
        "deeplinkLang": deeplinkLang if deeplinkLang else "",
        "pinnedLang": pinnedLang if pinnedLang else ""
    }

    if user_selected_lang:
        videourl_payload["selectedLanguage"] = user_selected_lang

    # =====================================================
    # VIDEOURL CALL
    # =====================================================

    url = (
        f"{BASE_URL}/{version}/{cluster}/ENG/{platform}/IN/MH/"
        f"CONTENT/VIDEOURL/VOD/{contentId}?audio={audio}"
    )

    response = call_videourl_api(
        url,
        headers,
        videourl_payload
    )

    transaction_id = response.headers.get("X-avs-transactionId")

    response_json = {}
    result_obj = {}

    if response.status_code == 200:
        response_json = response.json()
        result_obj = response_json.get("resultObj", {})

    video_url = result_obj.get("videoURL")
    selected_language = result_obj.get("selectedLanguage")
    supported_audio = result_obj.get("supportedAudioLanguages")
    audio_languages = result_obj.get("audioLanguages")
    multi_audio_track = result_obj.get("multiAudioTrack")

    # =====================================================
    # ✅ NEW CHANGE: Version-based fields
    # =====================================================

    original_language = "NOT_FOUND"
    state_language = "NOT_FOUND"

    try:
        if float(version) >= 5.0:
            original_language = result_obj.get("originalLanguage", "NOT_FOUND")
            state_language = result_obj.get("stateLanguage", "NOT_FOUND")
    except:
        original_language = "NOT_FOUND"
        state_language = "NOT_FOUND"

    # =====================================================
    # TEST STATUS
    # =====================================================

    if response.status_code != 200:
        test_status = f"FAIL_STATUS_{response.status_code}"
    elif not video_url:
        test_status = "FAIL_NO_VIDEOURL"
    elif test_type == "NEGATIVE" and video_url:
        test_status = "FAIL_UNEXPECTED_FALLBACK"
    else:
        test_status = "PASS"

    # =====================================================
    # STORE RESULTS
    # =====================================================

    results.append({
        "Execution_Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Content_Label": content_label,
        "Test_Case": test_name,
        "Test_Type": test_type,
        "Cluster": cluster,
        "Version": version,
        "Platform": platform,
        "ContentId": contentId,
        "Audio_Param": audio,
        "DeeplinkLang": deeplinkLang,
        "PinnedLang": pinnedLang,
        "UserPreference_Req_Body": user_pref_request_body,
        "VideoURL_Request_Body": format_data(videourl_payload),
        "Request_URL": url,
        "StatusCode": response.status_code,
        "TransactionId": transaction_id,
        "videoURL": video_url or "NOT_FOUND",
        "selectedLanguage_in_Response": format_data(selected_language),
        "supportedAudioLanguages": format_data(supported_audio),
        "audioLanguages": format_data(audio_languages),
        "multiAudioTrack": format_data(multi_audio_track),

        # ✅ NEW FIELDS ADDED IN EXCEL
        "originalLanguage": format_data(original_language),
        "stateLanguage": format_data(state_language),

        "Full_Response": format_data(response_json),
        "Test_Status": test_status
    })


# =====================================================
# ================= TEST DEFINITIONS ==================
# =====================================================

@pytest.mark.parametrize("content_label,content_list", ALL_CONTENT)
@pytest.mark.parametrize("cluster", clusters)
@pytest.mark.parametrize("version", versions)
@pytest.mark.parametrize("platform", platforms)
def test_all_scenarios(content_label, content_list,
                       cluster, version, platform):

    for contentId in content_list:

        execute_test(content_label,
                     "Without Any Language Parameter",
                     cluster, version, platform, contentId)

        for audio in audios:
            execute_test(content_label, "Only Audio",
                         cluster, version, platform, contentId,
                         audio=audio)

        for deeplink in deeplinkLangs:
            execute_test(content_label, "Only Deeplink",
                         cluster, version, platform, contentId,
                         deeplinkLang=deeplink)

        for pinned in pinnedLangs:
            execute_test(content_label, "Only Pinned",
                         cluster, version, platform, contentId,
                         pinnedLang=pinned)

        for audio in audios:
            for deeplink in deeplinkLangs:
                for pinned in pinnedLangs:
                    execute_test(content_label,
                                 "Audio + Deeplink + Pinned Together",
                                 cluster, version, platform, contentId,
                                 audio=audio,
                                 deeplinkLang=deeplink,
                                 pinnedLang=pinned)

        execute_test(content_label, "Only User Selected Language",
                     cluster, version, platform, contentId)

        execute_test(content_label, "Invalid Audio",
                     cluster, version, platform, contentId,
                     audio="ACD_PR",
                     test_type="NEGATIVE")

        execute_test(content_label, "Invalid Deeplink",
                     cluster, version, platform, contentId,
                     deeplinkLang="ACD_PR",
                     test_type="NEGATIVE")

        execute_test(content_label, "Invalid Pinned",
                     cluster, version, platform, contentId,
                     pinnedLang="ACD_AD",
                     test_type="NEGATIVE")


# =====================================================
# ================= EXCEL REPORT ======================
# =====================================================

@pytest.fixture(scope="session", autouse=True)
def generate_excel():
    yield
    if results:
        os.makedirs("reports", exist_ok=True)
        df = pd.DataFrame(results)
        file_path = os.path.join("reports", "VideoURL_Output.xlsx")
        df.to_excel(file_path, index=False)
        print("\n✅ Excel Generated:", file_path)
