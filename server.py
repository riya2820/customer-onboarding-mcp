from fastmcp import FastMCP
from pathlib import Path
import csv
from collections import Counter

mcp = FastMCP("customer-onboarding")
INCOMING = Path(__file__).parent / "data" / "incoming"


@mcp.tool
def get_target_schema() -> dict: 
    return {
        "external_id": "text, required",
        "company_name": "text, required",
        "contact_email": "email, required",
        "signup_date": "date YYYY-MM-DD, required",
    }


@mcp.tool
def list_incoming_files() -> list[str]: # list files waiting in incoming folder
    result = []
    for item in INCOMING.iterdir():
        if item.is_file():
            result.append(item.name)
    return sorted(result)


@mcp.tool
def read_file(filename: str) -> list[dict]:
    # Read a customer CSV and return one dict per row 
    result = []
    with open(safe_path(filename), mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            result.append(row)
    return result


@mcp.tool
def profile_source(filename: str) -> dict:
    # Summarize each column so a human/AI can see what the data looks like.
    rows = read_file(filename)
    columns = []

    for col in rows[0].keys():
        values = []  # reset for every column
        for row in rows:
            if row[col].strip():
                values.append(row[col].strip())
        counts = Counter(values)

        columns.append({
            "column": col,
            "fill_rate": round(len(values) / len(rows), 2),
            "distinct": len(counts),
            "samples": [value for value, _ in counts.most_common(3)],
        })

    return {"file": filename, "row_count": len(rows), "columns": columns}


def safe_path(filename: str) -> Path: # Return the full path to a file inside INCOMING
    path = (INCOMING / filename).resolve()
    if not path.is_relative_to(INCOMING.resolve()):  # outside the folder
        raise PermissionError(f"{filename} is outside the incoming folder")
    if not path.is_file():  # doesn't exist
        raise FileNotFoundError(f"{filename} not found")
    return path


if __name__ == "__main__":
    mcp.run()