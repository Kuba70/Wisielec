import pygame
import pygame_gui
from core.database import Database
from core.enginers import HangmanEngine
from ui.UIapi import ScreenManager

def main():
   
    db = Database()
    ui = ScreenManager()
    en = HangmanEngine()

    category = db.get_categories()
    top_scores = db.top_winners()

    ui.build_menu_view(categories=category, top_scores=top_scores)
    ui.build_game_over_view()
    ui.build_game_view()
    ui.hide_all()

    ui.to_switch("Menu")

    running = True
    time_on = False
    while running:
        time = ui.tick()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            event_result = ui.handle_event(event=event)

            #obsluga zmiany okien 
            if event_result is not None:
                if "Game" in event_result:
                    category = event_result[0]
                    word = db.random_word(category=category)
                    en.start_game(secret_word=word)

                    maked_word = en.get_masked_word()

                    ui.to_switch("Game")
                    ui.new_game(category=category, maked_word=maked_word)
                    time_on = True

                    status = en.get_status()
                  

                elif event_result == "Menu":
                    ui.to_switch("Menu")
                    time_on = False

                elif event_result == "GameOver":
                    ui.to_switch("GameOver")
                    time_on = False

                #obsluga odpowiedzi w game

                if "answer" in event_result:
                    answer = event_result[1]

                    is_correct =en.guess(answer=answer)
                    print(is_correct, word)
                    status = en.get_status()
                    print(status)
                    maked_word = en.get_masked_word()
                    errors = en.get_errors()
                    ui.update_game(maked_word=maked_word, last_letter=answer, is_correct=is_correct, errors=errors)
                    
                if status is not None:
                    scores = en.calculate_score()
            
                    ui.to_switch("GameOver")
                    ui.update_result(status=status, scores=scores)
                    time_on = False
    
                

                if "Menu" in event_result and status is not None:
                    nick = event_result[1]
                    db.add_result_to_database(nick=nick, score=scores)
                    top_scores = db.top_winners()
                    ui.to_switch("Menu")
                    ui.update_score_table(top_scores=top_scores)

                    time_on = False
                    status = None

                    


                

        if time_on:
            game_time = en.get_time()
            ui.update_time(time=game_time)
       
        ui.gui_manager.update(time)
        ui.screen.fill((20, 24, 30))
        ui.draw()
        ui.gui_manager.draw_ui(ui.screen)
        pygame.display.flip()

    ui.quit()


if __name__ == "__main__":
    main()



