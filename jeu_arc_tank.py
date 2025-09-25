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
        return arcade.SpriteSolidColor(int(size*scale), int(size*scale), fallback_color)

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
        self.exploser = True
        self.explosion_timer = 0.5
        if self.explosion_sound:
            arcade.play_sound(self.explosion_sound)

class MyGame(arcade.Window):
    def __init__(self, width, height):
        super().__init__(width, height, "Tank Game with Sound")

        # Charger l'image d'arrière-plan
        if os.path.exists("background.png"):
            self.background = arcade.load_texture("background.png")
        else:
            self.background = None

        # Charger sons
        self.tir_sound = safe_sound("tir.wav")
        self.explosion_sound = safe_sound("explosion.wav")

        self.tank = safe_sprite("tank.png", scale=0.1, size=100, fallback_color=arcade.color.BLUE)
        self.tank.center_x = width // 2
        self.tank.center_y = height // 2
        self.tank.change_x = 0
        self.tank.change_y = 0
        self.tank.angle = 0

        self.balle = safe_sprite("balle1.gif", scale=0.08, size=50, fallback_color=arcade.color.YELLOW)
        self.balle_visible = False
        self.balle_vx = 0
        self.balle_vy = 0
        self.reset_balle()

        self.vitesse = 3
        self.angle = 0

        taille_mur = 100
        self.murs = []
        for _ in range(3):
            x = random.randint(taille_mur // 2, width - taille_mur // 2)
            y = random.randint(taille_mur // 2, height - taille_mur // 2)
            self.murs.append(Mur(x, y, taille_mur, self.explosion_sound))

    def on_draw(self):
        self.clear()
        if self.background:
            arcade.draw_lrwh_rectangle_textured(
                0, 0, SCREEN_WIDTH, SCREEN_HEIGHT, self.background
            )
        else:
            arcade.set_background_color(arcade.color.AMAZON)

        self.tank.draw()
        if self.balle_visible:
            self.balle.draw()
        for mur in self.murs:
            mur.draw()

    def update(self, delta_time):
        prev_x = self.tank.center_x
        prev_y = self.tank.center_y

        self.tank.center_x += self.tank.change_x
        self.tank.center_y += self.tank.change_y

        # Collision avec murs
        for mur in self.murs:
            if not mur.exploser and arcade.check_for_collision(self.tank, mur.sprite):
                self.tank.center_x = prev_x
                self.tank.center_y = prev_y

        # Empêcher sortie écran
        if self.tank.left < 0:
            self.tank.left = 0
        if self.tank.right > SCREEN_WIDTH:
            self.tank.right = SCREEN_WIDTH
        if self.tank.bottom < 0:
            self.tank.bottom = 0
        if self.tank.top > SCREEN_HEIGHT:
            self.tank.top = SCREEN_HEIGHT

        if self.balle_visible:
            self.balle.center_x += self.balle_vx
            self.balle.center_y += self.balle_vy

            for mur in self.murs:
                if not mur.exploser and arcade.check_for_collision(self.balle, mur.sprite):
                    mur.explode()
                    self.reset_balle()
                    break

            # Balle hors écran
            if (self.balle.center_x < 0 or self.balle.center_x > SCREEN_WIDTH or
                self.balle.center_y < 0 or self.balle.center_y > SCREEN_HEIGHT):
                self.reset_balle()

        # Supprimer murs explosés après timer
        to_remove = []
        for mur in self.murs:
            if mur.update(delta_time):
                to_remove.append(mur)
        for mur in to_remove:
            self.murs.remove(mur)

    def reset_balle(self):
        self.balle_visible = False
        self.balle.center_x = -100
        self.balle.center_y = -100
        self.balle_vx = 0
        self.balle_vy = 0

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

def main():
    window = MyGame(SCREEN_WIDTH, SCREEN_HEIGHT)
    arcade.run()

if __name__ == "__main__":
    main()
