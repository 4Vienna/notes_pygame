import pygame
import random
import math
from pygame import mixer
#NOTE: EQUATION for the distance between two points (used for collision detection)
# distance = sqrt((x2 - x1)^2 + (y2 - y1)^2)


# Initialize Pygame
pygame.init()

# background setup
background = pygame.image.load('background.jpg')
scaled_background = pygame.transform.scale(background, (800, 600))

mixer.music.load('background.wav')
mixer.music.play(-1)  # Play the background music on a loop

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
score_font = pygame.font.Font('freesansbold.ttf', 32)
#NOTE: this is the only free font that comes with pygame, you can download and you other fonts and use them by providing the file path instead (make sure it is a .ttf file)
score_x = 10
score_y = 10
def show_score(): #render needs 1- the text 2- antialiasing(True/False) 3- color(RGB)
    score_display = score_font.render("Score : " + str(score), True, (255, 255, 255))
    screen.blit(score_display, (score_x, score_y))

# Enemy setup
class Enemy:
    def __init__(self, x, y, ):
        self.img = pygame.image.load('alien.png')
        self.x = x
        self.y = y
        self.x_change = 0.08
        self.y_change = 20  
    
    def draw(self):
        screen.blit(self.img, (self.x, self.y))

    def move(self):
        self.x += self.x_change
        if self.x <= 0:
            self.x_change = 0.08
            self.y += self.y_change
        elif self.x >= 736:
            self.x_change = -0.08
            self.y += self.y_change

    def loss_condition(self):
        if self.y > 440:
            return True
        return False

enemies = []
for i in range(6):
    enemy_x = random.randint(0, 800 - 64)
    enemy_y = random.randint(0, 150)
    enemies.append(Enemy(enemy_x, enemy_y))

# Bullet Setup
bullet_img = pygame.image.load('bullet.png')
rotated_bullet = pygame.transform.rotate(bullet_img, 90)
bullet_x = player_x + 16
bullet_y = player_y + 10
bullet_y_change = -0.3
bullet_state = "ready"  # "ready" - You can't see the bullet on the screen; "fire" - The bullet is currently moving

# Function to draw the player on the screen
def player():
    screen.blit(player_img, (player_x, player_y))


# Shoot bullet function
def shoot_bullet():
    global bullet_state
    bullet_state = "fire"
    screen.blit(rotated_bullet, (bullet_x, bullet_y))

def is_collision():
    for i, enemy in enumerate(enemies):
        distance = math.sqrt((enemy.x - bullet_x) ** 2 + (enemy.y - bullet_y) ** 2) 
        if distance < 27:
            return True, i
    return False, 0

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
                    mixer.Sound('laser.wav').play()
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
    
    show_score()

    # move enemys
    for enemy in enemies:
        enemy.move()
        if enemy.loss_condition():
            enemies = []
            #create game over text
            game_over_font = pygame.font.Font('freesansbold.ttf', 64)
            game_over_text = game_over_font.render("GAME OVER", True, (255, 255, 255))
            screen.blit(game_over_text, (200, 250))
            pygame.display.flip()

    # Update player position
    player_x += player_change
    # Boundary checking for player
    if player_x <= 0:
        player_x = 0
    elif player_x >= 736:
        player_x = 736

    # Bullet movement
    if bullet_y <= 0:
        bullet_y = player_y + 10
        bullet_state = "ready"
    if bullet_state == "fire":
        shoot_bullet()
        bullet_y += bullet_y_change

    # collision detection
    hit, enemy_index = is_collision()
    if hit:
        mixer.Sound('explosion.wav').play()
        bullet_y = player_y + 10
        bullet_state = "ready"
        enemies.pop(enemy_index)
        if enemies == []:
            for i in range(6):
                enemy_x = random.randint(0, 800 - 64)
                enemy_y = random.randint(0, 150)
                enemies.append(Enemy(enemy_x, enemy_y))
        score += 1
    
    player()
    for enemy in enemies:
        enemy.draw()

    # Update the display
    pygame.display.flip()