import json

from dotenv import load_dotenv

load_dotenv()

from graph_talk.http_client import get, follow_link
from graph_talk.resource_client import get_resource_collection
from graph_talk.response_cleaner import clean_response


TEST_CLIENT_NUMBER = "14144051"
TEST_PERSON_ID = "ID-wJsQCHlZQ"

import os
MAIN_DETAIL_URL = (
    f"{os.environ['GRAPH_TALK_BASE_URL']}/persons/{TEST_PERSON_ID}"
    "/person_details/ID-apRYyBSDO"
)



passed = 0
failed = 0


def run_test(name, test_function):
    global passed, failed

    print(f"\n--- {name} ---")

    try:
        test_function()
        print("PASS")
        passed += 1

    except Exception as e:
        print(f"FAIL: {type(e).__name__}: {e}")
        failed += 1


def print_json(label, data):
    print(f"\n{label}:")
    print(json.dumps(data, indent=2, ensure_ascii=False))


# --------------------------------------------------
# Search person by client number
# --------------------------------------------------

def test_person_search():
    data = get(
        "persons",
        params={
            "person:client_number": TEST_CLIENT_NUMBER
        },
    )

    assert "error" not in data, data
    assert data["_count"] == 1

    item = data["_links"]["item"]

    assert (
        item["summary"]["person:client_number"]
        == TEST_CLIENT_NUMBER
    )

    href = item["href"]
    person_id = href.rstrip("/").split("/")[-1]

    assert person_id == TEST_PERSON_ID

    print(f"Client number: {TEST_CLIENT_NUMBER}")
    print(f"Person ID:     {person_id}")


# --------------------------------------------------
# GET person resource
# --------------------------------------------------

def test_person_get():
    person = get(f"persons/{TEST_PERSON_ID}")

    assert "error" not in person, person

    assert person["person:client_number"] == TEST_CLIENT_NUMBER
    assert person["person:first_name"] == "Drago"
    assert person["person:last_name"] == "TEST MCP"
    assert person["person:birth_date"] == "2001-01-01"

    print("Person:")
    print(f"  Client number: {person['person:client_number']}")
    print(f"  First name:    {person['person:first_name']}")
    print(f"  Last name:     {person['person:last_name']}")
    print(f"  Birth date:    {person['person:birth_date']}")


# --------------------------------------------------
# Driving licences collection
# --------------------------------------------------

def test_driving_licences():
    driving_licences = get_resource_collection(
        f"persons/{TEST_PERSON_ID}/driving_licences"
    )

    assert isinstance(driving_licences, list)
    assert len(driving_licences) == 2

    for licence in driving_licences:
        assert "data" in licence
        assert "links" in licence

    licence_ids = [
        licence["data"]["driving_category_info:license_id"]
        for licence in driving_licences
    ]

    assert "123123123" in licence_ids
    assert "1231667788" in licence_ids

    licence_categories = [
        licence["data"]["driving_category_info:license_category"]
        for licence in driving_licences
    ]

    assert "B1" in licence_categories
    assert "D1E" in licence_categories

    print(f"Resources returned: {len(driving_licences)}")
    print(f"Licence IDs:        {licence_ids}")
    print(f"Categories:         {licence_categories}")

    print_json("Cleaned driving licence resources", driving_licences)


# --------------------------------------------------
# Empty postal addresses collection
# --------------------------------------------------

def test_postal_addresses():
    postal_addresses = get_resource_collection(
        f"persons/{TEST_PERSON_ID}/postal_addresses"
    )

    assert isinstance(postal_addresses, list)
    assert postal_addresses == []

    print(f"Postal addresses returned: {len(postal_addresses)}")
    print_json("Postal address resources", postal_addresses)


# --------------------------------------------------
# Follow full non-DD link: main detail
# --------------------------------------------------

def test_main_detail_follow_link():
    main_detail = follow_link(MAIN_DETAIL_URL)

    assert "error" not in main_detail, main_detail
    assert isinstance(main_detail, dict)
    assert len(main_detail) > 0

    print(f"Main detail URL: {MAIN_DETAIL_URL}")
    print(f"Raw fields returned: {len(main_detail)}")

    cleaned_main_detail = clean_response(main_detail)

    assert "data" in cleaned_main_detail
    assert "links" in cleaned_main_detail

    assert isinstance(cleaned_main_detail["data"], dict)
    assert isinstance(cleaned_main_detail["links"], dict)

    print(
        f"Cleaned data fields: "
        f"{len(cleaned_main_detail['data'])}"
    )
    print(
        f"Navigation links:    "
        f"{len(cleaned_main_detail['links'])}"
    )

    print_json("Cleaned main detail", cleaned_main_detail)


# --------------------------------------------------
# Run tests
# --------------------------------------------------

run_test(
    "Search person by client number",
    test_person_search,
)

run_test(
    "GET person resource",
    test_person_get,
)

run_test(
    "GET driving licence collection",
    test_driving_licences,
)

run_test(
    "GET empty postal address collection",
    test_postal_addresses,
)

run_test(
    "Follow main_detail full URL",
    test_main_detail_follow_link,
)


# --------------------------------------------------
# Summary
# --------------------------------------------------

total = passed + failed

print("\n====================")
print("TEST SUMMARY")
print("====================")
print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Total:  {total}")
print("====================")

if failed == 0:
    print("ALL TESTS PASSED")
else:
    print(f"{failed} TEST(S) FAILED")