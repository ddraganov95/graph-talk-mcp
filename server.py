import os

from mcp.server.mcpserver import MCPServer
from dotenv import load_dotenv
from graph_talk.response_cleaner import clean_response
from graph_talk.response_cleaner import extract_item_ids
from graph_talk.http_client import get
from graph_talk.http_client import follow_link
from graph_talk.resource_client import get_resource_collection



load_dotenv()

mcp = MCPServer("Graph Talk")


@mcp.tool()
def health_check() -> str:
    """Check whether the Graph Talk MCP server is running."""
    return "Graph Talk MCP server is running"

@mcp.tool()
def find_person_id(client_number: str) -> str:
    """Find a Graph Talk person by client number and return the person's internal ID."""

    data = get(
        "persons",
        params={
            "person:client_number": client_number
        },
    )

    if data.get("error"):
        return (
            f"Graph Talk request failed: "
            f"{data.get('status_code', '')} {data.get('message', '')}"
        )

    ids = extract_item_ids(data)

    if not ids:
        return f"No person found for client number {client_number}"

    return ids[0]

@mcp.tool()
def get_person_resource(person_id: str) -> dict:
    """
    Get general information and discover related resources for a Graph Talk person.

    Input:
    - person_id: Internal Graph Talk person ID, for example ID-xxxx.
      Do not pass a client number. Use find_person_id first when only the
      client number is available.

    Returns:
    - data: General person information with enum codes converted to
      human-readable display values.
    - links: Navigation to related Graph Talk resources.

    Use the returned links to determine which related resource contains
    information not present in data.
    """
    data = get(f"persons/{person_id}")

    if data.get("error"):
        return data

    return clean_response(data)
@mcp.tool()
def get_person_driving_licences(person_id: str) -> list[dict]:
    """
    Get all driving licences registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/driving_licences"
    )


@mcp.tool()
def get_person_postal_addresses(person_id: str) -> list[dict]:
    """
    Get all postal addresses registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/postal_addresses"
    )


@mcp.tool()
def get_person_email_addresses(person_id: str) -> list[dict]:
    """
    Get all email addresses registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/e_mail_addresses"
    )


@mcp.tool()
def get_person_phone_addresses(person_id: str) -> list[dict]:
    """
    Get all phone numbers registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/phone_addresses"
    )


@mcp.tool()
def get_person_bank_accounts(person_id: str) -> list[dict]:
    """
    Get all bank accounts registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.

    Returned bank-account resources may contain navigation links to
    additional bank-account subresources.
    """
    return get_resource_collection(
        f"persons/{person_id}/bank_accounts"
    )


@mcp.tool()
def get_person_identity_documents(person_id: str) -> list[dict]:
    """
    Get all identity documents registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/identity_documents"
    )


@mcp.tool()
def get_person_family_members(person_id: str) -> list[dict]:
    """
    Get all family members registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/family_members"
    )


@mcp.tool()
def get_person_occupations(person_id: str) -> list[dict]:
    """
    Get all occupations/member situations registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/occupations"
    )


@mcp.tool()
def get_person_social_security_ids(person_id: str) -> list[dict]:
    """
    Get all social security identifiers registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/social_security_i_ds"
    )


@mcp.tool()
def get_person_household_taxes(person_id: str) -> list[dict]:
    """
    Get all household tax resources registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/household_taxes"
    )


@mcp.tool()
def get_person_supervision_periods(person_id: str) -> list[dict]:
    """
    Get all supervision periods registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/supervision_periods"
    )


@mcp.tool()
def get_person_assets_freeze_periods(person_id: str) -> list[dict]:
    """
    Get all assets-freeze periods registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/assets_freeze_periods"
    )


@mcp.tool()
def get_person_extension_elements(person_id: str) -> list[dict]:
    """
    Get all extension elements registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/extension_elements"
    )


@mcp.tool()
def get_person_info_sheets(person_id: str) -> list[dict]:
    """
    Get all information sheets registered for a Graph Talk person.

    Requires the internal Graph Talk person ID.
    If only a client number is known, call find_person_id first.
    """
    return get_resource_collection(
        f"persons/{person_id}/person_info_sheets"
    )

@mcp.tool()
def get_person_main_detail(main_detail_link: str) -> dict:
    """
    Get the main detailed information for a Graph Talk person.

    Use the cscaia:main_detail link returned by get_person_resource.

    Main details contain additional person-specific information and
    identifiers not available in the general person resource.
    """

    data = follow_link(main_detail_link)

    if data.get("error"):
        return data

    return clean_response(data)

if __name__ == "__main__":
    mcp.run()
    #print(find_person_id("14144051"))