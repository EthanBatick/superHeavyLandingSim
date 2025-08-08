import pygame

class Tower:
    def __init__(
        self, base_x, ground_y, scale=2.0,
        catch_height_ratio=0.28,     # where the arms freeze vertically on the tower
        catch_on_booster_offset=-70  # how high above booster center to "grab"
    ):
        # --- BASE DIMENSIONS (unscaled) ---
        base_height = 600
        base_width = 48
        base_arm_length = 180
        base_arm_gap = 220

        # --- APPLY SCALE ---
        self.height = int(base_height * scale)
        self.width = int(base_width * scale)
        self.arm_length = int(base_arm_length * scale)
        self.arm_gap = int(base_arm_gap * scale)

        self.base_x = base_x
        self.ground_y = ground_y
        self.tower_color = (80, 80, 80)
        self.arm_color = (90, 90, 90)
        self.base_color = (60, 60, 60)

        self.catch_y = int(ground_y - self.height * catch_height_ratio)
        self.catch_on_booster_offset = catch_on_booster_offset

    def get_arm_y(self, booster_x, booster_center_y, booster_catch_y, anticipation_distance=300, catch_x_threshold=95):
        tower_x = self.base_x
        dx = abs(booster_x - tower_x)
        ground_level = self.ground_y - int(self.height * 0.10)
        # Only freeze if *center* of booster is at/below catch_y AND X is close!
        if booster_center_y >= self.catch_y and dx < catch_x_threshold:
            arm_y = self.catch_y
        elif dx >= anticipation_distance:
            arm_y = ground_level
        else:
            t = 1 - (dx / anticipation_distance)
            arm_y = int(ground_level * (1 - t) + booster_catch_y * t)
        # Clamp arm_y so it never goes above the top of the tower
        top_y = self.ground_y - self.height
        if arm_y < top_y:
            arm_y = top_y
        return arm_y

    def draw(self, surface, booster_x=None, booster_center_y=None, booster_catch_y=None):
        # Tower shaft
        tower_rect = pygame.Rect(
            self.base_x - self.width // 2,
            self.ground_y - self.height*1.2,
            self.width,
            self.height*1.2
        )
        pygame.draw.rect(surface, self.tower_color, tower_rect)

        # Base
        base_rect = pygame.Rect(
            self.base_x - self.width,
            self.ground_y - int(6 * self.width / 12),
            self.width * 2,
            int(12 * self.width / 12)
        )
        pygame.draw.rect(surface, self.base_color, base_rect)

        # Adaptive arm y
        if booster_x is not None and booster_center_y is not None and booster_catch_y is not None:
            arm_y = self.get_arm_y(booster_x, booster_center_y, booster_catch_y)
        else:
            arm_y = self.ground_y - int(self.height * 0.10)

        # Arms at calculated/clamped y
        left_arm_rect = pygame.Rect(
            self.base_x - (self.arm_gap * .1) - self.arm_length,
            arm_y - max(3, self.width // 4),
            self.arm_length,
            max(6, self.width // 2)
        )
        pygame.draw.rect(surface, self.arm_color, left_arm_rect)