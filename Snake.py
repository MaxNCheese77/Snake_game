import pygame
import time
import random

snake_speed = 5#speed on snake (and the game)
grid_size = 50#size of each square in play area
grid_x = 25#starting x position of play area
grid_y = 75#starting y position of play area
grid_w = 11#number of squares
grid_h = 11
window_x = 600#size of game window
window_y = 650
play_area_squares = pygame.Rect(grid_x, grid_y, grid_size, grid_size)
#colors
white = pygame.Color(255, 255, 255)
red = pygame.Color(255, 0, 0)
background = pygame.Color(27, 133, 39)
grass1 = pygame.Color(175, 250, 117)
grass2 = pygame.Color(145, 207, 97)
snake_color = pygame.Color(39, 109, 207)
#initialize game and window
pygame.init()
pygame.display.set_caption("Snake")
game_window = pygame.display.set_mode((window_x, window_y))
fps = pygame.time.Clock()
#create snake and set initial position
snake_position = [2,2]
snake_body = [[2, 2], [1, 2], [0, 2]]
snake_direction = 'RIGHT'
change_to = snake_direction
#background
background_surface = pygame.Surface((window_x, window_y))
def show_background():#function to create the background
    background_surface.fill(background)#fill background with color
    play_area_squares.left = grid_x#set to start of play area
    play_area_squares.top = grid_y
    pygame.draw.circle(background_surface, red, (40, 40), 20)#draw apple
    for row in range(grid_h):
        for col in range(grid_w):
            if(row+col) % 2 == 0:#alternate between colors to get colored grid in play area
                pygame.draw.rect(background_surface, grass1, pygame.Rect(grid_x + col * grid_size, grid_y + row * grid_size, grid_size, grid_size))
            else: 
                pygame.draw.rect(background_surface, grass2, pygame.Rect(grid_x + col * grid_size, grid_y + row * grid_size, grid_size, grid_size))
show_background()
#score
score = 0
def show_score(color, font, size):#function to show score in top left
    font = pygame.font.SysFont(font, size)
    score_text = font.render('Score: ' + str(score), True, color)
    score_rect = score_text.get_rect()
    score_rect.midtop = (110, 25)
    game_window.blit(score_text, score_rect)#define score text and show it on screen
#gameover
def gameover():#function to show gameover screen
    font = pygame.font.SysFont('comic sans', 50)
    gameover_screen = font.render('Your Score is ' + str(score), True, white)
    gameover_rect = gameover_screen.get_rect()
    gameover_rect.midtop = (window_x/2, window_y/4)
    game_window.blit(gameover_screen, gameover_rect)#define gameover text and show it on screen
    pygame.display.flip()
    time.sleep(3)
    pygame.quit()#quit game after delay
    quit()
#fruit
def spawn_fruit():#function to spawn fruit
    while True: #select position on grid
        pos = [random.randrange(0, grid_w -1), random.randrange(0, grid_h-1)]
        if pos not in snake_body:#if position is not inside of snake
            return pos#return that position
fruit_position = spawn_fruit()#initial fruit
#game loop
while True: 
    for event in pygame.event.get():#get key presses
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                change_to = 'UP'
            if event.key == pygame.K_DOWN:
                change_to = 'DOWN'
            if event.key == pygame.K_LEFT:
                change_to = 'LEFT'
            if event.key == pygame.K_RIGHT:
                change_to = 'RIGHT'
    #snake cannot do 180
    if change_to == 'UP' and snake_direction != 'DOWN':
        snake_direction = 'UP'
    if change_to == 'DOWN' and snake_direction != 'UP':
        snake_direction = 'DOWN'
    if change_to == 'LEFT' and snake_direction != 'RIGHT':
        snake_direction = 'LEFT'
    if change_to == 'RIGHT' and snake_direction != 'LEFT':
        snake_direction = 'RIGHT'
    #move snake head 
    if snake_direction == 'UP':
        snake_position[1] -= 1
    if snake_direction == 'DOWN':
        snake_position[1] += 1
    if snake_direction == 'LEFT':
        snake_position[0] -= 1
    if snake_direction == 'RIGHT':
        snake_position[0] += 1
    #insert new body segment
    snake_body.insert(0, list(snake_position))
    #check if snake is out of bounds
    if snake_position[0] < 0 or snake_position[0] >= grid_w:
        gameover()
    if snake_position[1] < 0 or snake_position[1] >= grid_h:
        gameover()
    #check if snake hit itself
    if snake_position in snake_body[1:]:
        gameover()
    #check if snake ate an apple
    if(snake_position == fruit_position):
        score += 1#if so score+1 and spawn new apple
        fruit_position = spawn_fruit()
    else:
        snake_body.pop()#pop end of snake body
    
    game_window.blit(background_surface, (0, 0))
    #draw snake and apple at their positions
    for col, row in snake_body:
        pygame.draw.rect(game_window, snake_color, pygame.Rect(grid_x + col * grid_size, grid_y + row * grid_size, grid_size, grid_size))
    pygame.draw.circle(game_window, red, (grid_x + fruit_position[0] * grid_size + grid_size // 2, grid_y + fruit_position[1] * grid_size + grid_size // 2), grid_size // 2-5)
    #show score and update display
    show_score(white, 'comic sans', 20)
    pygame.display.update()
    fps.tick(snake_speed)
