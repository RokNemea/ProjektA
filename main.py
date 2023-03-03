import pygame

def player_animation(clk, walking_array, jumping_array):
    global player_surface, player_index

    if player_rect.bottom < 300:
        player_surface = player_jump1
    else:
        player_index += 0.1
        player_surface = player_walk[int(player_index)]





pygame.init()
screen = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption('Project A: Secret of the Names')
clock = pygame.time.Clock()


title = pygame.font.Font('font/Pixeltype.ttf', 50)
title_surface = title.render('Project A: Secret of the Names', False, 'Red')

sky = pygame.image.load('images/sky.png').convert_alpha()
sky = pygame.transform.scale(sky, (1920, 850))

player_walk1 = pygame.image.load('images/Character/tile023.png').convert_alpha()
player_walk1 = pygame.transform.scale(player_walk1, (128, 128))
player_walk2 = pygame.image.load('images/Character/tile024.png').convert_alpha()
player_walk2 = pygame.transform.scale(player_walk2, (128, 128))
player_walk3 = pygame.image.load('images/Character/tile025.png').convert_alpha()
player_walk3 = pygame.transform.scale(player_walk3, (128, 128))
player_walk4 = pygame.image.load('images/Character/tile026.png').convert_alpha()
player_walk4 = pygame.transform.scale(player_walk4, (128, 128))
player_walk = [player_walk1, player_walk2, player_walk3, player_walk4]

player_jump1 = pygame.image.load('images/Character/tile027.png').convert_alpha()
player_jump1 = pygame.transform.scale(player_jump1, (128, 128))
player_jump2 = pygame.image.load('images/Character/tile028.png').convert_alpha()
player_jump2 = pygame.transform.scale(player_jump2, (128, 128))
player_jump3 = pygame.image.load('images/Character/tile029.png').convert_alpha()
player_jump3 = pygame.transform.scale(player_jump3, (128, 128))
player_jump4 = pygame.image.load('images/Character/tile030.png').convert_alpha()
player_jump4 = pygame.transform.scale(player_jump4, (128, 128))
player_jump = [player_jump1, player_jump2, player_jump3, player_jump4]

player_rect = player_walk1.get_rect(bottomleft = (1000, 850))

ground_surface = pygame.image.load('images/ground.png').convert_alpha()
ground_surface = pygame.transform.scale(ground_surface, (1920, 230))
ground_rect = ground_surface.get_rect(bottomleft = (0, 1080))

while True:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                game_running = True
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    while game_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    player_rect.x -= 10
                if event.key == pygame.K_s:
                    player_rect.y += 10
                if event.key == pygame.K_d:
                    player_rect.x += 10
                if event.key == pygame.K_w:
                    player_gravity = -20
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    game_running = False

        player_rect.x += 3
        player_gravity += 1
        player_rect.y += player_gravity

        if player_rect.x >= 1920:
            player_rect.x = -100
        screen.blit(sky, (0,0))
        if player_rect.bottom >= 850:
            player_rect.bottom = 850
        player_animation(clock, player_walk, player_jump)
        screen.blit(player_surface, player_rect)
        screen.blit(ground_surface, ground_rect)
        screen.blit(title_surface, (300, 50))

        if player_rect.colliderect(ground_rect):
            print('collision')

        pygame.display.update()
        clock.tick(60)