import random
import pygame

try:
    from src.config import SCREEN_WIDTH, SCREEN_HEIGHT, CELL_SIZE, SNAKE_SPEED, BLACK
except ModuleNotFoundError:
    from config import SCREEN_WIDTH, SCREEN_HEIGHT, CELL_SIZE, SNAKE_SPEED, BLACK

RED = (255, 0, 0)


def generate_random_food_position():
    max_cols = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
    max_rows = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE

    food_x = random.randint(0, max_cols) * CELL_SIZE
    food_y = random.randint(0, max_rows) * CELL_SIZE

    return (food_x, food_y)


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.running = True

        self.food_pos = generate_random_food_position()
        print("Сгенерированные координаты еды:", self.food_pos)

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.screen.fill(BLACK)
            pygame.draw.rect(
                self.screen,
                RED,
                pygame.Rect(self.food_pos[0], self.food_pos[1], CELL_SIZE, CELL_SIZE),
            )
            pygame.display.flip()
            self.clock.tick(SNAKE_SPEED)

        pygame.quit()
