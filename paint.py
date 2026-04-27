import pygame
import datetime

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TSIS 2 Paint")

canvas = pygame.Surface((WIDTH, HEIGHT))
canvas.fill((255, 255, 255))

clock = pygame.time.Clock()

# ----------------- tools -----------------
tool = "pen"

drawing = False
last_pos = None

start_pos = None
temp_surface = None

# brush size
brush_sizes = [2, 5, 10]
brush_index = 1
brush_size = brush_sizes[brush_index]

# text tool
font = pygame.font.SysFont("Arial", 24)
text = ""
text_pos = None
typing = False


# ----------------- flood fill -----------------
def flood_fill(surface, x, y, color):
    target = surface.get_at((x, y))
    if target == color:
        return

    stack = [(x, y)]

    while stack:
        cx, cy = stack.pop()

        if 0 <= cx < WIDTH and 0 <= cy < HEIGHT:
            current = surface.get_at((cx, cy))
            if current == target:
                surface.set_at((cx, cy), color)

                stack.append((cx + 1, cy))
                stack.append((cx - 1, cy))
                stack.append((cx, cy + 1))
                stack.append((cx, cy - 1))


running = True

# ----------------- main loop -----------------
while running:

    temp_surface = None

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # ---------------- tools switch ----------------
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_p:
                tool = "pen"

            if event.key == pygame.K_l:
                tool = "line"

            if event.key == pygame.K_f:
                tool = "fill"

            if event.key == pygame.K_t:
                tool = "text"

            # brush size
            if event.key == pygame.K_1:
                brush_index = 0
            if event.key == pygame.K_2:
                brush_index = 1
            if event.key == pygame.K_3:
                brush_index = 2

            brush_size = brush_sizes[brush_index]

            # save
            if event.key == pygame.K_s and pygame.key.get_mods() & pygame.KMOD_CTRL:
                name = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                pygame.image.save(canvas, f"TSIS2_{name}.png")
                print("saved")

        # ---------------- pen ----------------
        if tool == "pen":

            if event.type == pygame.MOUSEBUTTONDOWN:
                drawing = True
                last_pos = event.pos

            if event.type == pygame.MOUSEBUTTONUP:
                drawing = False
                last_pos = None

            if event.type == pygame.MOUSEMOTION and drawing:
                pygame.draw.line(canvas, (0, 0, 0), last_pos, event.pos, brush_size)
                last_pos = event.pos

        # ---------------- line tool ----------------
        if tool == "line":

            if event.type == pygame.MOUSEBUTTONDOWN:
                start_pos = event.pos

            if event.type == pygame.MOUSEMOTION and start_pos:
                temp_surface = canvas.copy()
                pygame.draw.line(temp_surface, (0, 0, 0), start_pos, event.pos, brush_size)

            if event.type == pygame.MOUSEBUTTONUP:
                pygame.draw.line(canvas, (0, 0, 0), start_pos, event.pos, brush_size)
                start_pos = None

        # ---------------- fill ----------------
        if tool == "fill" and event.type == pygame.MOUSEBUTTONDOWN:
            flood_fill(canvas, *event.pos, (0, 0, 0))

        # ---------------- text ----------------
        if tool == "text":

            if event.type == pygame.MOUSEBUTTONDOWN:
                text_pos = event.pos
                typing = True
                text = ""

            if event.type == pygame.KEYDOWN and typing:

                if event.key == pygame.K_RETURN:
                    img = font.render(text, True, (0, 0, 0))
                    canvas.blit(img, text_pos)
                    typing = False

                elif event.key == pygame.K_ESCAPE:
                    typing = False

                elif event.key == pygame.K_BACKSPACE:
                    text = text[:-1]

                else:
                    text += event.unicode

    # ---------------- draw ----------------
    screen.fill((200, 200, 200))

    if temp_surface:
        screen.blit(temp_surface, (0, 0))
    else:
        screen.blit(canvas, (0, 0))

    pygame.display.update()
    clock.tick(60)

pygame.quit()