import requests


BASE_URL = "https://cat.eduroam.org/user/API.php"

LANG = "en"
DEVICE = "linux"

session = requests.Session()
session.headers.update(
    {
        "User-Agent": "eduroam-profile-research/1.0",
        "Accept": "application/json, */*",
    }
)


def query(action: str, lang: str = LANG, **params) -> dict:
    return {
        "action": action,
        "api_version": 2,
        "lang": LANG,
        **params,
    }


def api_request(query, timeout=10.0):
    """Call CAT API and return its data."""

    response = session.get(
        BASE_URL,
        params=query,
        timeout=timeout,
    )
    response.raise_for_status()
    return response
