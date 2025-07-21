# main.py
import pygame as p
from engine import GameState, Move
import ui

import utils.transport
import utils.session
def main():
    p.init()
    screen = p.display.set_mode((ui.WIDTH, ui.HEIGHT))
    p.display.set_caption("Chess")
    clock = p.time.Clock()
    screen.fill(p.Color("white"))
    gs = GameState()
    valid_moves = gs.get_valid_moves()
    move_made = False
    animate = False
    selected_sq = ()
    player_clicks = []
    ui.load_images()
    running = True
    game_over = False

    while running:
        for e in p.event.get():
            if e.type == p.QUIT:
                running = False
            elif e.type == p.MOUSEBUTTONDOWN:
                if not game_over:
                    location = p.mouse.get_pos()
                    col = location[0] // ui.SQ_SIZE
                    row = location[1] // ui.SQ_SIZE
                    if selected_sq == (row, col):
                        selected_sq = ()
                        player_clicks = []
                    else:
                        selected_sq = (row, col)
                        player_clicks.append(selected_sq)
                    if len(player_clicks) == 2:
                        move = Move(player_clicks[0], player_clicks[1], gs.board)
                        for i in range(len(valid_moves)):
                            if move == valid_moves[i]:
                                gs.make_move(valid_moves[i])
                                move_made = True
                                selected_sq = ()
                                player_clicks = []
                        if not move_made:
                            player_clicks = [selected_sq]
            elif e.type == p.KEYDOWN:
                if e.key == p.K_z:
                    gs.undo_move()
                    move_made = True
                if e.key == p.K_r:
                    gs = GameState()
                    valid_moves = gs.get_valid_moves()
                    selected_sq = ()
                    player_clicks = []
                    move_made = False
                    game_over = False

        if move_made:
            valid_moves = gs.get_valid_moves()
            move_made = False

        ui.draw_game_state(screen, gs, valid_moves, selected_sq)

        if gs.checkmate:
            game_over = True
            text = "Black wins by Checkmate" if gs.white_to_move else "White wins by Checkmate"
            ui.draw_game_over(screen, text)
        elif gs.stalemate:
            game_over = True
            ui.draw_game_over(screen, "Stalemate")

        clock.tick(ui.MAX_FPS)
        p.display.flip()

if __name__ == "__main__":
    main()
