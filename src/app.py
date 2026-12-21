def greet(name: str) -> str:
    """Return a friendly greeting."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Name must not be empty")
    return f"Hello, {cleaned_name}!"


if __name__ == "__main__":
    print(greet("GitHub Actions"))
