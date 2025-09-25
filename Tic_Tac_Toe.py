import arcade

# Constantes
WIDTH = 600
HEIGHT = 600
TITLE = "Tic Tac Toe"

class TicTacToe(arcade.Window):
    def __init__(self):
        super().__init__(WIDTH, HEIGHT, TITLE)
        arcade.set_background_color(arcade.color.AQUA)
        self.board = [' ' for _ in range(9)]
        self.current_player = 'X'
        self.game_over = False
        self.winner = None

    def on_draw(self):
        self.clear()
        
        # Grille
        for i in range(1, 3):
            arcade.draw_line(0, i * HEIGHT // 3, WIDTH, i * HEIGHT // 3,
                             arcade.color.WHITE, 5)
            arcade.draw_line(i * WIDTH // 3, 0, i * WIDTH // 3, HEIGHT,
                             arcade.color.WHITE, 5)
        
        # Affichage des X et O
        for i in range(9):
            text = self.board[i]
            if text != ' ':
                x_pos = (i % 3) * WIDTH // 3 + WIDTH // 6
                y_pos = (2 - i // 3) * HEIGHT // 3 + HEIGHT // 6
                arcade.draw_text(text, x_pos, y_pos,
                                 arcade.color.BLACK, 100,
                                 anchor_x="center", anchor_y="center")
        
        # Affichage du message de fin
        if self.game_over:
            message = ""
            if self.winner:
                message = f"Joueur {self.winner} gagne !"
            else:
                message = "Match nul !"
            arcade.draw_text(message, WIDTH // 2, HEIGHT // 2,
                             arcade.color.BLUE_SAPPHIRE, 40, anchor_x="center")

    def on_mouse_press(self, x, y, button, modifiers):
        if self.game_over:
            return

        column = int(x // (WIDTH // 3))
        row = int(2 - (y // (HEIGHT // 3)))
        index = row * 3 + column

        if 0 <= index < 9 and self.board[index] == ' ':
            self.board[index] = self.current_player
            if self.check_win():
                print(f"Joueur {self.current_player} gagne !")
                self.winner = self.current_player
                self.game_over = True
            elif ' ' not in self.board:
                print("Match nul !")
                self.game_over = True
            else:
                self.current_player = 'O' if self.current_player == 'X' else 'X'

    def check_win(self):
        win_conditions = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8), # lignes
            (0, 3, 6), (1, 4, 7), (2, 5, 8), # colonnes
            (0, 4, 8), (2, 4, 6)             # diagonales
        ]
        for a, b, c in win_conditions:
            if self.board[a] == self.board[b] == self.board[c] != ' ':
                return True
        return False

def main():
    window = TicTacToe()
    arcade.run()

if __name__ == "__main__":
    main()