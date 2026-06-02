import pygame
pygame.init()
pygame.display.set_mode((500,500))
penguin=pygame.transform.scale(pygame.image.load("penguin.png").convert_alpha(),(300,300))
pygame.display.set_caption("My first game screen")
pygame.draw.rect(pygame.display.set_mode((500,500)),(58,58,58),pygame.Rect(0,0,500,500))
done=False
while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=True
            pygame.quit()