def validate_name(name):
    return isinstance(name, str) and bool(name.strip())


def validate_age(age):
    return type(age) == int and 18 <= age <= 60


# Test cases
if __name__ == "__main__":
    print(validate_name("Manasi"))
    print(validate_name(" "))
    print(validate_age(21))
    print(validate_age(-5))
    print(validate_age("21"))