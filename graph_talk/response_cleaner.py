def extract_item_ids(data: dict) -> list[str]:
    items = data.get("_links", {}).get("item", [])

    if isinstance(items, dict):
        items = [items]

    ids = []

    for item in items:
        href = item.get("href")

        if href:
            ids.append(href.rstrip("/").split("/")[-1])

    return ids
def clean_response(data: dict) -> dict:
    enum_values = extract_enum_labels(data)

    resource = extract_resource_data(data)
    resource = apply_enum_labels(resource, enum_values)

    links = clean_links(data)

    return {
        "data": resource,
        "links": links,
    }

def extract_enum_labels(data: dict) -> dict:
    enum_labels = {}

    properties = data.get("_options", {}).get("properties", {})

    for field_name, field_schema in properties.items():
        for option in field_schema.get("oneOf", []):
            title = option.get("title")

            if not title:
                continue

            for enum_value in option.get("enum", []):
                enum_labels[(field_name, enum_value)] = title

    return enum_labels

IGNORED_LINKS = {
    "self",
    "up",
    "type",
    "collection",
    "curies",
    "via",
}


def clean_links(data: dict) -> dict:
    clean = {}

    for name, link in data.get("_links", {}).items():
        if name in IGNORED_LINKS:
            continue

        if not isinstance(link, dict):
            continue

        href = link.get("href")

        if href:
            clean[name] = href

    return clean

def extract_resource_data(data: dict) -> dict:
    ignored_sections = {
        "_links",
        "_options",
        "_embedded",
    }

    return {
        key: value
        for key, value in data.items()
        if key not in ignored_sections
    }

def apply_enum_labels(resource: dict, enum_values: dict) -> dict:
    return {
        key: enum_values.get((key, value), value)
        for key, value in resource.items()
    }