import re

UKR_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
UKR_RANK = {ch: idx for idx, ch in enumerate(UKR_ALPHABET)}


def _char_weight(ch: str) -> tuple[int, int]:
    """Повертає пріоритет символу: 0 — кирилиця (укр.), 1 — латиниця, 2 — інше."""
    low = ch.lower()
    if low in UKR_RANK:
        return (0, UKR_RANK[low])
    if "a" <= low <= "z":
        return (1, ord(low))
    return (2, ord(low))


def sort_key(token: str) -> tuple[int, list[tuple[int, int]]]:
    if not token:
        return (2, [])
    head_group = _char_weight(token[0])[0]
    body_weights = [_char_weight(ch) for ch in token]
    return (head_group, body_weights)


def order_tokens(token_list: list[str]) -> list[str]:
    """Сортує слова спершу за українським алфавітом, потім за латинським."""
    return sorted(token_list, key=sort_key)


def main() -> None:
    src_file = "text.txt"
    with open(src_file, "r", encoding="utf-8") as fh:
        raw_text = fh.read()

    print("=== Текст із файлу text.txt ===")
    print(raw_text)

    tokens = re.findall(r"[A-Za-zА-Яа-яІіЇїЄєҐґ]+(?:[-'’_][A-Za-zА-Яа-яІіЇїЄєҐґ]+)*", raw_text)
    ordered = order_tokens(tokens)

    print("\n=== Відсортовані слова (спочатку українські, потім латинські) ===")
    print(ordered)


if __name__ == "__main__":
    main()
