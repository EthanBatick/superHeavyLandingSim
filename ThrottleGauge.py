import pygame

class ThrottleGauge:
    def __init__(self, pos=(60, 300), height=300, width=40, max_throttle=1.0):
        self.pos = pos  # (left, top)
        self.height = height
        self.width = width
        self.max_throttle = max_throttle
        # Colors
        self.bg_color = (40, 40, 40)
        self.border_color = (180, 180, 180)
        self.fill_color = (0, 220, 60)
        self.line_color = (240, 240, 240)
        self.shadow_color = (60, 60, 60)
        self.text_color = (255,255,255)
        # Font
        pygame.font.init()
        self.font = pygame.font.SysFont("consolas", 24, bold=True)

    def draw(self, surface, throttle):
        # Clamp throttle
        throttle = max(0.0, min(self.max_throttle, throttle))
        x, y = self.pos
        # Draw shadow for style
        pygame.draw.rect(surface, self.shadow_color, (x+4, y+6, self.width, self.height), border_radius=8)
        # Draw background
        pygame.draw.rect(surface, self.bg_color, (x, y, self.width, self.height), border_radius=8)
        # Draw border
        pygame.draw.rect(surface, self.border_color, (x, y, self.width, self.height), 2, border_radius=8)
        # Draw filled area
        fill_height = int(throttle / self.max_throttle * self.height)
        fill_rect = pygame.Rect(x, y + self.height - fill_height, self.width, fill_height)
        pygame.draw.rect(surface, self.fill_color, fill_rect, border_radius=8 if fill_height > 10 else 0)
        # Draw lines for reference
        for i in range(1, 10):
            line_y = y + int(self.height * (1 - i / 10.0))
            pygame.draw.line(surface, self.line_color, (x, line_y), (x + self.width, line_y), 1)
        # Draw throttle % text
        throttle_text = self.font.render(f"{int(throttle*100)}%", True, self.text_color)
        surface.blit(throttle_text, (x + self.width + 10, y + self.height - fill_height - 16))

        # Label
        label = self.font.render("THROTTLE", True, self.text_color)
        surface.blit(label, (x - 10, y - 30))

