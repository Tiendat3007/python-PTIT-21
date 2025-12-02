import pygame
import random
from boss_bullet import BossBullet

class BossChicken(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("assets/images/boss.png").convert_alpha()
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 1.8
        self.health = 100
        self.max_health = 100
        self.shoot_cooldown = 100

    def update(self):
        # di chuyển ngang
        self.rect.x += self.speed
        if self.rect.right >= 780 or self.rect.left <= 20:
            self.speed *= -1

        # bắn
        if self.shoot_cooldown <= 0:
            bullets = self.shoot()  # trả về danh sách đạn
            self.shoot_cooldown = 100
            return bullets  # main.py sẽ thêm vào group
        else:
            self.shoot_cooldown -= 1
            return []

    def shoot(self):
        bullets = []
        # 1 viên thẳng
        bullets.append(BossBullet(self.rect.centerx, self.rect.bottom, 0, 5))

        # Tạo nhiều viên chéo với tốc độ khác nhau
        for i in range(1, 4):
            dx = -i
            dy = random.randint(3,5)  # tốc độ ngẫu nhiên
            bullets.append(BossBullet(self.rect.centerx, self.rect.bottom, dx, dy))
        for i in range(1, 4):
            dx = i
            dy = random.randint(3,5)
            bullets.append(BossBullet(self.rect.centerx, self.rect.bottom, dx, dy))

        # Thêm vài viên bắn ngẫu nhiên tỏa ra xung quanh
        for _ in range(3):
            dx = random.choice([-3, -2, -1, 1, 2, 3])
            dy = random.randint(4,6)
            bullets.append(BossBullet(self.rect.centerx, self.rect.bottom, dx, dy))

        # Thêm 1 viên zig-zag (di chuyển theo trục X tăng giảm liên tục)
        dx = random.choice([-2, 2])
        dy = random.randint(4,5)
        bullet = BossBullet(self.rect.centerx, self.rect.bottom, dx, dy)
        bullet.zigzag = True  # bạn cần thêm logic zigzag trong BossBullet.update()
        bullets.append(bullet)

        return bullets
