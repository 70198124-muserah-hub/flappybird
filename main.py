import pygame
import random


pygame.init()


WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird - Muserah Edition")
  

BABY_PINK = (255, 182, 193)
LILAC = (200, 162, 200)
WHITE = (255, 255, 255)
SKY_BLUE = (135, 206, 250)


bird_radius = 20
bird_x = 100
bird_y = HEIGHT // 2
bird_velocity = 0
gravity = 0.2 
flap_strength = -5


pipe_width = 60
pipe_gap = 200  
pipe_velocity = 2
pipes = []


font = pygame.font.SysFont("Arial", 32)


clock = pygame.time.Clock()


score = 0

def create_pipe():
    top_height = random.randint(50, HEIGHT - pipe_gap - 50)
    bottom_height = HEIGHT - top_height - pipe_gap
    return [WIDTH, top_height, bottom_height]

 
running = True
while running:
    screen.fill(SKY_BLUE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bird_velocity = flap_strength

    
    bird_velocity += gravity
    bird_y += bird_velocity

    
    pygame.draw.circle(screen, BABY_PINK, (bird_x, int(bird_y)), bird_radius)

    
    if len(pipes) == 0 or pipes[-1][0] < WIDTH - 200:
        pipes.append(create_pipe())

    for pipe in pipes:
        pipe[0] -= pipe_velocity
        pygame.draw.rect(screen, LILAC, (pipe[0], 0, pipe_width, pipe[1]))
        pygame.draw.rect(screen, LILAC, (pipe[0], pipe[1] + pipe_gap, pipe_width, pipe[2]))

        
        if bird_x + bird_radius > pipe[0] and bird_x - bird_radius < pipe[0] + pipe_width:
            if bird_y - bird_radius < pipe[1] or bird_y + bird_radius > pipe[1] + pipe_gap:
                running = False

        
        if pipe[0] + pipe_width == bird_x:
            score += 1

    
    if bird_y - bird_radius < 0 or bird_y + bird_radius > HEIGHT:
        running = False

    
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    if bird_y.colliderect(pipe[0], pipe[1], pipe_width, pipe_gap):
        draw_text= font.render("Game Over!", True, WHITE)
        screen.blit(draw_text, (WIDTH // 2 - 80, HEIGHT // 2))
        pygame.display.update()
        pygame.time.wait(2000)
        running = False
       


    pygame.display.update()
    clock.tick(60)

pygame.quit()