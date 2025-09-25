import arcade
import math
import random
import os

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600

def safe_sprite(path, scale=1.0, fallback_color=arcade.color.GRAY, size=50):
    if os.path.exists(path):
        return arcade.Sprite(path, scale=scale)
    else:
        return arcade.SpriteSolidColor(int(size * scale), int(size * scale), fallback_color)

def safe_sound(path):
    if os.path.exists(path):
        return arcade.load_sound(path)
    else:
        return None

class Mur:
    def __init__(self, x, y, taille, explosion_sound):
        self.x = x
        self.y = y
        self.taille = taille
        self.sprite = safe_sprite("mur.png", scale=taille / 80, size=200)
        self.sprite.center_x = x
        self.sprite.center_y = y
        self.exploser = False
        self.explosion_sprite = safe_sprite("explosion1.gif", scale=0.5, size=50, fallback_color=arcade.color.ORANGE)
        self.explosion_timer = 0
        self.explosion_sound = explosion_sound

    def draw(self):
        if self.exploser:
            self.explosion_sprite.center_x = self.x
            self.explosion_sprite.center_y = self.y
            self.explosion_sprite.draw()
        else:
            self.sprite.draw()

    def update(self, delta_time):
        if self.exploser:
            self.explosion_timer -= delta_time
            if self.explosion_timer <= 0:
                return True
        return False

    def explode(self):
        if not self.exploser:
            self.exploser = True
            self.explosion_timer = 0.5
            if self.explosion_sound:
                arcade.play_sound(self.explosion_sound)

class MyGame(arcade.Window):
    def __init__(self, width, height):
        super().__init__(width, height, "Tank Game with Moving Enemies & Exploding Walls")

        self.tir_sound = safe_sound("tir.wav")
        self.explosion_sound = safe_sound("explosion.wav")

        if os.path.exists("background.png"):
            self.background = arcade.load_texture("background.png")
        else:
            self.background = None

        self.tank = safe_sprite("tank.png", scale=0.1, size=100, fallback_color=arcade.color.BLUE)
        self.tank.center_x = width // 2
        self.tank.center_y = height // 2
        self.tank.change_x = 0
        self.tank.change_y = 0
        self.tank.angle = 0

        self.balle = safe_sprite("balle1.gif", scale=0.1, size=100, fallback_color=arcade.color.YELLOW)
        self.balle_visible = False
        self.balle_vx = 0
        self.balle_vy = 0

        self.vitesse = 2
        self.angle = 0

        self.pv = 9
        self.game_over = False
        self.you_win = False

        taille_mur = 100
        self.murs = []
        for _ in range(5):
            x = random.randint(taille_mur // 2, width - taille_mur // 2)
            y = random.randint(taille_mur // 2, height - taille_mur // 2)
            self.murs.append(Mur(x, y, taille_mur, self.explosion_sound))

        self.ennemis = []
        for _ in range(3):
            ennemi = {
                'sprite': safe_sprite("ennemi.png", scale=0.5, size=100, fallback_color=arcade.color.RED),
                'balle': safe_sprite("balle1.gif", scale=0.1, size=100, fallback_color=arcade.color.YELLOW),
                'balle_visible': False,
                'balle_vx': 0,
                'balle_vy': 0,
            }
            ennemi['sprite'].center_x = random.randint(100, SCREEN_WIDTH - 100)
            ennemi['sprite'].center_y = random.randint(100, SCREEN_HEIGHT - 100)
            self.set_random_direction(ennemi)
            self.ennemis.append(ennemi)

    def set_random_direction(self, ennemi):
        direction = random.choice(['left', 'right', 'up', 'down'])
        if direction == 'left':
            ennemi['vx'], ennemi['vy'] = -1, 0
            ennemi['sprite'].angle = 180
        elif direction == 'right':
            ennemi['vx'], ennemi['vy'] = 1, 0
            ennemi['sprite'].angle = 0
        elif direction == 'up':
            ennemi['vx'], ennemi['vy'] = 0, 1
            ennemi['sprite'].angle = 90
        elif direction == 'down':
            ennemi['vx'], ennemi['vy'] = 0, -1
            ennemi['sprite'].angle = 270

    def on_draw(self):
        self.clear()
        if self.background:
            arcade.draw_lrwh_rectangle_textured(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT, self.background)
        else:
            arcade.set_background_color(arcade.color.AMAZON)

        if self.game_over:
            arcade.draw_text("GAME OVER", SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2, arcade.color.RED, 40)
            return
        if self.you_win:
            arcade.draw_text("YOU WIN!", SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2, arcade.color.GREEN, 40)
            return

        self.tank.draw()
        if self.balle_visible:
            self.balle.draw()
        for mur in self.murs:
            mur.draw()
        for ennemi in self.ennemis:
            ennemi['sprite'].draw()
            if ennemi['balle_visible']:
                ennemi['balle'].draw()

        arcade.draw_text(f"PV: {self.pv}", 10, SCREEN_HEIGHT - 30, arcade.color.WHITE, 20)

    def update(self, delta_time):
        if self.game_over or self.you_win:
            return

        prev_x, prev_y = self.tank.center_x, self.tank.center_y
        self.tank.center_x += self.tank.change_x
        self.tank.center_y += self.tank.change_y

        for mur in self.murs:
            if not mur.exploser and arcade.check_for_collision(self.tank, mur.sprite):
                self.tank.center_x, self.tank.center_y = prev_x, prev_y

        if self.balle_visible:
            self.balle.center_x += self.balle_vx
            self.balle.center_y += self.balle_vy

            for mur in self.murs:
                if not mur.exploser and arcade.check_for_collision(self.balle, mur.sprite):
                    mur.explode()
                    self.reset_balle()
                    return

            for ennemi in self.ennemis:
                if arcade.check_for_collision(self.balle, ennemi['sprite']):
                    if self.explosion_sound:
                        arcade.play_sound(self.explosion_sound)
                    self.ennemis.remove(ennemi)
                    self.reset_balle()
                    if not self.ennemis:
                        self.you_win = True
                    return

            if (self.balle.center_x < 0 or self.balle.center_x > SCREEN_WIDTH or
                self.balle.center_y < 0 or self.balle.center_y > SCREEN_HEIGHT):
                self.reset_balle()

        for mur in self.murs[:]:
            if mur.update(delta_time):
                self.murs.remove(mur)

        # Mouvements ennemis
        for ennemi in self.ennemis:
            prev_x, prev_y = ennemi['sprite'].center_x, ennemi['sprite'].center_y
            ennemi['sprite'].center_x += ennemi['vx']
            ennemi['sprite'].center_y += ennemi['vy']

            collision = False
            for mur in self.murs:
                if not mur.exploser and arcade.check_for_collision(ennemi['sprite'], mur.sprite):
                    collision = True
            if arcade.check_for_collision(ennemi['sprite'], self.tank):
                collision = True

            if ennemi['sprite'].left < 0 or ennemi['sprite'].right > SCREEN_WIDTH or \
               ennemi['sprite'].bottom < 0 or ennemi['sprite'].top > SCREEN_HEIGHT or collision:
                ennemi['sprite'].center_x, ennemi['sprite'].center_y = prev_x, prev_y
                self.set_random_direction(ennemi)

            # Tir ennemis
            if not ennemi['balle_visible'] and random.random() < 0.02:
                self.tirer_ennemi(ennemi)

            if ennemi['balle_visible']:
                ennemi['balle'].center_x += ennemi['balle_vx']
                ennemi['balle'].center_y += ennemi['balle_vy']

                for mur in self.murs:
                    if not mur.exploser and arcade.check_for_collision(ennemi['balle'], mur.sprite):
                        mur.explode()
                        self.reset_balle_ennemi(ennemi)
                        break

                if arcade.check_for_collision(ennemi['balle'], self.tank):
                    self.pv -= 1
                    if self.explosion_sound:
                        arcade.play_sound(self.explosion_sound)
                    if self.pv <= 0:
                        self.game_over = True
                    self.reset_balle_ennemi(ennemi)

                if (ennemi['balle'].center_x < 0 or ennemi['balle'].center_x > SCREEN_WIDTH or
                    ennemi['balle'].center_y < 0 or ennemi['balle'].center_y > SCREEN_HEIGHT):
                    self.reset_balle_ennemi(ennemi)

    def tirer(self):
        if not self.balle_visible:
            self.balle.center_x = self.tank.center_x
            self.balle.center_y = self.tank.center_y
            self.balle.angle = self.angle
            rad = math.radians(self.angle)
            self.balle_vx = 10 * math.cos(rad)
            self.balle_vy = 10 * math.sin(rad)
            self.balle_visible = True
            if self.tir_sound:
                arcade.play_sound(self.tir_sound)

    def tirer_ennemi(self, ennemi):
        ennemi['balle'].center_x = ennemi['sprite'].center_x
        ennemi['balle'].center_y = ennemi['sprite'].center_y
        direction = random.choice(['left', 'right', 'up', 'down'])

        if direction == 'left':
            ennemi['balle_vx'], ennemi['balle_vy'] = -10, 0
            ennemi['sprite'].angle = 180
        elif direction == 'right':
            ennemi['balle_vx'], ennemi['balle_vy'] = 10, 0
            ennemi['sprite'].angle = 0
        elif direction == 'up':
            ennemi['balle_vx'], ennemi['balle_vy'] = 0, 10
            ennemi['sprite'].angle = 90
        elif direction == 'down':
            ennemi['balle_vx'], ennemi['balle_vy'] = 0, -10
            ennemi['sprite'].angle = 270

        ennemi['balle_visible'] = True
        if self.tir_sound:
            arcade.play_sound(self.tir_sound)

    def reset_balle(self):
        self.balle_visible = False
        self.balle.center_x = -100
        self.balle.center_y = -100

    def reset_balle_ennemi(self, ennemi):
        ennemi['balle_visible'] = False
        ennemi['balle'].center_x = -100
        ennemi['balle'].center_y = -100

    def on_key_press(self, key, modifiers):
        if key == arcade.key.Z:
            self.tank.change_x = 0
            self.tank.change_y = self.vitesse
            self.angle = 90
            self.tank.angle = 90
        elif key == arcade.key.S:
            self.tank.change_x = 0
            self.tank.change_y = -self.vitesse
            self.angle = 270
            self.tank.angle = 270
        elif key == arcade.key.Q:
            self.tank.change_x = -self.vitesse
            self.tank.change_y = 0
            self.angle = 180
            self.tank.angle = 180
        elif key == arcade.key.D:
            self.tank.change_x = self.vitesse
            self.tank.change_y = 0
            self.angle = 0
            self.tank.angle = 0
        elif key == arcade.key.F:
            self.tirer()

    def on_key_release(self, key, modifiers):
        if key in (arcade.key.Z, arcade.key.S):
            self.tank.change_y = 0
        if key in (arcade.key.Q, arcade.key.D):
            self.tank.change_x = 0

def main():
    window = MyGame(SCREEN_WIDTH, SCREEN_HEIGHT)
    arcade.run()

if __name__ == "__main__":
    main()
