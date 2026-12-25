from turtle import position

import pygame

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


def draw_grid(positions):
    for row in range(GRID_HEIGHT):
        pygame.draw.line(display, BLACK, (0, row * CELL_SIZE), (WIDTH, row * CELL_SIZE))


def draw_grid_2(positions):
    for col in range(GRID_WIDTH):
        pygame.draw.line(display, BLACK, (col * CELL_SIZE, 0), (col * CELL_SIZE, HEIGHT))


def main():
    running = True

    positions = set()
    while running:
        clock.tick(FPS)  # Предотвращает избыточно быстрое выполнение

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        display.fill(GREY)
        draw_grid(positions)
        draw_grid_2(positions)
        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()
