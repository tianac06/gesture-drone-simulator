import cv2
import mediapipe as mp
import pygame
import math

# ---------------- PYGAME SETUP ----------------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gesture Drone Control")
clock = pygame.time.Clock()

drone_x = 400
drone_y = 300

vel_x = 0
vel_y = 0

# Physics settings
acceleration = 0.5
friction = 0.95
max_speed = 10

# Radar
radar_angle = 0

# ---------------- MEDIAPIPE SETUP ----------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

# ---------------- FUNCTIONS ----------------
def count_fingers(hand_landmarks):
    tips = [8, 12, 16, 20]
    fingers = []

    for tip in tips:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers


def draw_grid(surface):
    color = (30, 30, 30)
    for x in range(0, WIDTH, 40):
        pygame.draw.line(surface, color, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, 40):
        pygame.draw.line(surface, color, (0, y), (WIDTH, y))


def draw_radar(surface, center):
    global radar_angle

    # Radar circles
    for r in range(50, 300, 50):
        pygame.draw.circle(surface, (0, 100, 0), center, r, 1)

    # Sweep line
    end_x = center[0] + 300 * math.cos(radar_angle)
    end_y = center[1] + 300 * math.sin(radar_angle)

    pygame.draw.line(surface, (0, 255, 0), center, (end_x, end_y), 2)

    radar_angle += 0.03


gesture = "HOVER"

# ---------------- MAIN LOOP ----------------
running = True
while running:

    # -------- CAMERA PART --------
    success, img = cap.read()
    if not success:
        break

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

            fingers = count_fingers(handLms)
            total = sum(fingers)

            # Gesture mapping
            if total == 0:
                gesture = "LAND"
            elif total == 1:
                gesture = "UP"
            elif total == 2:
                gesture = "LEFT"
            elif total == 3:
                gesture = "RIGHT"
            elif total == 4:
                gesture = "HOVER"
            else:
                gesture = "UNKNOWN"

    # Show camera window
    cv2.putText(img, f"Gesture: {gesture}", (10, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
    cv2.imshow("Camera", img)

    # -------- PYGAME PART --------
    screen.fill((5, 5, 5))
    draw_grid(screen)

    # Radar UI
    draw_radar(screen, (WIDTH // 2, HEIGHT // 2))

    # Movement (physics-based)
    if gesture == "UP":
        vel_y -= acceleration
    elif gesture == "LAND":
        vel_y += acceleration
    elif gesture == "LEFT":
        vel_x -= acceleration
    elif gesture == "RIGHT":
        vel_x += acceleration

    # Apply friction
    vel_x *= friction
    vel_y *= friction

    # Limit speed
    vel_x = max(-max_speed, min(max_speed, vel_x))
    vel_y = max(-max_speed, min(max_speed, vel_y))

    # Update position
    drone_x += vel_x
    drone_y += vel_y

    # Keep inside screen
    drone_x = max(0, min(WIDTH - 60, drone_x))
    drone_y = max(0, min(HEIGHT - 30, drone_y))

    # -------- DRAW DRONE WITH GLOW --------
    for i in range(5):
        pygame.draw.rect(
            screen,
            (0, 255, 0),
            (int(drone_x - i), int(drone_y - i), 60 + i * 2, 30 + i * 2),
            1
        )

    pygame.draw.rect(screen, (0, 255, 0),
                     (int(drone_x), int(drone_y), 60, 30))

    # -------- UI TEXT --------
    font = pygame.font.Font(None, 36)
    text = font.render(f"Gesture: {gesture}", True, (0, 255, 0))
    screen.blit(text, (20, 20))

    pygame.display.update()
    clock.tick(60)

    # -------- EXIT --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if cv2.waitKey(1) & 0xFF == ord('q'):
        running = False

# -------- CLEANUP --------
cap.release()
cv2.destroyAllWindows()
pygame.quit()