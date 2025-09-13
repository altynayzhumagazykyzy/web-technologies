import pygame
import random
import json

# Game Settings
WIDTH, HEIGHT = 1000, 800
GRID_SIZE = 20

YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
SNAKE_SPEED = 8

# Snake Class
class Snake:
    def __init__(self):
        self.body = [(WIDTH // 2, HEIGHT // 2)]
        self.direction = (GRID_SIZE, 0)  # Moves right initially
        self.growing = False

    def move(self):
        head_x, head_y = self.body[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])

        # Check for collision with itself
        if new_head in self.body or new_head[0] < 0 or new_head[1] < 0 or new_head[0] >= WIDTH or new_head[1] >= HEIGHT:
            return False

        self.body.insert(0, new_head)
        if not self.growing:
            self.body.pop()
        else:
            self.growing = False
        return True

    def grow(self):
        self.growing = True

    def change_direction(self, new_direction):
        opposite = (-self.direction[0], -self.direction[1])
        if new_direction != opposite:  # Prevent moving backwards
            self.direction = new_direction


# Food Class
class Food:
    def __init__(self):
        self.position = self.spawn_food()

    def spawn_food(self):
        x = random.randint(0, (WIDTH // GRID_SIZE) - 1) * GRID_SIZE
        y = random.randint(0, (HEIGHT // GRID_SIZE) - 1) * GRID_SIZE
        return (x, y)

    def respawn(self):
        self.position = self.spawn_food()


# Load High Score from File
def load_high_score():
    try:
        with open("high_score.json", "r") as file:
            return json.load(file)["high_score"]
    except (FileNotFoundError, json.JSONDecodeError):
        return 0

# Save High Score to File
def save_high_score(score):
    with open("high_score.json", "w") as file:
        json.dump({"high_score": score}, file)

# Main Game Loop
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake Game")

    clock = pygame.time.Clock()
    snake = Snake()
    food = Food()
    score = 0
    high_score = load_high_score()

    running = True
    while running:
        screen.fill(YELLOW)

        # Handle Events (Keyboard Input)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    snake.change_direction((0, -GRID_SIZE))
                elif event.key == pygame.K_DOWN:
                    snake.change_direction((0, GRID_SIZE))
                elif event.key == pygame.K_LEFT:
                    snake.change_direction((-GRID_SIZE, 0))
                elif event.key == pygame.K_RIGHT:
                    snake.change_direction((GRID_SIZE, 0))

        # Move Snake
        if not snake.move():
            running = False  # Game Over if Collision Occurs

        # Check If Snake Eats Food
        if snake.body[0] == food.position:
            snake.grow()
            food.respawn()
            score += 10
            if score > high_score:
                high_score = score
                save_high_score(high_score)

        # Draw Snake
        for segment in snake.body:
            pygame.draw.rect(screen, GREEN, (*segment, GRID_SIZE, GRID_SIZE))

        # Draw Food
        pygame.draw.rect(screen, RED, (*food.position, GRID_SIZE, GRID_SIZE))

        # Draw Score & High Score
        font = pygame.font.Font(None, 24)
        score_text = font.render(f"Score: {score}  High Score: {high_score}", True, BLUE)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()  # Update Screen
        clock.tick(SNAKE_SPEED)

    pygame.quit()

if __name__ == "__main__":
    main()
