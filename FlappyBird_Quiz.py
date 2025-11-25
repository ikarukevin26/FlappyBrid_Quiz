import pygame
import random

# Initialize pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

# Game settings
GRAVITY = 0.5
FLAP_STRENGTH = -10
PIPE_SPEED = 3
PIPE_GAP = 150

# Initialize screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird")

# Clock for FPS
clock = pygame.time.Clock()

# Font
font = pygame.font.SysFont(None, 40)

# Bird
bird_x = 50
bird_y = SCREEN_HEIGHT // 2
bird_velocity = 0

# Load bird image
bird_image = pygame.image.load(r"C:\Users\mark_\Desktop\Game_Python\Flappy_Bird\bird.png")
bird_image = pygame.transform.scale(bird_image, (40, 40))
bird_rect = bird_image.get_rect(center=(bird_x, bird_y))

# Pipes
pipe_width = 70
pipe_heights = [random.randint(100, 400)]
pipes = [{"x": 400, "height": pipe_heights[0]}]

# Score
score = 0

# Game over flag
game_over = False

# Game loop
running = True
while running:
    clock.tick(60)  # 60 FPS
    screen.fill(BLUE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and not game_over:
            bird_velocity = FLAP_STRENGTH
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
            # Reset game
            bird_y = SCREEN_HEIGHT // 2
            bird_velocity = 0
            pipes = [{"x": 400, "height": random.randint(100, 400)}]
            score = 0
            game_over = False

    if not game_over:
        # Bird physics
        bird_velocity += GRAVITY
        bird_y += bird_velocity

        # Update bird rectangle
        bird_rect.center = (bird_x, int(bird_y))
        screen.blit(bird_image, bird_rect)

        # Pipe movement
        for pipe in pipes:
            pipe["x"] -= PIPE_SPEED
            pygame.draw.rect(screen, GREEN, (pipe["x"], 0, pipe_width, pipe["height"]))
            pygame.draw.rect(screen, GREEN, (pipe["x"], pipe["height"] + PIPE_GAP, pipe_width, SCREEN_HEIGHT - pipe["height"] - PIPE_GAP))

        # Add new pipes
        if pipes[-1]["x"] < SCREEN_WIDTH - 200:
            new_height = random.randint(100, 400)
            pipes.append({"x": SCREEN_WIDTH, "height": new_height})

        # Remove off-screen pipes
        if pipes[0]["x"] < -pipe_width:
            pipes.pop(0)
            score += 1

        # Collision detection using bird_rect
        for pipe in pipes:
            pipe_rect_top = pygame.Rect(pipe["x"], 0, pipe_width, pipe["height"])
            pipe_rect_bottom = pygame.Rect(pipe["x"], pipe["height"] + PIPE_GAP, pipe_width, SCREEN_HEIGHT - pipe["height"] - PIPE_GAP)
            if bird_rect.colliderect(pipe_rect_top) or bird_rect.colliderect(pipe_rect_bottom):
                game_over = True

        # Check top and bottom boundaries
        if bird_rect.top < 0 or bird_rect.bottom > SCREEN_HEIGHT:
            game_over = True

    # Display score
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    if game_over:
        over_text = font.render("Game Over! Press R to Restart", True, BLACK)
        screen.blit(over_text, (20, SCREEN_HEIGHT // 2 - 20))

    pygame.display.flip()

pygame.quit()