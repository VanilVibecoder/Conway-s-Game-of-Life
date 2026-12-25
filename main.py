import random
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


def gen(number: int):
    return set(
        [
            (random.randrange(0, GRID_HEIGHT), random.randrange(0, GRID_WIDTH))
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

    positions = set()
    positions.add((10, 10))
    while running:
        clock.tick(FPS)  # Предотвращает избыточно быстрое выполнение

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
                    
                if event.key == pygame.K_g:
                    positions = gen(random.randint(2, 5) * CELL_SIZE)

        display.fill(GREY)
        draw_grid(positions)
        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()
