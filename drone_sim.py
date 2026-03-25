import pygame

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Drone Simulator")

clock = pygame.time.Clock()

# Drone position
drone_x = 400
drone_y = 300
speed = 5

# Default state
gesture = "HOVER"

running = True
while running:
    screen.fill((0, 0, 0))  # black background

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Movement logic
    if gesture == "MOVE":
        drone_y -= speed
    elif gesture == "LAND":
        drone_y += speed
    elif gesture == "HOVER":
        pass

    # Draw drone
    pygame.draw.rect(screen, (0, 255, 0), (drone_x, drone_y, 60, 30))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
