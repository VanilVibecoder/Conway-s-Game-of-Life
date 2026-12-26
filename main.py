import random
from turtle import position
import pygame
from pygame.mixer_music import play


pygame.init()


BLACK = (0, 0, 0)
GREY = (32, 37, 32)
GREEN = (57, 255, 20)  # живая клетка

WIDTH, HEIGHT = 1000, 1000  # размер экрана
CELL_SIZE = 25  # размер клетки в пикселях

GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE
FPS = 60  # КАДРЫ В СЕКУНДУ


display = pygame.display.set_mode((WIDTH, HEIGHT))  # Создаёт окно
clock = pygame.time.Clock()  # Позволяет управлять частотой кадров


def adjust_grid(positions):
    all_neighbors = set()
    new_positions = set()

    for position in positions:
        neighbors = get_neighbors(position)
        all_neighbors.update(neighbors)  # type: ignore

        neighbors = list(filter(lambda x: x in positions, neighbors))  # type: ignore

        if len(neighbors) in [2, 3]:
            new_positions.add(position)

    for position in all_neighbors:
        neighbors = get_neighbors(position)
        neighbors = list(filter(lambda x: x in positions, neighbors))  # type: ignore

        if len(neighbors) == 3:
            new_positions.add(position)

    return new_positions


def get_neighbors(pos):
    x, y = pos

    neighbors = []

    for dx in [-1, 0, 1]:
        if x + dx < 0 or x + dx >= GRID_WIDTH:
            continue
        for dy in [-1, 0, 1]:
            if y + dy < 0 or y + dy >= GRID_HEIGHT:
                continue
            if dx == 0 and dy == 0:
                continue

            neighbors.append((x + dx, y + dy))

    return neighbors


def gen(number: int):
    return set(
        [
            (random.randrange(0, GRID_WIDTH), random.randrange(0, GRID_HEIGHT))
            for _ in range(number)
        ]
    )


def draw_grid(positions):
    for position in positions:
        col, row = position
        top_left = ((col * CELL_SIZE), (row * CELL_SIZE))

        pygame.draw.rect(display, GREEN, (*top_left, CELL_SIZE, CELL_SIZE))

    for row in range(GRID_HEIGHT):
        pygame.draw.line(display, BLACK, (0, row * CELL_SIZE), (WIDTH, row * CELL_SIZE))

    for col in range(GRID_WIDTH):
        pygame.draw.line(
            display, BLACK, (col * CELL_SIZE, 0), (col * CELL_SIZE, HEIGHT)
        )


def main():
    running = True
    playing = False

    count = 0
    update_freq = 120

    positions = set()
    positions.add((10, 10))
    while running:
        clock.tick(FPS)  # Предотвращает избыточно быстрое выполнение

        if playing:
            count += 1

        if count >= update_freq:
            count = 0
            positions = adjust_grid(positions)

        pygame.display.set_caption("Playing" if playing else "Paused")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # нажатие мышкой на экран
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                col = x // CELL_SIZE
                row = y // CELL_SIZE
                pos = (col, row)

                if pos in positions:
                    positions.remove(pos)
                else:
                    positions.add(pos)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    playing = not playing
                    print(playing)

                if event.key == pygame.K_c:
                    positions = set()
                    playing = False
                    count = 0

                if event.key == pygame.K_g:
                    positions = gen(random.randint(4, 8) * CELL_SIZE)

        display.fill(GREY)  # заливка серым
        draw_grid(positions)  # нарисовать сетку
        pygame.display.update()  # отрисовывать x мс кадров (что то в этом духе)

    pygame.quit()


if __name__ == "__main__":
    main()
