import pygame
import random

class Chicken(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("assets/images/chicken.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect(topleft=(x, y))

        # tốc độ di chuyển
        self.speed_y = random.uniform(0.5, 1.2)  # xuống chậm
        self.speed_x = random.uniform(0.5, 1.2)  # ngang chậm

        # hướng ngang ban đầu (1 = sang phải, -1 = sang trái)
        self.direction_x = random.choice([1, -1])

        # giới hạn biên ngang
        self.min_x = 20
        self.max_x = 780

    def update(self):
        # di chuyển xuống
        self.rect.y += self.speed_y

        # di chuyển ngang
        self.rect.x += self.speed_x * self.direction_x

        # đổi hướng khi chạm biên
        if self.rect.right >= self.max_x or self.rect.left <= self.min_x:
            self.direction_x *= -1

        # nếu ra ngoài màn hình dưới thì kill
        if self.rect.top > 600:
            self.kill()
