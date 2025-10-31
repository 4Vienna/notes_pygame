import pygame
import random
import math
#NOTE: EQUATION for the distance between two points (used for collision detection)
# distance = sqrt((x2 - x1)^2 + (y2 - y1)^2)


# Initialize Pygame
pygame.init()

# background image
background = pygame.image.load('background.jpg')
scaled_background = pygame.transform.scale(background, (800, 600))

# Set up display
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space Invaders")
#When dealing with images in python make sure you are using ones that are 32x32 for icons. Other image should be the size you want them to be (They can be adjusted with pygame but it's best to use the right size from the start)
pygame_icon = pygame.image.load('ufo.png')
pygame.display.set_icon(pygame_icon)

# player setup
# images from https://www.flaticon.com/
# background from 
player_img = pygame.image.load('spaceship.png')
player_x = 370
player_y = 520
player_change = 0
score = 0

# Enemy setup
enemy_img = pygame.image.load('alien.png')
enemy_x = random.randint(0, 800 - 64)
enemy_y = random.randint(0, 150)
enemy_x_change = 0.08
enemy_y_change = 20

# Bullet Setup
bullet_img = pygame.image.load('bullet.png')
rotated_bullet = pygame.transform.rotate(bullet_img, 90)
bullet_x = player_x + 16
bullet_y = player_y + 10
bullet_y_change = -0.3
bullet_state = "ready"  # "ready" - You can't see the bullet on the screen; "fire" - The bullet is currently moving

# Functions to draw the player and enemy on the screen
def player():
    screen.blit(player_img, (player_x, player_y))

def enemy():
    screen.blit(enemy_img, (enemy_x, enemy_y))

# Shoot bullet function
def shoot_bullet():
    global bullet_state
    bullet_state = "fire"
    screen.blit(rotated_bullet, (bullet_x, bullet_y))

def is_collision():
    distance = math.sqrt((enemy_x - bullet_x) ** 2 + (enemy_y - bullet_y) ** 2) 
    if distance < 27:
        return True
    return False

# Game main loop
running = True
while running:

    #Loop to handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        keys = pygame.key.get_pressed() #List of all of the keys being pressed
        if event.type == pygame.KEYDOWN: #When a key is being held down/pressed
            # Move player left or right using arrow keys
            if keys[pygame.K_LEFT]:
                #NOTE: You can adjust the number to make the player move faster or slower
                player_change = -0.3
            if keys[pygame.K_RIGHT]:
                player_change = 0.3
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    # Get the current x coordinate of the spaceship
                    bullet_x = player_x
                    shoot_bullet()
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                player_change = 0  # Stop movement when key is released

    # Fill the screen with black
    #Screen needs to alway be first! All other items that get added are stacked on top in the order they are added
    screen.fill((0, 0, 0))
    # Draw the background image
    screen.blit(scaled_background, (0, 0)) #Causes loop to run slower because it has to render the image ever time
    # You can make an item move continuously increasing or decreasing its position each frame
    player_y -= 0  # Example of continuous movement (currently does nothing)
    player_x += player_change
    enemy_x += enemy_x_change
    # Boundary checking for player
    if player_x <= 0:
        player_x = 0
    elif player_x >= 736:
        player_x = 736

    # Boundary checking for enemy
    if enemy_x <= 0:
        enemy_x = 0
        enemy_x_change = 0.1
        enemy_y += enemy_y_change
    elif enemy_x >= 800-64:
        enemy_x = 800-64
        enemy_x_change = -0.1
        enemy_y += enemy_y_change

    # Bullet movement
    if bullet_y <= 0:
        bullet_y = player_y + 10
        bullet_state = "ready"
    if bullet_state == "fire":
        shoot_bullet()
        bullet_y += bullet_y_change

    # collision detection
    if is_collision():
        bullet_y = player_y + 10
        bullet_state = "ready"
        enemy_x = random.randint(0, 800 - 64)
        enemy_y = random.randint(0, 150)
        score += 1
    
    player()
    enemy()

    # Update the display
    pygame.display.flip()