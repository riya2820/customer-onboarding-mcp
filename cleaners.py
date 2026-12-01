from datetime import datetime

BLANKS = {"", "n/a", "na", "null", "none", "-"}

COUNTRIES = {
    "usa": "US",
    "Canada": "CA",
    "United States": "US"
}

TRANSFORMS = {
    "clean_text": clean_text,
    "clean_email": clean_email,
    "parse_money": parse_money,
    "parse_us_date": parse_us_date,
    "clean_country": clean_country,
}

ACME_MAPPING = {
    "external_id": {"source": "Cust #", "transform": "clean_text"},
    "company_name": {"source": "Company", "transform":"clean_text"},
    "contact_email":{"source": "Email", "transform": "clean_email"},
    "mrr_usd": {"source": "Monthly Rev", "transform":"parse_money"},
    "signup_date":{"source": "Signed Up", "transform":"parse_us_date"},
    "country":{"source": "Country", "transform":"clean_country"}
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


def get_transform(name: str):
    # look up a cleaner by name /unknown names raise error 
    if not TRANSFORMS[name]:
        raise ValueError
    return TRANSFORMS[name]

def clean_row(row: dict, mapping: dict) -> tuple[dict, list[str]]:
    # Returns -> (record, errors):
    # record: {field: clean value} for every field that worked
    # errors: one message per field that raised ValueError
    record = {}
    errors = []
    for field, rule in mapping.items():
        val = row[rule['source']]
        cleaner = get_transform(rule["transform"])
        try:
            record[field] = cleaner(val) # run transform function 
        except ValueError as e:
            errors.append(f"{field}: {val!r} {e}")
    return record, errors