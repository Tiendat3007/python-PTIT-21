import pygame
import random
from player import Player
from bullet import Bullet
from enemy import Chicken
from boss import BossChicken
from boss_bullet import BossBullet

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Chicken Invaders")
clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)

# Sprite groups
player_group = pygame.sprite.Group()
bullet_group = pygame.sprite.Group()
chicken_group = pygame.sprite.Group()
boss_group = pygame.sprite.Group()
boss_bullet_group = pygame.sprite.Group()

# Game variables
score = 0
level = 1
base_chickens = 10
total_chickens = base_chickens
chickens_spawned = 0
boss_fight = False

# Create player
player = Player(400, 550)
player_group.add(player)

# --------------------------
# BUTTON FUNCTION
# --------------------------
def draw_button(text, x, y, w, h, color, hover_color):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    hovered = x < mouse[0] < x + w and y < mouse[1] < y + h
    pygame.draw.rect(screen, hover_color if hovered else color, (x, y, w, h))
    font = pygame.font.Font(None, 40)
    label = font.render(text, True, WHITE)
    screen.blit(label, (x + w/2 - label.get_width()/2, y + h/2 - label.get_height()/2))
    if hovered and click[0] == 1:
        pygame.time.delay(150)
        return True
    return False

# --------------------------
# MENU
# --------------------------
def show_menu():
    while True:
        screen.fill(BLACK)
        font = pygame.font.Font(None, 80)
        title = font.render("      Alien Invasion", True, WHITE)
        screen.blit(title, (120, 150))
        start = draw_button("START", 300, 300, 200, 60, GREEN, (0,180,0))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        if start:
            return

# --------------------------
# GAME OVER
# --------------------------
def show_game_over(score):
    while True:
        screen.fill(BLACK)
        font_big = pygame.font.Font(None, 90)
        font_small = pygame.font.Font(None, 40)
        over = font_big.render("GAME OVER", True, RED)
        screen.blit(over, (220, 150))
        score_text = font_small.render(f"Your Score: {score}", True, WHITE)
        screen.blit(score_text, (300, 250))
        retry = draw_button("REPLAY", 300, 330, 200, 60, GREEN, (0,180,0))
        quit_btn = draw_button("EXIT", 300, 420, 200, 60, RED, (180,0,0))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        if retry:
            return True
        if quit_btn:
            return False

# --------------------------
# SPAWN FUNCTIONS
# --------------------------
def spawn_chicken():
    x = random.randint(50, 750)
    y = random.randint(-100, -40)
    chicken = Chicken(x, y)
    chicken_group.add(chicken)

def spawn_boss():
    boss = BossChicken(400, 50)
    boss_group.add(boss)
    return boss

def boss_warning():
    screen.fill(BLACK)
    font = pygame.font.Font(None, 60)
    text = font.render("BOSS INCOMING!", True, RED)
    screen.blit(text, (220,250))
    pygame.display.flip()
    pygame.time.delay(2000)
    return spawn_boss()

# --------------------------
# START MENU
# --------------------------
show_menu()

# --------------------------
# MAIN LOOP
# --------------------------
running = True
while running:
    keys = pygame.key.get_pressed()

    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and player.shoot_cooldown == 0:
                bullet = Bullet(player.rect.centerx, player.rect.top)
                bullet_group.add(bullet)
                player.shoot_cooldown = 15

    # UPDATE SPRITES
    player_group.update(keys, screen.get_width())
    bullet_group.update()
    chicken_group.update()
    boss_bullet_group.update()

    # Boss update + nhận đạn
    new_bullets = []
    for boss in boss_group:
        bullets = boss.update()
        new_bullets.extend(bullets)
    for b in new_bullets:
        boss_bullet_group.add(b)

    # SPAWN CHICKENS
    if not boss_fight and chickens_spawned < total_chickens:
        if len(chicken_group) < 10:
            for _ in range(10):
                spawn_chicken()
                chickens_spawned += 1

    # CHECK LEVEL UP
    if not boss_fight and chickens_spawned >= total_chickens and len(chicken_group)==0:
        level += 1
        total_chickens = base_chickens + (level-1)*5
        chickens_spawned = 0
        if level % 3 == 0:
            boss_fight = True
            boss_warning()  # hiển thị thông báo 3s
            boss_fight = True

    # COLLISIONS
    # bullet -> chicken
    for bullet in bullet_group:
        hit_chickens = pygame.sprite.spritecollide(bullet, chicken_group, True)
        for chicken in hit_chickens:
            bullet.kill()
            score += 10

    # bullet -> boss
    for bullet in bullet_group:
        hit_boss = pygame.sprite.spritecollide(bullet, boss_group, False)
        for boss in hit_boss:
            bullet.kill()
            boss.health -= 5
            score += 5
            # Tiệt tiêu đạn boss gần boss khi bị bắn
            for b in boss_bullet_group:
                if abs(b.rect.centerx - boss.rect.centerx) < 50 and abs(b.rect.centery - boss.rect.centery) < 50:
                    b.kill()
            if boss.health <=0:
                boss.kill()
                boss_fight = False
                chickens_spawned = 0

    # boss bullet -> player
    if pygame.sprite.spritecollide(player, boss_bullet_group, True):
        player.lives -= 1

    # chicken -> player
    if pygame.sprite.spritecollide(player, chicken_group, True):
        player.lives -= 1

    # PLAYER DEATH
    if player.lives <=0:
        retry = show_game_over(score)
        if retry:
            # reset game
            score = 0
            level = 1
            total_chickens = base_chickens
            chickens_spawned = 0
            boss_fight = False
            chicken_group.empty()
            bullet_group.empty()
            boss_group.empty()
            boss_bullet_group.empty()
            player.lives = 3
            player.rect.center = (400,550)
            continue
        else:
            running = False

    # DRAW
    screen.fill(BLACK)
    player_group.draw(screen)
    bullet_group.draw(screen)
    chicken_group.draw(screen)
    boss_group.draw(screen)
    boss_bullet_group.draw(screen)

    # HUD
    font = pygame.font.Font(None,36)
    screen.blit(font.render(f"Score: {score}",True,WHITE),(10,10))
    screen.blit(font.render(f"Lives: {player.lives}",True,WHITE),(700,10))
    screen.blit(font.render(f"Level: {level}",True,WHITE),(350,10))

    # boss HP bar
    for boss in boss_group:
        pygame.draw.rect(screen, RED, (650,50,20,200))
        health_height = 200*(boss.health/boss.max_health)
        pygame.draw.rect(screen, GREEN, (650,50+200-health_height,20,health_height))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
