import pygame
import random


pygame.init()
pygame.mixer.init()


WIN_X = 1024
WIN_Y = 720
window = pygame.display.set_mode((WIN_X, WIN_Y))
pygame.display.set_caption("ПАБГ")


WHITE = (255, 255, 255)


bg_image = pygame.image.load("background.jpg")
bg_image = pygame.transform.scale(bg_image, (WIN_X, WIN_Y))

ship_img = pygame.image.load("ship.png")
ship_img = pygame.transform.scale(ship_img, (150, 150))
SHIP_WIDTH, SHIP_HEIGHT = ship_img.get_size()

enemy_img = pygame.image.load("Стэт.png")
enemy_img = pygame.transform.scale(enemy_img, (250, 150))
ENEMY_WIDTH, ENEMY_HEIGHT = enemy_img.get_size()

try:
    laser_sound = pygame.mixer.Sound("laser.wav")
    laser_sound.set_volume(0.5)
except FileNotFoundError:
    laser_sound = None
    print("Warning: laser.wav not found - sound disabled")

PLAYER_SPEED = 7
BULLET_SPEED = -10
ENEMY_SPEED = 3
SHOOT_DELAY = 15
BULLET_WIDTH = 5
BULLET_HEIGHT = 10

player_x = WIN_X // 2 - SHIP_WIDTH // 2
player_y = WIN_Y - SHIP_HEIGHT - 10

bullets = []

enemies = []
for _ in range(5):
    x = random.randint(0, WIN_X - ENEMY_WIDTH)
    y = random.randint(-ENEMY_HEIGHT, 0)
    enemies.append(pygame.Rect(x, y, ENEMY_WIDTH, ENEMY_HEIGHT))

score = 0
shot_timer = 0

clock = pygame.time.Clock()
running = True

def clamp(value, min_value, max_value):
    return max(min_value, min(value, max_value))

def fire():
    center_x = player_x + SHIP_WIDTH // 2 - BULLET_WIDTH // 2
    main_bullet = pygame.Rect(center_x, player_y, BULLET_WIDTH, BULLET_HEIGHT)
    bullets.append(main_bullet)

    left_wing_x = player_x + 20
    left_bullet = pygame.Rect(left_wing_x, player_y + 40, BULLET_WIDTH, BULLET_HEIGHT)
    bullets.append(left_bullet)

    if laser_sound:
        laser_sound.play()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and shot_timer <= 0:
                fire()
                shot_timer = SHOOT_DELAY

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        player_x -= PLAYER_SPEED
    if keys[pygame.K_d]:
        player_x += PLAYER_SPEED
    if keys[pygame.K_w]:
        player_y -= PLAYER_SPEED
    if keys[pygame.K_s]:
        player_y += PLAYER_SPEED

    player_x = clamp(player_x, 0, WIN_X - SHIP_WIDTH)
    player_y = clamp(player_y, 0, WIN_Y - SHIP_HEIGHT)

    if shot_timer > 0:
        shot_timer -= 1

    for bullet in bullets[:]:
        bullet.y += BULLET_SPEED
        if bullet.y + BULLET_HEIGHT < 0 or bullet.y > WIN_Y:
            bullets.remove(bullet)

    for enemy in enemies:
        enemy.y += ENEMY_SPEED

        if enemy.y > WIN_Y:
            enemy.x = random.randint(0, WIN_X - ENEMY_WIDTH)
            enemy.y = -ENEMY_HEIGHT

    for bullet in bullets[:]:
        for enemy in enemies[:]:
            if bullet.colliderect(enemy):

                bullets.remove(bullet)
                enemy.x = random.randint(0, WIN_X - ENEMY_WIDTH)
                enemy.y = -ENEMY_HEIGHT
                score += 10
                break


    window.blit(bg_image, (0, 0))
    window.blit(ship_img, (player_x, player_y))

    for enemy in enemies:
        window.blit(enemy_img, (enemy.x, enemy.y))

    for bullet in bullets:
        pygame.draw.rect(window, WHITE, bullet)

    font = pygame.font.Font(None, 36)
    score_text = font.render(f"Score: {score}", True, WHITE)
    window.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()