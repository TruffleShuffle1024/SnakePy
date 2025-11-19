import pygame
import sys
import random

# High score file
HIGH_SCORE_FILE = 'high_score.txt'

def load_high_score():
    """Load high score from file"""
    try:
        with open(HIGH_SCORE_FILE, 'r') as f:
            return int(f.read())
    except:
        return 0

def save_high_score(score):
    """Save high score to file"""
    with open(HIGH_SCORE_FILE, 'w') as f:
        f.write(str(score))

# Initialize pygame
pygame.init()

# Initialize sound mixer
pygame.mixer.init()

# We'll use pygame's built-in channel system for simple beeps
# Create a simple beep by playing a note
def play_eat_sound():
    """Play eating sound"""
    pass  # We'll skip for now

def play_game_over_sound():
    """Play game over sound"""
    pass  # We'll skip for now

# Colors (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption("Snake")

# Clock for controlling frame rate
clock = pygame.time.Clock()
initial_fps = 10
FPS = initial_fps # Snake speed (frames per second)

# Score
score = 0
high_score = load_high_score()
font = pygame.font.Font(None, 36)

# Snake settings
BLOCK_SIZE = 20  # Size of each snake segment
snake_pos = [300, 200]  # Starting position (center of screen)
snake_body = [[300, 200], [280, 200], [260, 200]]  # Initial body (3 segments)
snake_direction = 'RIGHT'  # Starting direction

# Food settings
food_pos = [random.randrange(1, 30) * BLOCK_SIZE, random.randrange(1, 20) * BLOCK_SIZE]
food_spawned = True

def game_over_screen(score):
    """Display game over screen"""
    screen.fill(BLACK)

    # Game over text
    game_over_text = font.render('GAME OVER', True, RED)
    score_text = font.render(f'Final Score: {score}', True, WHITE)
    restart_text = font.render('Press SPACE to Restart or Q to Quit', True, WHITE)

    # Center the text
    screen.blit(game_over_text, (600 // 2 - game_over_text.get_width() // 2, 150))
    screen.blit(score_text, (600 // 2 - score_text.get_width() // 2, 200))
    screen.blit(restart_text, (600 // 2 - restart_text.get_width() // 2, 250))

    pygame.display.flip()

# Main game function
def reset_game():
    """Reset game variables"""
    global snake_pos, snake_body, snake_direction, food_pos, food_spawned, score, FPS
    snake_pos = [300, 200]
    snake_body = [[300, 200], [280, 200], [260, 200]]
    snake_direction = 'RIGHT'
    food_pos = [random.randrange(1, 30) * BLOCK_SIZE, random.randrange(1, 20) * BLOCK_SIZE]
    food_spawned = True
    score = 0
    FPS = initial_fps

# Main game loop
game_active = True
running = True
while running:
    if game_active:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Keyboard controls
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and snake_direction != 'DOWN':
                    snake_direction = 'UP'
                elif event.key == pygame.K_DOWN and snake_direction != 'UP':
                    snake_direction = 'DOWN'
                elif event.key == pygame.K_LEFT and snake_direction != 'RIGHT':
                    snake_direction = 'LEFT'
                elif event.key == pygame.K_RIGHT and snake_direction != 'LEFT':
                    snake_direction = 'RIGHT'

        # Move snake
        if snake_direction == 'UP':
            snake_pos[1] -= BLOCK_SIZE
        elif snake_direction == 'DOWN':
            snake_pos[1] += BLOCK_SIZE
        elif snake_direction == 'LEFT':
            snake_pos[0] -= BLOCK_SIZE
        elif snake_direction == 'RIGHT':
            snake_pos[0] += BLOCK_SIZE

        # Check if snake ate food
        if snake_pos[0] == food_pos[0] and snake_pos[1] == food_pos[1]:
            score += 10
            # Increase speed every 50 points
            if score % 50 == 0 and FPS < 20:
                FPS += 1
            food_spawned = False
        else:
            # Remove tail (only if didn't eat food)
            snake_body.pop()

        # Spawn new food
        if not food_spawned:
            food_pos = [random.randrange(1, 30) * BLOCK_SIZE, random.randrange(1, 20) * BLOCK_SIZE]
            food_spawned = True

        # Add new head position
        snake_body.insert(0, list(snake_pos))

        # Check if snake hit the wall
        if (snake_pos[0] < 0 or snake_pos[0] >= 570 or
                snake_pos[1] < 0 or snake_pos[1] >= 370):
            game_active = False
            if score > high_score:
                high_score = score
                save_high_score(high_score)

        # Check if snake hit itself
        for segment in snake_body[1:]:
            if snake_pos[0] == segment[0] and snake_pos[1] == segment[1]:
                game_active = False
                if score > high_score:
                    high_score = score
                    save_high_score(high_score)

        # Fill screen with black
        screen.fill(BLACK)
        pygame.draw.rect(screen, (30, 30, 30), (600, 0, 200, 400))  # Gray sidebar

        # Draw snake
        for segment in snake_body:
            pygame.draw.rect(screen, GREEN, (segment[0], segment[1], BLOCK_SIZE, BLOCK_SIZE))

        # Draw food
        pygame.draw.rect(screen, RED, (food_pos[0], food_pos[1], BLOCK_SIZE, BLOCK_SIZE))

        # Display score
        score_text = font.render(f'Score: {score}', True, WHITE)
        screen.blit(score_text, (610, 10))
        high_score_text = font.render(f'High Score: {high_score}', True, WHITE)
        screen.blit(high_score_text, (610, 50))
        speed_text = font.render(f'Speed: {FPS}', True, WHITE)
        screen.blit(speed_text, (610, 90))

        # Update display
        pygame.display.flip()

    else:
        # Game over screen
        game_over_screen(score)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    reset_game()
                    game_active = True
                elif event.key == pygame.K_q:
                    running = False

    clock.tick(FPS)

# Quit
pygame.quit()
sys.exit()