import pygame
import threading
import time
import Booster
import sys
import ThrottleGauge
import Tower

class Game_Object:
    def __init__(self):

        TOWER_SCALE = 0.45  # Change this number to scale the tower
        CATCH_ON_BOOSTER_OFFSET = -90  # negative is higher above center (tweak as needed!)

        self.WINDOW_SIZE = (1920,1080)
        self.KILL_THREADS = False
        self.UNIVERSAL_TICK_SPEED = .01
        self.BLACK = (0,0,0)
        self.WHITE = (255,255,255)
        self.RED = (255,0,0)
        self.GREEN = (0,255,0)
        self.BLUE = (0,0,255)
        self.GREY = (70,70,70)
        self.main_screen = pygame.display.set_mode(self.WINDOW_SIZE)
        self.all_sprites = pygame.sprite.Group()
        self.init_booster()
        self.all_sprites.add(self.booster1)
        self.throttle_gauge = ThrottleGauge.ThrottleGauge(pos=(60, 400), height=300, width=40)

        # Only the tower is small!
        pad_x = self.WINDOW_SIZE[0] // 2
        ground_y = int(3 * self.WINDOW_SIZE[1] // 4)
        self.tower = Tower.Tower(
            base_x=pad_x,
            ground_y=ground_y,
            scale=TOWER_SCALE,
            catch_height_ratio=0.999,             # <<-- Where arms freeze vertically on tower
            catch_on_booster_offset=CATCH_ON_BOOSTER_OFFSET  # <<-- Where arms "grab" on booster
        )

        self.background_coords = [[0, 3 * self.WINDOW_SIZE[1] // 4], [self.WINDOW_SIZE[0], self.WINDOW_SIZE[1] // 4]]
        self.keys_pressed = []

        threading.Thread(target=self.handle_booster).start()
        threading.Thread(target=self.handle_background).start()
        threading.Thread(target=self.handle_clouds).start()
        threading.Thread(target=self.handle_tower).start()
        threading.Thread(target=self.handle_keys).start()

        done = False
        while not done:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.KILL_THREADS = True
                    sys.exit()

            self.draw_background()

            # Use the catch offset to grab higher up on the booster
            booster_center_x = self.booster1.rect.centerx
            booster_center_y = self.booster1.rect.centery
            booster_catch_y = booster_center_y + self.tower.catch_on_booster_offset
            self.tower.draw(self.main_screen, booster_center_x, booster_center_y, booster_catch_y)

            self.all_sprites.draw(self.main_screen)
            self.throttle_gauge.draw(self.main_screen, self.booster1.get_throttle())
            pygame.display.flip()

    def handle_booster(self):
        counter = 0
        while not self.KILL_THREADS:
            if counter > 5:
                self.booster1.toggle_plume_sprite()
                counter = 0
            counter += 1

            self.booster1.set_velocity(self.booster1.get_velocity()[0],
                                       self.booster1.get_velocity()[1] + .03)
            if "left" in self.keys_pressed:
                self.booster1.set_angular_velocity(self.booster1.get_angular_velocity() + self.booster1.roll_authority)
            if "right" in self.keys_pressed:
                self.booster1.set_angular_velocity(self.booster1.get_angular_velocity() - self.booster1.roll_authority)
            if "down" in self.keys_pressed:
                self.booster1.set_throttle(max(self.booster1.get_throttle() - .01, 0))
            if "up" in self.keys_pressed:
                self.booster1.set_throttle(min(self.booster1.get_throttle() + .01, 1))
            self.booster1.update()
            time.sleep(self.UNIVERSAL_TICK_SPEED)

    def init_booster(self):
        self.booster1 = Booster.Booster(
            top_left=(self.WINDOW_SIZE[0] // 2, int(3 * self.WINDOW_SIZE[1] // 4) - 400),
            angle=0,
            velocity=(0, 0),
            angular_velocity=0,
            scale=(100, 200)  # Big booster, unchanged!
        )

    def handle_tower(self):
        while not self.KILL_THREADS:
            # No arm animation needed, arms follow in main loop
            time.sleep(self.UNIVERSAL_TICK_SPEED)

    def handle_clouds(self):
        while not self.KILL_THREADS:
            time.sleep(self.UNIVERSAL_TICK_SPEED)

    def handle_keys(self):
        while not self.KILL_THREADS:
            self.keys_pressed = []
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                self.keys_pressed.append('left')
            if keys[pygame.K_RIGHT]:
                self.keys_pressed.append('right')
            if keys[pygame.K_DOWN]:
                self.keys_pressed.append('down')
            if keys[pygame.K_UP]:
                self.keys_pressed.append('up')
            time.sleep(self.UNIVERSAL_TICK_SPEED)

    def handle_background(self):
        while not self.KILL_THREADS:
            time.sleep(self.UNIVERSAL_TICK_SPEED)

    def draw_background(self):
        self.main_screen.fill(self.BLUE)
        pygame.draw.rect(self.main_screen, self.GREEN, (self.background_coords[0][0],
                                                        self.background_coords[0][1],
                                                        self.background_coords[1][0],
                                                        self.background_coords[1][1]))
