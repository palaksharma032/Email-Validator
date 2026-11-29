import string

MIN_EMAIL_LENGTH = 6
MAX_EMAIL_LENGTH = 254
MAX_LOCAL_LENGTH = 64
MAX_LABEL_LENGTH = 63

LETTERS = set(string.ascii_letters)
DIGITS = set(string.digits)

LOCAL_ALLOWED = LETTERS | DIGITS | set("._+-")
LABEL_ALLOWED = LETTERS | DIGITS | {"-"}

QUIT_WORDS = {"q", "quit", "exit"}


def check_local_part(local: str) -> str | None:
    if not local:
        return "nothing before '@'"
    if len(local) > MAX_LOCAL_LENGTH:
        return f"part before '@' is too long (max {MAX_LOCAL_LENGTH} characters)"
    if local[0] not in LETTERS | DIGITS:
        return "must start with a letter or a digit"
    if local.endswith("."):
        return "part before '@' cannot end with a dot"
    if ".." in local:
        return "consecutive dots are not allowed"

    for ch in local:
        if ch not in LOCAL_ALLOWED:
            return f"invalid character '{ch}' (allowed: letters, digits, . _ + -)"

    return None


def check_domain(domain: str) -> str | None:
    if not domain:
        return "nothing after '@'"
    if "." not in domain:
        return "domain must contain a dot, like 'example.com'"
    if ".." in domain:
        return "consecutive dots are not allowed"

    labels = domain.split(".")

    for label in labels:
        if not label:
            return "domain cannot start or end with a dot"
        if len(label) > MAX_LABEL_LENGTH:
            return f"domain part '{label[:10]}...' is too long"
        if label.startswith("-") or label.endswith("-"):
            return "domain parts cannot start or end with a hyphen"
        for ch in label:
            if ch not in LABEL_ALLOWED:
                return f"invalid character '{ch}' in domain (allowed: letters, digits, -)"

    extension = labels[-1]
    if len(extension) < 2 or not all(ch in LETTERS for ch in extension):
        return "domain extension must be at least 2 letters (like .com or .in)"

    return None


def validate_email(email: str) -> tuple[bool, str]:
    email = email.strip()

    if not email:
        return False, "Email cannot be empty"
    if len(email) < MIN_EMAIL_LENGTH:
        return False, "Email is too short"
    if len(email) > MAX_EMAIL_LENGTH:
        return False, f"Email is too long (max {MAX_EMAIL_LENGTH} characters)"
    if any(ch.isspace() for ch in email):
        return False, "Email cannot contain spaces"
    if email.count("@") != 1:
        return False, "Email must contain exactly one '@'"

    local, domain = email.split("@")

    error = check_local_part(local)
    if error:
        return False, f"Invalid Email: {error}"

    error = check_domain(domain)
    if error:
        return False, f"Invalid Email: {error}"

    return True, "Valid Email"


def main() -> None:
    print("=" * 40)
    print("        EMAIL VALIDATOR")
    print("=" * 40)
    print("Type an email to check it.")
    print("Type 'q' to quit.\n")

    while True:
        email = input("Enter your email: ")

        if email.strip().lower() in QUIT_WORDS:
            print("Goodbye!")
            break

        is_valid, message = validate_email(email)
        icon = "✅" if is_valid else "❌"
        print(f"{icon} {message}\n")


if __name__ == "__main__":
    main()