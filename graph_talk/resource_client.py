from graph_talk.http_client import get
from graph_talk.response_cleaner import clean_response, extract_item_ids


def get_resource_collection(resource_path: str) -> list[dict]:
    """
    Get all resources from a Graph Talk collection.

    The collection response is used to extract item IDs.
    Each item is then fetched individually and cleaned.
    """

    collection = get(resource_path)

    if collection.get("error"):
        return [collection]

    item_ids = extract_item_ids(collection)

    resources = []

    for item_id in item_ids:
        data = get(f"{resource_path}/{item_id}")

        if data.get("error"):
            resources.append(data)
            continue

        resources.append(clean_response(data))

    return resources