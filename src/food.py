import random


def generate_random_food_position(screen_width, screen_height, cell_size, snake_body=None):
    if snake_body is None:
        snake_body = []
    while True:
        x = random.randrange(0, screen_width, cell_size)
        y = random.randrange(0, screen_height, cell_size)
        pos = [x, y]
        if pos not in snake_body:
            return pos