# filename: snake_game.py

import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 400

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Snake settings
SNAKE_SIZE = 20
SNAKE_SPEED = 10

# Initialize screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Clock for controlling the frame rate
clock = pygame.time.Clock()

# Function to display game over message
def game_over():
    font = pygame.font.Font(None, 50)
    text = font.render("Game Over!", True, RED)
    screen.blit(text, (WIDTH // 2 - 100, HEIGHT // 2 - 25))
    pygame.display.flip()
    pygame.time.wait(2000)
    pygame.quit()
    sys.exit()

# Main game loop
def main():
    # Initial snake position and movement
    snake_pos = [100, 50]
    snake_body = [[100, 50], [90, 50], [80, 50]]
    direction = 'RIGHT'
    change_to = direction

    # Food position
    food_pos = [random.randrange(1, WIDTH // SNAKE_SIZE) * SNAKE_SIZE,
                random.randrange(1, HEIGHT // SNAKE_SIZE) * SNAKE_SIZE]
    food_spawn = True

    score = 0

    while True:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != 'DOWN':
                    change_to = 'UP'
                elif event.key == pygame.K_DOWN and direction != 'UP':
                    change_to = 'DOWN'
                elif event.key == pygame.K_LEFT and direction != 'RIGHT':
                    change_to = 'LEFT'
                elif event.key == pygame.K_RIGHT and direction != 'LEFT':
                    change_to = 'RIGHT'

        # Change direction
        direction = change_to

        # Update snake position
        if direction == 'UP':
            snake_pos[1] -= SNAKE_SIZE
        if direction == 'DOWN':
            snake_pos[1] += SNAKE_SIZE
        if direction == 'LEFT':
            snake_pos[0] -= SNAKE_SIZE
        if direction == 'RIGHT':
            snake_pos[0] += SNAKE_SIZE

        # Snake body growing mechanism
        # If food is eaten, the snake grows
        snake_body.insert(0, list(snake_pos))
        if snake_pos == food_pos:
            score += 1
            food_spawn = False
        else:
            snake_body.pop()

        # Spawn food
        if not food_spawn:
            food_pos = [random.randrange(1, WIDTH // SNAKE_SIZE) * SNAKE_SIZE,
                        random.randrange(1, HEIGHT // SNAKE_SIZE) * SNAKE_SIZE]
        food_spawn = True

        # Fill screen with black
        screen.fill(BLACK)

        # Draw the snake
        for block in snake_body:
            pygame.draw.rect(screen, GREEN, pygame.Rect(block[0], block[1], SNAKE_SIZE, SNAKE_SIZE))

        # Draw the food
        pygame.draw.rect(screen, RED, pygame.Rect(food_pos[0], food_pos[1], SNAKE_SIZE, SNAKE_SIZE))

        # Check for collisions
        # If the snake hits the wall, the game ends
        if (snake_pos[0] < 0 or snake_pos[0] >= WIDTH or
                snake_pos[1] < 0 or snake_pos[1] >= HEIGHT):
            game_over()

        # If the snake hits itself, the game ends
        for block in snake_body[1:]:
            if snake_pos == block:
                game_over()

        # Update the screen
        pygame.display.update()

        # Control the frame rate
        clock.tick(SNAKE_SPEED + score // 2)  # Increase speed as score increases

# Run the game
if __name__ == "__main__":
    main()