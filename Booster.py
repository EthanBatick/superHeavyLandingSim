import pygame
import math

class Booster(pygame.sprite.Sprite):
    def __init__(self, image1_path="booster_plume1.png", image2_path="booster_plume2.png",
                 top_left=(0, 0), angle=0, velocity=(0, 0), angular_velocity=0, scale=None, pivot_offset= -40):
        super().__init__()
        self.roll_authority = 0.01
        self.images = [
            pygame.image.load(image1_path).convert_alpha(),
            pygame.image.load(image2_path).convert_alpha()
        ]
        if scale is not None:
            self.images[0] = pygame.transform.scale(self.images[0], scale)
            self.images[1] = pygame.transform.scale(self.images[1], scale)
        self.current_image_index = 0
        self.original_image = self.images[self.current_image_index]
        self.image = self.original_image

        self.pos_x = float(top_left[0])
        self.pos_y = float(top_left[1])

        self.angle = angle
        self.vx, self.vy = velocity
        self.angular_velocity = angular_velocity
        self.throttle = .5

        # *** Pivot offset: negative = up, positive = down (pixels) ***
        self.pivot_offset = pivot_offset  # tweak this for realism

        # On init, rect pivot at top + offset
        self.update_rect()

    def get_pivot(self):
        # Pivot is (center_x, center_y + offset)
        w, h = self.image.get_size()
        return (int(self.pos_x), int(self.pos_y + self.pivot_offset))

    def update_rect(self):
        self.rect = self.image.get_rect(center=self.get_pivot())

    def toggle_plume_sprite(self):
        self.current_image_index = 1 - self.current_image_index
        self.original_image = self.images[self.current_image_index]
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.update_rect()

    def rotate(self, delta_angle):
        self.angle = (self.angle + delta_angle) % 360
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.update_rect()

    def set_position(self, x, y):
        self.pos_x = float(x)
        self.pos_y = float(y)
        self.update_rect()

    def set_center(self, x, y):
        self.set_position(x, y)

    def move(self, dx, dy):
        self.pos_x += dx
        self.pos_y += dy
        self.update_rect()

    def set_velocity(self, vx, vy):
        self.vx, self.vy = vx, vy

    def get_velocity(self):
        return self.vx, self.vy

    def set_angular_velocity(self, angular_velocity):
        self.angular_velocity = angular_velocity

    def get_angular_velocity(self):
        return self.angular_velocity

    def set_throttle(self, throt):
        self.throttle = throt

    def get_throttle(self):
        return self.throttle

    def update(self):
        thrust_strength = 0.1  # tune as needed
        rad = math.radians(self.angle)
        self.vx -= self.throttle * thrust_strength * math.sin(rad)
        self.vy -= self.throttle * thrust_strength * math.cos(rad)

        gravity = 0.03
        self.vy += gravity

        damping = 0.995
        self.vx *= damping
        self.vy *= damping

        self.pos_x += self.vx
        self.pos_y += self.vy

        self.update_rect()
        if self.angular_velocity:
            self.rotate(self.angular_velocity)
