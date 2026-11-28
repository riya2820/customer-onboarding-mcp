from cleaners import clean_text, clean_email, parse_money, parse_us_date, clean_country


def raises(fn, v):
    try:
        fn(v)
        return False
    except ValueError:
        return True


assert clean_text(" ops@x.io ") == "ops@x.io"
assert clean_text("N/A") is None
assert clean_text("   ") is None
print("✅ Problem 1")

assert clean_email(" DATA@NORTHPEAK.CO ") == "data@northpeak.co"
assert clean_email("") is None
print("✅ Problem 2")

assert parse_money("$4,200.00") == 4200.0
assert parse_money("$899.00") == 899.0
assert parse_money("N/A") is None
assert raises(parse_money, "abc")
print("✅ Problem 3")

assert parse_us_date("03/15/2024") == "2024-03-15"
assert parse_us_date("") is None
assert raises(parse_us_date, "13/05/2024")
print("✅ Problem 4")

assert clean_country("USA") == "US"
assert clean_country("usa") == "US"
assert clean_country("United States") == "US"
assert clean_country("Canada") == "CA"
assert raises(clean_country, "Narnia")
print("✅ Problem 5")

print("🎉 All cleaners work")