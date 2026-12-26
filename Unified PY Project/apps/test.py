import sys
import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing Ball")

NAVY_BLUE = (15, 23, 42)
BRIGHT_CYAN = (6, 182, 212)

circle_x = WIDTH // 2
circle_y = HEIGHT // 2
radius = 25
speed_x = 5
speed_y = 4

clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    circle_x += speed_x
    circle_y += speed_y

    if circle_x - radius <= 0 or circle_x + radius >= WIDTH:
        speed_x *= -1

    if circle_y - radius <= 0 or circle_y + radius >= HEIGHT:
        speed_y *= -1

    screen.fill(NAVY_BLUE)

    pygame.draw.circle(screen, BRIGHT_CYAN, (circle_x, circle_y), radius)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
sys.exit()