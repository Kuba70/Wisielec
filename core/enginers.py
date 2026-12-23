import time
from core.utils import is_valid_letter

class HangmanEngine:
    def __init__(self, max_live=7):
        self.max_live = max_live
        self.secret_word = ""
        self.lives_left = max_live
        self.guessed_letters = set()
        self.missed_letters = set()
        self.start_time = 0.0
        self.end_time = None
        self.score = None

    def start_game(self, secret_word):
        self.secret_word = secret_word.strip().upper()
        self.start_time = time.time()
        self.lives_left = self.max_live
        self.guessed_letters = set()
        self.missed_letters = set()
        self.end_time = None
        self.score = None

    
    def guess(self, answer):
        normalized = answer.strip().upper()

        if not self._guess_proces(normalized):
            return None
        
        find_word_idx = self._find_word_idx(normalized)

        if not find_word_idx: 
            self._handle_miss(normalized)
            return False
        
        else:
            self._handle_hit(normalized)
            return True
            

    def _handle_hit(self, letters: str) -> None:
        self.guessed_letters.add(letters)

        if self._is_won():
            self._game_stop()
            
    
    def _handle_miss(self, letter: str) -> None:
        self.missed_letters.add(letter)
        self.lives_left -= 1
        if self._is_lose():
            self._game_stop()
            #musze jakos przekazac innym funkcja ze przegralem

    def _is_won(self):
        return set(self.secret_word.replace(" ", "")) == self.guessed_letters
    
    def _is_lose(self):
        return self.lives_left <= 0   # <---     jakby cos bylo nie tak to tutaj jest blad !!!
    
    def _game_stop(self):
        self.end_time = time.time()
        self.score = self.calculate_score()


    def _find_word_idx(self, normalized_answer):
        return [idx for idx, char in enumerate(self.secret_word) if char == normalized_answer]


    #sprawdza czy litera jest poprawna i czy byla wykorzystana
    def _guess_proces(self, normalized_answer):
        return (  
            is_valid_letter(normalized_answer) and
            normalized_answer not in self.guessed_letters and
            normalized_answer not in self.missed_letters and 
            self.get_status() is  None 
        )

    def calculate_score(self) -> int:
        letter_guessed = sum(
            1 for c in self.guessed_letters
        )
        letter_in_word = sum(
            1 for c in set(self.secret_word) if c != " "
        )

        time = self.end_time - self.start_time
        
        # wzor to liczba liter w slowie / liczba odgatnietych liter * stala skarana / czas * pozostale zycia + 1
        return int((letter_guessed/letter_in_word) * (2000 / max(1, time)) * (self.lives_left + 1))
    
    def get_status(self) -> str:
        if self._is_won():
            return "Wygrana"
        if self._is_lose():
            return "Przegrana"
        return None

    def get_masked_word(self):
        return "".join(
            char if char in self.guessed_letters else "_ " 
            for char in self.secret_word
            )

    def get_time(self):
        return f"{(time.time() - self.start_time):.1f}"
    
    def get_errors(self):
        return self.max_live - self.lives_left
