import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 400
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Game settings
CAR_WIDTH = 50
CAR_HEIGHT = 80
OBSTACLE_WIDTH = 50
OBSTACLE_HEIGHT = 50
OBSTACLE_SPEED = 5
OBSTACLE_FREQUENCY = 25
FPS = 30

CLOCK = pygame.time.Clock()
FONT = pygame.font.Font(None, 32)


def draw_car(x, y):
    """Draw the player's car."""
    pygame.draw.rect(SCREEN, RED, (x, y, CAR_WIDTH, CAR_HEIGHT))


def draw_obstacle(x, y):
    """Draw an obstacle."""
    pygame.draw.rect(SCREEN, WHITE, (x, y, OBSTACLE_WIDTH, OBSTACLE_HEIGHT))


def draw_score(score):
    """Display the current score."""
    score_surface = FONT.render(f"Score: {score}", True, WHITE)
    SCREEN.blit(score_surface, (10, 10))


def game_loop():
    car_x = WIDTH // 2 - CAR_WIDTH // 2
    car_y = HEIGHT - CAR_HEIGHT - 10
    car_speed = 5

    score = 0
    obstacles = []
    game_running = True

    while game_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and car_x > 0:
            car_x -= car_speed
        if keys[pygame.K_RIGHT] and car_x < WIDTH - CAR_WIDTH:
            car_x += car_speed

        SCREEN.fill(BLACK)

        # Randomly create obstacles.
        if random.randrange(0, 100) < OBSTACLE_FREQUENCY:
            obstacle_x = random.randrange(0, WIDTH - OBSTACLE_WIDTH + 1)
            obstacles.append([obstacle_x, -OBSTACLE_HEIGHT])

        car_rect = pygame.Rect(car_x, car_y, CAR_WIDTH, CAR_HEIGHT)

        for obstacle in obstacles[:]:
            obstacle[1] += OBSTACLE_SPEED
            draw_obstacle(obstacle[0], obstacle[1])

            obstacle_rect = pygame.Rect(
                obstacle[0], obstacle[1], OBSTACLE_WIDTH, OBSTACLE_HEIGHT
            )
            if car_rect.colliderect(obstacle_rect):
                game_running = False
                break

            if obstacle[1] > HEIGHT:
                obstacles.remove(obstacle)
                score += 1

        draw_car(car_x, car_y)
        draw_score(score)
        pygame.display.flip()
        CLOCK.tick(FPS)

    pygame.quit()
    print(f"Game Over! Your Score: {score}")


if __name__ == "__main__":
    game_loop()
