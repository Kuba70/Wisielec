import time
from core.enginers import HangmanEngine

#     <---- TO PISALO AI  ----> 
def print_state(engine: HangmanEngine, step_label: str) -> None:
    masked = " ".join(
        char if (char == " " or char in engine.guessed_letters) else "_"
        for char in engine.secret_word
    )
    print(f"[{step_label}]")
    print(f"  Hasło:     {masked}")
    print(f"  Życia:     {engine.lives_left}/{engine.max_live}")
    print(f"  Trafione:  {sorted(engine.guessed_letters)}")
    print(f"  Pudła:     {sorted(engine.missed_letters)}")
    print(f"  Status:    {engine.get_status()} | Wynik: {engine.score} pkt")
    print("-" * 45)


def run_simulation(title: str, word: str, moves: list[str], delay: float = 0.0) -> None:
    print(f"\n=== {title} (hasło: '{word}') ===\n")
    engine = HangmanEngine(max_live=3)
    engine.start_game(word)

    for move in moves:
        if delay:
            time.sleep(delay)
        hit = engine.guess(move)
        print_state(engine, f"Ruch: '{move}' -> zwróciło {hit}")

    print(f"KONIEC -> Status: {engine.get_status()}, Finalny score: {engine.score} pkt\n")


if __name__ == "__main__":
    # 1. Scenariusz: WYGRANA (z testem małej litery, spacji, pudła i ruchu po wygranej)
    run_simulation(
        title="SCENARIUSZ 1: WYGRANA",
        word="KOT PIES",
        moves=["k", "x", "o", "x", "t", "p", "i", "e", "s", "z"],  # 'x' powtórzony, 'z' po wygranej
        delay=0.3,  # sztuczne opóźnienie, żeby czas nie wynosił 0.000s
    )

    # 2. Scenariusz: PRZEGRANA (z dwoma trafieniami, żeby sprawdzić punkty pocieszenia)
    run_simulation(
        title="SCENARIUSZ 2: PRZEGRANA",
        word="PROGRAMOWANIE",
        moves=["a", "o", "z", "y", "q"],  # 3 błędy z max_lives=3 -> loss
        delay=0.2,
    )