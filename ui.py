# ui.py
import pygame as p

WIDTH = HEIGHT = 512
DIMENSION = 8
SQ_SIZE = HEIGHT // DIMENSION
MAX_FPS = 15
IMAGES = {}

def load_images():
    pieces = ["wp", "bp", "wr", "br", "wn", "bn", "wb", "bb", "wq", "bq", "wk", "bk"]
    for piece in pieces:
        IMAGES[piece] = p.transform.scale(p.image.load(f"{piece}.png"), (SQ_SIZE, SQ_SIZE))

def draw_game_state(screen, gs, valid_moves, selected_sq):
    draw_board(screen)
    highlight_squares(screen, gs, valid_moves, selected_sq)
    draw_pieces(screen, gs.board)

def draw_board(screen):
    colors = [p.Color("white"), p.Color("gray")]
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            color = colors[(r + c) % 2]
            p.draw.rect(screen, color, p.Rect(c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE))

def draw_pieces(screen, board):
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            piece = board[r][c]
            if piece != "--":
                screen.blit(IMAGES[piece], p.Rect(c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE))

def highlight_squares(screen, gs, valid_moves, selected_sq):
    if selected_sq:
        r, c = selected_sq
        if gs.board[r][c] != "--":
            s = p.Surface((SQ_SIZE, SQ_SIZE))
            s.set_alpha(100)
            s.fill(p.Color("blue"))
            screen.blit(s, (c * SQ_SIZE, r * SQ_SIZE))
            s.fill(p.Color("yellow"))
            for move in valid_moves:
                if move.start_row == r and move.start_col == c:
                    screen.blit(s, (move.end_col * SQ_SIZE, move.end_row * SQ_SIZE))
                    
def draw_game_over(screen, text):
    font = p.font.SysFont("Arial", 36, True, False)
    text_obj = font.render(text, 0, p.Color("Black"))
    text_location = p.Rect(0, 0, WIDTH, HEIGHT).move(WIDTH // 2 - text_obj.get_width() // 2,
                                                      HEIGHT // 2 - text_obj.get_height() // 2)
    screen.blit(text_obj, text_location)
    text_obj = font.render(text, 0, p.Color("Red"))
    screen.blit(text_obj, text_location.move(2, 2))
