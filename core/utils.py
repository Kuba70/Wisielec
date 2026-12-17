
POLISH_ALPHABET = set("AĄBCĆDEĘFGHIJKLŁMNŃOÓPQRSŚTUVWXYZŹŻ")


def is_valid_letter(letter : str) -> bool:

    if not isinstance(letter, str) or len(letter) != 1:
        return False

    return letter.strip().upper() in POLISH_ALPHABET

def format_time(seconds: float) -> str:

    total_seconds = max(0, int(seconds))
    minutes = total_seconds // 60
    secs = total_seconds % 60
    return f"{minutes:02d}:{secs:02d}"


