import pygame
import random
import sys

pygame.init()

score_saved = False

just_restarted = False

#menu active state initialization
menu_active = True

#game over and score variables initialization
game_over = False
score = 0

#font initialization
font = pygame.font.Font("Pixeled.ttf", 18)
font_game_over = pygame.font.Font("Pixeled.ttf", 20)

#laser cooldown initialization
laser_cooldown = 0

#screen and grid initialization
cells = 20
cell_size = 40

#clock initialization
clock = pygame.time.Clock()

#screen and caption initialization
screen = pygame.display.set_mode((cells * cell_size, cells * cell_size))
pygame.display.set_caption("Space Invaders Remake")

#music and sound initialization (loading)
laser_sound = pygame.mixer.Sound("laser.wav")
explosion_sound = pygame.mixer.Sound("explosion.wav")

#background music loading and playing
music = pygame.mixer.music.load("music.wav")
pygame.mixer.music.play(-1, 0.3)

class Player:
    def __init__(self):
        #initializing player image, rect and position at the bottom center of the screen
        self.player_image = pygame.transform.scale(pygame.image.load("player.png"), (cell_size, cell_size))
        self.player_image_rect = self.player_image.get_rect()
        self.player_image_rect.topleft = (380, 800 - cell_size)

    def check_bounds(self):
        #making sure the players x value does not go out of bounds
        player.player_image_rect.x= max(0, player.player_image_rect.x)
        player.player_image_rect.x = min (cells * cell_size - cell_size, player.player_image_rect.x)

    def draw(self):
        screen.blit(self.player_image, self.player_image_rect)

class Laser:
    def __init__(self, x, y):
        #initializing laser image and rect to a given x and y value
        self.weapon_image = pygame.transform.scale(pygame.image.load("laser.png"), (cell_size // 2, cell_size // 2))
        self.weapon_image_rect = self.weapon_image.get_rect()
        self.weapon_image_rect.topleft = (x, y)
        self.active = True

    def update(self):
        #moving the laser up the screen by 10 pixels
        self.weapon_image_rect.y -= 10

    def draw(self):
        screen.blit(self.weapon_image, self.weapon_image_rect)

    def check_collision(self):
        #checks for collision, if true removes laser, plays explosion sound, respawns enemy and adds 100 to score
        global score
        if self.weapon_image_rect.colliderect(enemy.enemy_image_rect):
            self.active = False
            lasers.remove(self)
            explosion_sound.play()
            enemy.respawn()
            score += 100
    
    def offscreen(self):
        #returns true if the laser goes offscreen
        return self.weapon_image_rect.y < 0

class Enemy:
    def __init__(self):
        #initializing enemy image, rect and position at a random x value at the top of the screen
        self.enemy_image = pygame.transform.scale(pygame.image.load("red.png"), (cell_size, cell_size))
        self.enemy_image_rect = self.enemy_image.get_rect()
        self.enemy_image_rect.topleft = (random.randint(0, cells -1) * cell_size, 0)

    def respawn(self):
        #function to respawn the enemy at a random x value at the top of the screen
        self.enemy_image_rect.topleft = (random.randint(0, cells - 1) * cell_size, 0)

    def update(self):
        #moving the enemy down the screen by 5 pixels, if it goes offscreen sets game over to true and ends the game
        global game_over
        self.enemy_image_rect.y += 2.5

        if self.enemy_image_rect.y > 800 - cell_size:
            game_over = True

    def draw(self):
        screen.blit(self.enemy_image, self.enemy_image_rect)

#initializing an empty list to hold laser objects
lasers = []

high_score = 0
with open("scores.txt", "r") as file:
    for score_line in file:
        try:
            if int(score_line.strip()) > high_score:
                high_score = int(score_line.strip())
        except ValueError:
            continue

def title_screen():
    screen.fill((0, 0, 0))
    title_surface = font_game_over.render("Space Invaders Game", True, (255, 255, 255))
    prompt = font.render("Press Enter to Start", True, (255, 255, 255))
    high_score_text = font.render(f"High Score: {high_score}", True, (255, 255, 0))
    screen.blit(title_surface, (cells * cell_size // 2 - title_surface.get_width() // 2, 300))
    screen.blit(prompt, (cells * cell_size // 2 - prompt.get_width() // 2, 350))
    screen.blit(high_score_text, (cells * cell_size // 2 - high_score_text.get_width() // 2, 400))

#background image loading and scaling
bg = pygame.transform.scale(pygame.image.load("background.png"), (cells * cell_size, cells * cell_size))

#calls the player and enemy classes to create objects
player = Player()
enemy = Enemy()

running = True
while running:
    #event loop to check for quitting the game
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            sys.exit()

    #key press detection for player movement and shooting
    keys = pygame.key.get_pressed()

    if menu_active:
        title_screen()
        if keys[pygame.K_RETURN]:
            menu_active = False
    elif just_restarted:
        just_restarted = False
        menu_active = False
    elif not game_over:
        screen.fill((0, 0, 0))
        screen.blit(bg, (0, 0))
        #score display
        score_text = font.render(f"Score: {score}", True, (255, 255, 0))
        screen.blit(score_text, (20, 5))

        high_score_text = font.render(f"High Score: {high_score}", True, (255, 255, 0))
        screen.blit(high_score_text, (800 - 20 - high_score_text.get_width(), 5))
        if keys[pygame.K_a]:
            player.player_image_rect.x -= 10
            player.check_bounds()

        if keys[pygame.K_d]:
            player.player_image_rect.x += 10
            player.check_bounds()

        if keys[pygame.K_SPACE] and laser_cooldown == 0:
            laser_x = player.player_image_rect.x + cell_size // 4
            laser_y = player.player_image_rect.y - cell_size // 2
            lasers.append(Laser(laser_x, laser_y))
            laser_cooldown = 10
            laser_sound.play()

        if laser_cooldown > 0:
            laser_cooldown -= 1


        if game_over:
            game_over_text = font_game_over.render("Game Over! Enter to Restart", True, (255, 255, 255))
            screen.blit(game_over_text, (cells * cell_size // 2 - game_over_text.get_width() // 2, cells * cell_size // 2 - game_over_text.get_height() // 2))
            keys = pygame.key.get_pressed()   
            if keys[pygame.K_RETURN] and game_over:
                lasers.clear()
                player = Player()
                enemy = Enemy()
                score = 0
                game_over = False
                just_restarted = True

        for laser in lasers[:]:
                laser.update()
                laser.draw()
                laser.check_collision()
                if laser.offscreen():
                    laser.active = False
                    
        lasers = [laser for laser in lasers if not laser.offscreen()]
        
        enemy.update()
        player.draw()
        enemy.draw()

    else:
        game_over_text = font_game_over.render("Game Over! Enter to Restart", True, (255, 255, 255))
        screen.blit(game_over_text, (cells * cell_size // 2 - game_over_text.get_width() // 2, cells * cell_size // 2 - game_over_text.get_height() // 2))
        
        if not score_saved:
            with open("scores.txt", "a") as file:
                file.write(f"{score}\n")
            if score > high_score:
                high_score = score
            score_saved = True

        keys = pygame.key.get_pressed()   
        if keys[pygame.K_RETURN] and game_over:
            lasers.clear()
            player = Player()
            enemy = Enemy()
            score = 0
            game_over = False
            menu_active = True

    pygame.display.update()
    clock.tick(60)

pygame.quit()