import pygame
import random

pygame.init()


def make_hollow_box(x, y, width, height, thickness):
    box = pygame.rect.Rect(x, y, width, height)
    hollow_boxs = pygame.rect.Rect(box.centerx, box.centery, width - thickness, height - thickness)
    hollow_boxs.center = box.center
    box_list = [box, hollow_boxs]
    return box_list


hollow_box = make_hollow_box(300, 300, 100, 100, 10)
hit_box = pygame.rect.Rect(300, 300, 20, 20)
hit_box.center = hollow_box[0].center
health = 10
shield = pygame.rect.Rect(hit_box.centerx - 30, hit_box.centery - 40, 60, 10)
screen = pygame.display.set_mode((700, 700))
clock = pygame.time.Clock()
left_box = []
right_box = []
up_box = []
down_box = []
Shoot_1 = pygame.USEREVENT + 1
Shoot_2 = pygame.USEREVENT + 2
Shoot_3 = pygame.USEREVENT + 3
Transition = pygame.USEREVENT + 4

pygame.time.set_timer(Transition, 25000)
pygame.time.set_timer(Shoot_1, 1000)
pygame.time.set_timer(Shoot_2, 100)
pygame.time.set_timer(Shoot_3, 10)

running = True
level_flag = 0
pygame.mixer.music.load("mus_x_undyne.ogg", "ogg")
pygame.mixer.music.play()
while running:
    while level_flag == 0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == Shoot_1:
                attack = random.randint(1, 4)
                if attack == 1:
                    left_box.append(pygame.rect.Rect(20, hit_box.y, 20, 20))
                if attack == 2:
                    right_box.append(pygame.rect.Rect(650, hit_box.y, 20, 20))
                if attack == 3:
                    up_box.append(pygame.rect.Rect(hit_box.x, 0, 20, 20))
                if attack == 4:
                    down_box.append(pygame.rect.Rect(hit_box.x, 650, 20, 20))
            if event.type == Shoot_2:
                attack = random.randint(1, 32)
                if attack == 1:
                    left_box.append(pygame.rect.Rect(20, hit_box.y, 20, 20))
                if attack == 2:
                    right_box.append(pygame.rect.Rect(650, hit_box.y, 20, 20))
                if attack == 3:
                    up_box.append(pygame.rect.Rect(hit_box.x, 0, 20, 20))
                if attack == 4:
                    down_box.append(pygame.rect.Rect(hit_box.x, 650, 20, 20))
            if event.type == Shoot_2:
                attack = random.randint(1, 64)
                if attack == 1:
                    left_box.append(pygame.rect.Rect(20, hit_box.y, 20, 20))
                if attack == 2:
                    right_box.append(pygame.rect.Rect(650, hit_box.y, 20, 20))
                if attack == 3:
                    up_box.append(pygame.rect.Rect(hit_box.x, 0, 20, 20))
                if attack == 4:
                    down_box.append(pygame.rect.Rect(hit_box.x, 650, 20, 20))
        key = pygame.key.get_pressed()

        if key[pygame.K_UP]:
            shield = pygame.rect.Rect(hit_box.centerx - 30, hit_box.centery - 40, 60, 10)
        if key[pygame.K_DOWN]:
            shield = pygame.rect.Rect(hit_box.centerx - 30, hit_box.centery + 20, 60, 10)
        if key[pygame.K_RIGHT]:
            shield = pygame.rect.Rect(hit_box.centerx + 30, hit_box.centery - 40, 10, 60)
        if key[pygame.K_LEFT]:
            shield = pygame.rect.Rect(hit_box.centerx - 30, hit_box.centery - 40, 10, 60)

        screen.fill((100, 100, 100))
        pygame.draw.rect(screen, (0, 0, 0), hollow_box[0])
        pygame.draw.rect(screen, (100, 100, 100), hollow_box[1])
        pygame.draw.rect(screen, (0, 0, 0), hit_box)
        pygame.draw.rect(screen, (0, 0, 0), shield)
        for left in range(len(left_box)):
            try:
                pygame.draw.rect(screen, (0, 0, 0), left_box[left])
                left_box[left].x += 5
                if left_box[left].colliderect(shield):
                    del left_box[left]
                if left_box[left].colliderect(hit_box):
                    del left_box[left]
                    health -= 1
                    print(health)
            except IndexError:
                print()
        for right in range(len(right_box)):
            try:
                pygame.draw.rect(screen, (0, 0, 0), right_box[right])
                right_box[right].x -= 5
                if right_box[right].colliderect(shield):
                    del right_box[right]
                if right_box[right].colliderect(hit_box):
                    del right_box[right]
                    health -= 1
                    print(health)
            except IndexError:
                print()
        for up in range(len(up_box)):
            try:
                pygame.draw.rect(screen, (0, 0, 0), up_box[up])
                up_box[up].y += 5
                if up_box[up].colliderect(shield):
                    del up_box[up]
                if up_box[up].colliderect(hit_box):
                    del up_box[up]
                    health -= 1
                    print(health)
            except IndexError:
                print()
        for down in range(len(down_box)):
            try:

                pygame.draw.rect(screen, (0, 0, 0), down_box[down])
                down_box[down].y -= 5
                if down_box[down].colliderect(shield):
                    del down_box[down]
                if down_box[down].colliderect(hit_box):
                    del down_box[down]
                    health -= 1
                    print(health)
            except IndexError:
                print()
        if health < 0:
            quit()
        pygame.display.flip()

        clock.tick(60)
