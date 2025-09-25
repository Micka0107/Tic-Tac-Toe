import arcade

# Configuration de la fenêtre
SCREEN_WIDTH = 540
SCREEN_HEIGHT = 540
CELL_SIZE = SCREEN_WIDTH // 9

# Exemple de puzzle Sudoku (0 = case vide)
puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

class Sudoku(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, "Sudoku")
        arcade.set_background_color(arcade.color.WHITE)
        self.selected_row = None
        self.selected_col = None

    def on_draw(self):
        arcade.start_render()
        # Dessiner la grille
        for row in range(10):
            line_width = 3 if row % 3 == 0 else 1
            arcade.draw_line(0, row * CELL_SIZE, SCREEN_WIDTH, row * CELL_SIZE, arcade.color.BLACK, line_width)
        for col in range(10):
            line_width = 3 if col % 3 == 0 else 1
            arcade.draw_line(col * CELL_SIZE, 0, col * CELL_SIZE, SCREEN_HEIGHT, arcade.color.BLACK, line_width)

        # Dessiner les nombres
        for row in range(9):
            for col in range(9):
                number = puzzle[row][col]
                if number != 0:
                    x = col * CELL_SIZE + CELL_SIZE // 2
                    y = SCREEN_HEIGHT - (row * CELL_SIZE + CELL_SIZE // 2)
                    arcade.draw_text(str(number), x, y, arcade.color.BLACK, 20, anchor_x="center", anchor_y="center")

        # Dessiner la sélection
        if self.selected_row is not None and self.selected_col is not None:
            x = self.selected_col * CELL_SIZE
            y = SCREEN_HEIGHT - (self.selected_row + 1) * CELL_SIZE
            arcade.draw_rectangle_outline(x + CELL_SIZE / 2, y + CELL_SIZE / 2, CELL_SIZE, CELL_SIZE, arcade.color.RED, 3)

    def on_mouse_press(self, x, y, button, modifiers):
        col = x // CELL_SIZE
        row = (SCREEN_HEIGHT - y) // CELL_SIZE
        self.selected_row = int(row)
        self.selected_col = int(col)

    def on_key_press(self, key, modifiers):
        if self.selected_row is not None and self.selected_col is not None:
            number = None
            # Gérer pavé principal
            if arcade.key.KEY_1 <= key <= arcade.key.KEY_9:
                number = key - arcade.key.KEY_0
            # Gérer pavé numérique
            elif arcade.key.NUMPAD_1 <= key <= arcade.key.NUMPAD_9:
                number = key - arcade.key.NUMPAD_0
            # Supprimer la valeur si 0 ou backspace
            elif key == arcade.key.KEY_0 or key == arcade.key.NUMPAD_0 or key == arcade.key.BACKSPACE:
                number = 0

            if number is not None:
                puzzle[self.selected_row][self.selected_col] = number

Sudoku()
arcade.run()
