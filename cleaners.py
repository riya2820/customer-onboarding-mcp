from datetime import datetime

BLANKS = {"", "n/a", "na", "null", "none", "-"}
COUNTRIES = {
    "usa": "US",
    "Canada": "CA",
    "United States": "US"
}


def clean_text(v: str) -> str | None: # trim spaces 
    if v.strip() in BLANKS:
        return None
    else:
        return v.strip()


def clean_email(v: str) -> str | None: # trim+lowercase DATA@NORTHPEAK.CO " -> "data@northpeak.co"
    cleaned = clean_text(v)
    if cleaned is None:
        return None 
    return cleaned.lower()


def parse_money(v: str) -> float | None: # turn to float $4,200.00 -> 4200.0
    result = ""
    for char in v:
        if char.isdigit() or char == ".":
            result += char
        elif char == "$" or char == ",":
            continue
        else:
            raise ValueError 
        
    return float(int(result))
            


def parse_us_date(v: str) -> str | None: # MM/DD/YYYY -> YYYY-MM-DD
    cleaned = clean_text(v)
    if cleaned is None:
        return None
    return datetime.strptime(cleaned, "%m/%d/%Y").strftime("%Y-%m-%d")


def clean_country(v: str) -> str | None: # convert to 2 letter code for each country 
    cleaned = clean_text(v)
    if not COUNTRIES[cleaned]:
        return None
    return COUNTRIES[cleaned]