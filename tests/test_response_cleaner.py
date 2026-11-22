import json

from graph_talk.response_cleaner import clean_response
from graph_talk.response_cleaner import clean_response, extract_item_ids


with open("tests/responses/person_response.json", "r", encoding="utf-8") as file:
    raw_response = json.load(file)

cleaned = clean_response(raw_response)


# Enum codes should become display labels
assert cleaned["data"]["person:gender"] == "Féminin"
assert cleaned["data"]["person:marital_status"] == "Concubin(e)"
assert cleaned["data"]["person:person_title"] == "Mme"
assert cleaned["data"]["person:professional_status"] == "Inactif"


# Metadata should not remain in resource data
assert "_options" not in cleaned["data"]
assert "_links" not in cleaned["data"]
assert "_embedded" not in cleaned["data"]


# Useful Graph Talk links should remain
assert "person:postal_address_list" in cleaned["links"]
assert "cscaia:acceptance_folders" in cleaned["links"]


# Generic HAL links should be removed
assert "self" not in cleaned["links"]
assert "up" not in cleaned["links"]
assert "type" not in cleaned["links"]
assert "collection" not in cleaned["links"]
assert "curies" not in cleaned["links"]
assert "via" not in cleaned["links"]


print("Clean TEST PASS")

# Test multiple item ID extraction

with open(
    "tests/responses/driving_licences_response.json",
    "r",
    encoding="utf-8"
) as file:
    driving_licences_response = json.load(file)

driving_licence_ids = extract_item_ids(driving_licences_response)

assert len(driving_licence_ids) == 2

assert driving_licence_ids == [
    "ID-i1leg1Y4p",
    "ID-i1leg1Y4z",
]

print(
    f"PASS - extracted multiple driving licence IDs: "
    f"{driving_licence_ids}"
)