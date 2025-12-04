import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Constants
BOARD_SIZE = 8
SQUARE_SIZE = 80
SIDEBAR_WIDTH = 250
WINDOW_WIDTH = BOARD_SIZE * SQUARE_SIZE + SIDEBAR_WIDTH
WINDOW_HEIGHT = BOARD_SIZE * SQUARE_SIZE
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
LIGHT_BROWN = (240, 217, 181)
DARK_BROWN = (181, 136, 99)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)

# Piece constants
EMPTY = 0
RED_PIECE = 1
BLACK_PIECE = 2

class Piece:
    def __init__(self, color, is_king=False):
        self.color = color
        self.is_king = is_king
    
    def make_king(self):
        self.is_king = True
    
    def copy(self):
        return Piece(self.color, self.is_king)

class Board:
    def __init__(self):
        self.board = [[EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self.red_pieces = 12
        self.black_pieces = 12
        self.setup_board()
    
    def setup_board(self):
        # Place black pieces (top of board)
        for row in range(3):
            for col in range(BOARD_SIZE):
                if (row + col) % 2 == 1:
                    self.board[row][col] = Piece(BLACK_PIECE)
        
        # Place red pieces (bottom of board)
        for row in range(5, 8):
            for col in range(BOARD_SIZE):
                if (row + col) % 2 == 1:
                    self.board[row][col] = Piece(RED_PIECE)
    
    def get_piece(self, row, col):
        return self.board[row][col]
    
    def move_piece(self, start_row, start_col, end_row, end_col):
        piece = self.board[start_row][start_col]
        self.board[start_row][start_col] = EMPTY
        self.board[end_row][end_col] = piece
        
        # Check for king promotion
        if piece.color == RED_PIECE and end_row == 0:
            piece.make_king()
        elif piece.color == BLACK_PIECE and end_row == 7:
            piece.make_king()
    
    def remove_piece(self, row, col):
        piece = self.board[row][col]
        if piece != EMPTY:
            if piece.color == RED_PIECE:
                self.red_pieces -= 1
            else:
                self.black_pieces -= 1
        self.board[row][col] = EMPTY
    
    def get_valid_moves(self, row, col):
        piece = self.board[row][col]
        if piece == EMPTY:
            return []
        
        moves = []
        
        # Define directions based on piece type
        if piece.is_king:
            directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
        elif piece.color == RED_PIECE:
            directions = [(-1, -1), (-1, 1)]  # Red moves up
        else:
            directions = [(1, -1), (1, 1)]   # Black moves down
        
        # Check regular moves
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < BOARD_SIZE and 0 <= new_col < BOARD_SIZE:
                if self.board[new_row][new_col] == EMPTY:
                    moves.append((new_row, new_col))
        
        # Check jump moves
        jump_moves = self.get_jump_moves(row, col)
        moves.extend(jump_moves)
        
        return moves
    
    def get_jump_moves(self, row, col):
        piece = self.board[row][col]
        if piece == EMPTY:
            return []
        
        jump_moves = []
        
        # Define directions based on piece type
        if piece.is_king:
            directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
        elif piece.color == RED_PIECE:
            directions = [(-1, -1), (-1, 1)]
        else:
            directions = [(1, -1), (1, 1)]
        
        for dr, dc in directions:
            # Check if there's an opponent piece to jump over
            jump_row, jump_col = row + dr, col + dc
            if 0 <= jump_row < BOARD_SIZE and 0 <= jump_col < BOARD_SIZE:
                jumped_piece = self.board[jump_row][jump_col]
                if jumped_piece != EMPTY and jumped_piece.color != piece.color:
                    # Check if landing square is empty
                    land_row, land_col = jump_row + dr, jump_col + dc
                    if 0 <= land_row < BOARD_SIZE and 0 <= land_col < BOARD_SIZE:
                        if self.board[land_row][land_col] == EMPTY:
                            jump_moves.append((land_row, land_col))
        
        return jump_moves
    
    def make_move(self, start_row, start_col, end_row, end_col):
        # Check if it's a jump move
        if abs(end_row - start_row) == 2:
            # Remove jumped piece
            jumped_row = (start_row + end_row) // 2
            jumped_col = (start_col + end_col) // 2
            self.remove_piece(jumped_row, jumped_col)
        
        self.move_piece(start_row, start_col, end_row, end_col)
    
    def get_all_pieces(self, color):
        pieces = []
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self.board[row][col]
                if piece != EMPTY and piece.color == color:
                    pieces.append((row, col))
        return pieces
    
    def is_game_over(self):
        if self.red_pieces == 0 or self.black_pieces == 0:
            return True
        
        # Check if any player has no valid moves
        red_has_moves = False
        black_has_moves = False
        
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self.board[row][col]
                if piece != EMPTY:
                    moves = self.get_valid_moves(row, col)
                    if moves:
                        if piece.color == RED_PIECE:
                            red_has_moves = True
                        else:
                            black_has_moves = True
        
        return not red_has_moves or not black_has_moves
    
    def get_winner(self):
        if self.red_pieces == 0:
            return BLACK_PIECE
        elif self.black_pieces == 0:
            return RED_PIECE
        else:
            return None

def get_random_ai_move(board):
    all_moves = []
    pieces = board.get_all_pieces(BLACK_PIECE)
    for row, col in pieces:
        moves = board.get_valid_moves(row, col)
        for move in moves:
            all_moves.append(((row, col), move))
    
    if not all_moves:
        return None
    
    if random.random() < 0.3:  # 30% chance to skip move
        return None
    
    return random.choice(all_moves)
    all_moves = []
    pieces = board.get_all_pieces(BLACK_PIECE)
    
    for row, col in pieces:
        moves = board.get_valid_moves(row, col)
        for move in moves:
            all_moves.append(((row, col), move))
    
    if not all_moves:
        return None
    
    # Prefer jumps (captures) if available
    jump_moves = []
    regular_moves = []
    
    for move in all_moves:
        start_pos, end_pos = move
        start_row, start_col = start_pos
        end_row, end_col = end_pos
        
        if abs(end_row - start_row) == 2:  # Jump move
            jump_moves.append(move)
        else:
            regular_moves.append(move)
    
    #chance to prefer jumps if available
    if jump_moves and random.random() < 0.9:
        return random.choice(jump_moves)
    elif all_moves:
        return random.choice(all_moves)
    
    return None

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Checkers vs AI")
        self.clock = pygame.time.Clock()
        self.board = Board()
        self.current_player = RED_PIECE  # Human player starts
        self.selected_piece = None
        self.valid_moves = []
        self.game_over = False
        self.winner = None
        self.font = pygame.font.Font(None, 36)
        self.medium_font = pygame.font.Font(None, 28)
        self.small_font = pygame.font.Font(None, 24)
        self.show_game_over_menu = False
        self.sidebar_x = BOARD_SIZE * SQUARE_SIZE
        self.create_ui_elements()
    
    def create_ui_elements(self):
        # Sidebar positioning
        sidebar_center_x = self.sidebar_x + SIDEBAR_WIDTH // 2
        
        # Current player section
        self.player_label_y = 50
        
        # Piece count section
        self.piece_count_y = 100
        
        # Action buttons
        self.restart_button_rect = pygame.Rect(sidebar_center_x - 50, 200, 100, 40)
        self.quit_button_rect = pygame.Rect(sidebar_center_x - 50, 250, 100, 40)
        
        # Instructions section
        self.instructions_y = 320
        
        # Game over menu buttons (centered on screen)
        screen_center_x = WINDOW_WIDTH // 2
        screen_center_y = WINDOW_HEIGHT // 2
        self.game_over_restart_button = pygame.Rect(screen_center_x - 100, screen_center_y + 50, 80, 40)
        self.game_over_quit_button = pygame.Rect(screen_center_x + 20, screen_center_y + 50, 80, 40)
    
    def draw_button(self, rect, text, font=None):
        if font is None:
            font = self.small_font
        
        # Draw button
        pygame.draw.rect(self.screen, LIGHT_GRAY, rect)
        pygame.draw.rect(self.screen, BLACK, rect, 2)
        
        # Draw text
        text_surface = font.render(text, True, BLACK)
        text_rect = text_surface.get_rect(center=rect.center)
        self.screen.blit(text_surface, text_rect)
    
    def draw_sidebar(self):
        # Draw sidebar background
        sidebar_rect = pygame.Rect(self.sidebar_x, 0, SIDEBAR_WIDTH, WINDOW_HEIGHT)
        pygame.draw.rect(self.screen, WHITE, sidebar_rect)
        pygame.draw.line(self.screen, BLACK, (self.sidebar_x, 0), (self.sidebar_x, WINDOW_HEIGHT), 2)
        
        sidebar_center_x = self.sidebar_x + SIDEBAR_WIDTH // 2
        
        # Game title
        title_surface = self.font.render("CHECKERS", True, BLACK)
        title_rect = title_surface.get_rect(center=(sidebar_center_x, 20))
        self.screen.blit(title_surface, title_rect)
        
        # Current player
        player_text = "Your Turn" if self.current_player == RED_PIECE else "AI Turn"
        player_color = RED if self.current_player == RED_PIECE else BLACK
        player_surface = self.medium_font.render(player_text, True, player_color)
        player_rect = player_surface.get_rect(center=(sidebar_center_x, self.player_label_y))
        self.screen.blit(player_surface, player_rect)
        
        # Piece count
        red_count_text = f"Red Pieces: {self.board.red_pieces}"
        black_count_text = f"Black Pieces: {self.board.black_pieces}"
        
        red_surface = self.small_font.render(red_count_text, True, RED)
        black_surface = self.small_font.render(black_count_text, True, BLACK)
        
        red_rect = red_surface.get_rect(center=(sidebar_center_x, self.piece_count_y))
        black_rect = black_surface.get_rect(center=(sidebar_center_x, self.piece_count_y + 25))
        
        self.screen.blit(red_surface, red_rect)
        self.screen.blit(black_surface, black_rect)
        
        # Action buttons
        self.draw_button(self.restart_button_rect, "Restart", font=self.medium_font)
        self.draw_button(self.quit_button_rect, "Quit", font=self.medium_font)
        
            
    def draw_game_over_menu(self):
        # Draw semi-transparent overlay
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        screen_center_x = WINDOW_WIDTH // 2
        screen_center_y = WINDOW_HEIGHT // 2
        
        # Draw game over message
        winner_text = "You Win!" if self.winner == RED_PIECE else "AI Wins!" if self.winner == BLACK_PIECE else "Game Over!"
        winner_color = RED if self.winner == RED_PIECE else BLACK if self.winner == BLACK_PIECE else WHITE
        
        winner_surface = self.font.render(winner_text, True, winner_color)
        winner_rect = winner_surface.get_rect(center=(screen_center_x, screen_center_y - 50))
        self.screen.blit(winner_surface, winner_rect)
        
        # Draw buttons
        self.draw_button(self.game_over_restart_button, "Restart", font=self.medium_font)
        self.draw_button(self.game_over_quit_button, "Quit", font=self.medium_font)
        
        # Draw instructions
        instruction_text = "Click Restart to play again or Quit to exit"
        instruction_surface = self.small_font.render(instruction_text, True, WHITE)
        instruction_rect = instruction_surface.get_rect(center=(screen_center_x, screen_center_y + 110))
        self.screen.blit(instruction_surface, instruction_rect)
    
    def draw_board(self):
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                color = LIGHT_BROWN if (row + col) % 2 == 0 else DARK_BROWN
                pygame.draw.rect(self.screen, color, 
                               (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
    
    def draw_pieces(self):
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = self.board.get_piece(row, col)
                if piece != EMPTY:
                    center_x = col * SQUARE_SIZE + SQUARE_SIZE // 2
                    center_y = row * SQUARE_SIZE + SQUARE_SIZE // 2
                    
                    # Draw piece
                    color = RED if piece.color == RED_PIECE else BLACK
                    pygame.draw.circle(self.screen, color, (center_x, center_y), 30)
                    pygame.draw.circle(self.screen, WHITE, (center_x, center_y), 30, 3)
                    
                    # Draw king crown
                    if piece.is_king:
                        pygame.draw.circle(self.screen, (255, 215, 0), (center_x, center_y), 15)
    
    def draw_valid_moves(self):
        for row, col in self.valid_moves:
            center_x = col * SQUARE_SIZE + SQUARE_SIZE // 2
            center_y = row * SQUARE_SIZE + SQUARE_SIZE // 2
            pygame.draw.circle(self.screen, GREEN, (center_x, center_y), 12)
    
    def draw_selected_piece(self):
        if self.selected_piece:
            row, col = self.selected_piece
            pygame.draw.rect(self.screen, BLUE, 
                           (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 5)
    
    def get_square_from_pos(self, pos):
        x, y = pos
        if x < BOARD_SIZE * SQUARE_SIZE and y < BOARD_SIZE * SQUARE_SIZE:
            return y // SQUARE_SIZE, x // SQUARE_SIZE
        return None, None
    
    def handle_click(self, pos):
        # Check if game over menu is showing
        if self.show_game_over_menu:
            if self.game_over_restart_button.collidepoint(pos):
                self.reset_game()
                return
            elif self.game_over_quit_button.collidepoint(pos):
                pygame.quit()
                sys.exit()
            return
        
        # Check sidebar buttons
        if self.restart_button_rect.collidepoint(pos):
            self.reset_game()
            return
        elif self.quit_button_rect.collidepoint(pos):
            pygame.quit()
            sys.exit()
        
        # Game logic only if not game over and on board
        if self.game_over or self.current_player != RED_PIECE:
            return
        
        row, col = self.get_square_from_pos(pos)
        if row is None:
            return
        
        if self.selected_piece is None:
            # Select a piece
            piece = self.board.get_piece(row, col)
            if piece != EMPTY and piece.color == RED_PIECE:
                self.selected_piece = (row, col)
                self.valid_moves = self.board.get_valid_moves(row, col)
        else:
            # Try to move the selected piece
            if (row, col) in self.valid_moves:
                start_row, start_col = self.selected_piece
                self.board.make_move(start_row, start_col, row, col)
                self.current_player = BLACK_PIECE
                self.selected_piece = None
                self.valid_moves = []
                
                # Check for game over
                if self.board.is_game_over():
                    self.game_over = True
                    self.winner = self.board.get_winner()
                    self.show_game_over_menu = True
            else:
                # Deselect or select a different piece
                piece = self.board.get_piece(row, col)
                if piece != EMPTY and piece.color == RED_PIECE:
                    self.selected_piece = (row, col)
                    self.valid_moves = self.board.get_valid_moves(row, col)
                else:
                    self.selected_piece = None
                    self.valid_moves = []
    
    def handle_keypress(self, event):
        if event.key == pygame.K_r:
            self.reset_game()
        elif event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()
    
    def reset_game(self):
        self.board = Board()
        self.current_player = RED_PIECE
        self.selected_piece = None
        self.valid_moves = []
        self.game_over = False
        self.winner = None
        self.show_game_over_menu = False
    
    def ai_move(self):
        if self.current_player == BLACK_PIECE and not self.game_over:
            move = get_random_ai_move(self.board)
            if move:
                (start_row, start_col), (end_row, end_col) = move
                self.board.make_move(start_row, start_col, end_row, end_col)
                self.current_player = RED_PIECE
                
                # Check for game over
                if self.board.is_game_over():
                    self.game_over = True
                    self.winner = self.board.get_winner()
                    self.show_game_over_menu = True
    
    def run(self):
        running = True
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_click(event.pos)
                elif event.type == pygame.KEYDOWN:
                    self.handle_keypress(event)
            
            # AI move with small delay
            if self.current_player == BLACK_PIECE and not self.game_over:
                pygame.time.wait(300)  # Small delay so you can see AI thinking
                self.ai_move()
            
            # Draw everything
            self.screen.fill(LIGHT_GRAY)
            self.draw_board()
            self.draw_pieces()
            self.draw_selected_piece()
            self.draw_valid_moves()
            self.draw_sidebar()
            
            # Draw game over menu if needed
            if self.show_game_over_menu:
                self.draw_game_over_menu()
            
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__": 
    game = Game()
    game.run() 