from cleaners import clean_text, clean_email, parse_money, parse_us_date, clean_country, get_transform, clean_row, ACME_MAPPING

def raises(fn, v):
    try:
        fn(v)
        return False
    except ValueError:
        return True


assert clean_text(" ops@x.io ") == "ops@x.io"
assert clean_text("N/A") is None
assert clean_text("   ") is None

assert clean_email(" DATA@NORTHPEAK.CO ") == "data@northpeak.co"
assert clean_email("") is None

assert parse_money("$4,200.00") == 4200.0
assert parse_money("$899.00") == 899.0
assert parse_money("N/A") is None
assert raises(parse_money, "abc")

assert parse_us_date("03/15/2024") == "2024-03-15"
assert parse_us_date("") is None
assert raises(parse_us_date, "13/05/2024")

assert clean_country("USA") == "US"
assert clean_country("usa") == "US"
assert clean_country("United States") == "US"
assert clean_country("Canada") == "CA"
assert raises(clean_country, "Narnia")

assert get_transform("clean_email")(" HI@X.CO ") == "hi@x.co"
assert raises(get_transform, "delete_everything")

good_row = {"Cust #": "A-1001", "Company": "Brightline Logistics",
            "Email": " ops@brightline.io ", "Monthly Rev": "$4,200.00",
            "Signed Up": "03/15/2024", "Country": "USA"}
record, errors = clean_row(good_row, ACME_MAPPING)
assert errors == []
assert record["mrr_usd"] == 4200.0
assert record["signup_date"] == "2024-03-15"

bad_row = dict(good_row, **{"Signed Up": "13/05/2024", "Country": "Narnia"})
record, errors = clean_row(bad_row, ACME_MAPPING)
assert len(errors) == 2
assert errors[0].startswith("signup_date")

print("🎉 All cleaners work")