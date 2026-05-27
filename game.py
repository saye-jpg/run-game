import pygame
import random

pygame.init()

# ---------------- SCREEN ----------------
WIDTH, HEIGHT = 500, 700
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Temple Run Style Game")

# ---------------- COLORS ----------------
WHITE = (255, 255, 255)
RED = (200, 0, 0)
BLACK = (0, 0, 0)
GRAY = (50, 50, 50)

clock = pygame.time.Clock()

# ---------------- PLAYER ----------------
class Player:
    def __init__(self):
        self.lane = 1  # 0,1,2 lanes
        self.x_positions = [150, 250, 350]
        self.y = 550
        self.size = 40

    def move(self, direction):
        if direction == "left" and self.lane > 0:
            self.lane -= 1
        if direction == "right" and self.lane < 2:
            self.lane += 1

    def draw(self):
        pygame.draw.rect(
            win, RED,
            (self.x_positions[self.lane], self.y, self.size, self.size)
        )


# ---------------- OBSTACLE ----------------
class Obstacle:
    def __init__(self):
        self.lane = random.randint(0, 2)
        self.x_positions = [150, 250, 350]
        self.y = -50
        self.speed = 6

    def move(self):
        self.y += self.speed

    def draw(self):
        pygame.draw.rect(
            win, WHITE,
            (self.x_positions[self.lane], self.y, 40, 40)
        )


# ---------------- COLLISION ----------------
def collision(player, obs):
    return player.lane == obs.lane and obs.y > 520


# ---------------- GAME LOOP ----------------
def game():
    player = Player()
    obstacles = []
    score = 0
    running = True

    spawn_timer = 0

    while running:
        clock.tick(60)
        win.fill(BLACK)

        # ROAD LINES (simple 3D illusion)
        for i in range(0, HEIGHT, 40):
            pygame.draw.line(win, GRAY, (200, i), (200, i+20), 2)
            pygame.draw.line(win, GRAY, (300, i), (300, i+20), 2)

        # EVENTS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    player.move("left")
                if event.key == pygame.K_RIGHT:
                    player.move("right")

        # OBSTACLE SPAWN
        spawn_timer += 1
        if spawn_timer > 40:
            obstacles.append(Obstacle())
            spawn_timer = 0

        # MOVE OBSTACLES
        for obs in obstacles:
            obs.move()

            if collision(player, obs):
                print("💥 GAME OVER | Score:", score)
                running = False

        # REMOVE OFF SCREEN
        obstacles = [o for o in obstacles if o.y < HEIGHT]

        # SCORE
        score += 1

        # DRAW PLAYER
        player.draw()

        # DRAW OBSTACLES
        for obs in obstacles:
            obs.draw()

        # SCORE UI
        font = pygame.font.SysFont("Arial", 30)
        text = font.render(f"Score: {score}", True, WHITE)
        win.blit(text, (10, 10))

        pygame.display.update()

    pygame.quit()


game()