import pygame as pg
from utils import mapping

pg.init()

class Game:
    def __init__(self, size=(800, 800), fps=60):
        self.FPS = fps
        self.window = pg.display.set_mode(size)
        self.SCREEN_SCALE = 2
        self.screen = pg.Surface((size[0] // self.SCREEN_SCALE, size[1] // self.SCREEN_SCALE))
        self.clock = pg.time.Clock()

        self.scale = 50
        self.map = mapping.csv_to_map("map.csv", self.scale)
        self.movable = pg.Rect(self.scale, self.scale, self.scale, self.scale)
        self.moving = False
        self.copy_pos = (0, 0)
        self.x_offset = 0
        self.y_offset = 0


    def run(self):
        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    quit()
                if event.type == pg.MOUSEBUTTONDOWN:
                    mx = event.pos[0] // self.SCREEN_SCALE
                    my = event.pos[1] // self.SCREEN_SCALE
                    # check if the cursor is on the movable box, make the box track the cursor
                    if self.movable.collidepoint(mx, my):
                        self.moving = True
                        self.copy_pos = (mx, my)
                        self.x_offset = self.movable.x - self.copy_pos[0]
                        self.y_offset = self.movable.y - self.copy_pos[1]
                if event.type == pg.MOUSEBUTTONUP:
                    self.moving = False

                if event.type == pg.KEYDOWN:
                    self.__init__()

            self.window.fill((0, 0, 0))
            self.window.blit(pg.transform.scale(self.screen, (self.window.get_width(), self.window.get_height())), (0, 0))
            self.screen.fill((100, 100, 100))
            for i in self.map:
                pg.draw.rect(self.screen, i[1], i[0])

            if self.moving:
                current_pos = pg.mouse.get_pos()

                self.movable.x = current_pos[0] // self.SCREEN_SCALE + self.x_offset
                self.movable.y = current_pos[1] // self.SCREEN_SCALE + self.y_offset
            pg.draw.rect(self.screen, (255, 0, 0), self.movable)
            pg.display.flip()
            self.clock.tick(self.FPS)


Game().run()