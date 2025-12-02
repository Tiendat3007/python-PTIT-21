import pygame

class BossBullet(pygame.sprite.Sprite):
    def __init__(self, x, y, dx, dy):
        super().__init__()
        self.image = pygame.Surface((8, 12))
        self.image.fill((255, 0, 0))
        self.rect = self.image.get_rect(center=(x, y))
        self.dx = dx
        self.dy = dy
        self.zigzag = False
        self.zigzag_dir = 1  # chiều đi ngang zigzag
        self.zigzag_speed = 2

    def update(self):
        # Di chuyển thẳng
        self.rect.x += self.dx
        self.rect.y += self.dy

        # Di chuyển zigzag nếu có
        if hasattr(self, "zigzag") and self.zigzag:
            self.rect.x += self.zigzag_dir * self.zigzag_speed
            # đổi chiều khi chạm biên
            if self.rect.left <= 0 or self.rect.right >= 800:
                self.zigzag_dir *= -1

        # hủy đạn nếu ra ngoài màn hình
        if self.rect.top > 600 or self.rect.left > 800 or self.rect.right < 0:
            self.kill()
