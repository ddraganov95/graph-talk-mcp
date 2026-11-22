import os

import httpx


BASE_URL = os.environ["GRAPH_TALK_BASE_URL"]
API_KEY = os.environ["GRAPH_TALK_API_KEY"]
USERNAME = os.environ["GRAPH_TALK_USERNAME"]

HEADERS = {
    "X-Api-Key": API_KEY,
    "X-Auth-Username": USERNAME,
}


def _get_url(url: str, params: dict | None = None) -> dict:
    try:
        response = httpx.get(
            url,
            headers=HEADERS,
            params=params,
            timeout=10.0,
        )

        response.raise_for_status()

        return response.json()

    except httpx.HTTPStatusError as e:
        return {
            "error": True,
            "status_code": e.response.status_code,
            "message": e.response.text[:500],
        }

    except httpx.RequestError as e:
        return {
            "error": True,
            "message": str(e),
        }


def get(resource: str, params: dict | None = None) -> dict:
    url = f"{BASE_URL}/{resource.lstrip('/')}"
    return _get_url(url, params)


def follow_link(url: str, params: dict | None = None) -> dict:
    return _get_url(url, params)