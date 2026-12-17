from urllib.parse import unquote
import pyperclip


def decode_url_to_clipboard(encoded_str: str) -> str:
    """Перетворює percent-encoded URL у читабельний рядок і копіює в буфер обміну."""
    plain_url = unquote(encoded_str)
    pyperclip.copy(plain_url)
    return plain_url


def main() -> None:
    user_input = input("Введіть закодоване посилання: ").strip()
    if not user_input:
        user_input = (
            "https://uk.wikipedia.org/wiki/"
            "%D0%A8%D1%82%D1%83%D1%87%D0%BD%D0%B8%D0%B9_"
            "%D1%96%D0%BD%D1%82%D0%B5%D0%BB%D0%B5%D0%BA%D1%82"
        )
        print(f"Використано приклад за замовчуванням:\n{user_input}")

    plain_url = decode_url_to_clipboard(user_input)
    print("\nДекодоване посилання:")
    print(plain_url)
    print("\nПосилання скопійовано у буфер обміну!")


if __name__ == "__main__":
    main()
