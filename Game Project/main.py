import pygame

pygame.init()

#constants
#colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
#WINDOW
WINDOW_SIZE = (1280, 720)
WINDOW_TITLE = "Gabe's Game"
pygame.display.set_caption(WINDOW_TITLE)
WINDOW = pygame.display.set_mode(WINDOW_SIZE)

HORIZONTAL = 1
UP = 2
DOWN = 0

#Frame Rate and Clock
FRAME_RATE = 60
ANIMATION_FRAME_RATE = 10
CLOCK = pygame.time.Clock()
#Rooms
ROOM = 1
MAX_ROOMS = 9
#Background
menu = pygame.transform.scale(pygame.image.load("title_Screen.png"), WINDOW_SIZE)
room1 = pygame.transform.scale(pygame.image.load("room1.png"), WINDOW_SIZE)
room2 = pygame.transform.scale(pygame.image.load("room2.png"), WINDOW_SIZE)
room3 = pygame.transform.scale(pygame.image.load("room3.png"), WINDOW_SIZE)
room4 = pygame.transform.scale(pygame.image.load("room4.png"), WINDOW_SIZE)
room5 = pygame.transform.scale(pygame.image.load("room5.png"), WINDOW_SIZE)
room6 = pygame.transform.scale(pygame.image.load("room6.png"), WINDOW_SIZE)
room7 = pygame.transform.scale(pygame.image.load("room7.png"), WINDOW_SIZE)
room8 = pygame.transform.scale(pygame.image.load("room8.png"), WINDOW_SIZE)
room9 = pygame.transform.scale(pygame.image.load("room9.png"), WINDOW_SIZE)

objects = []

player_x = 0
player_y = 0
player_input = {"up": False, "down": False, "left": False, "right": False}

#functions and classes
class Object:
    def __init__(self, x, y, width, height, image):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = image
        self.velocity = [0, 0]

        objects.append(self)

    def draw(self):
        WINDOW.blit(pygame.transform.scale(self.image, (self.width, self.height)), (self.x, self.y))

    def update(self):
        self.x += self.velocity[0]
        self.y += self.velocity[1]
        self.draw()

class Player(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)

class Entity(Object):
    def __init__(self, x, y, width, height, tileset, speed):
        super().__init__(x, y, width, height, None)

        self.speed = speed
        self.tileset = load_tileset(tileset,64,64 )
        self.direction = 0
        self.flipX = False
        self.frame = 0
        self.frames = [0,1,0,2,]
        self.frame_timer = 0


#Sprite animation
    def change_direction(self):
        if self.velocity[0] < 0:
            self.direction = HORIZONTAL
            self.flipX = True
        elif self.velocity[0] > 0:
            self.direction = HORIZONTAL
            self.flipX = False
        elif self.velocity[1] > 0:
            self.direction = DOWN
        elif self.velocity[1] < 0:
            self.direction = UP

    def draw(self):
        image = pygame.transform.scale(self.tileset[self.frames[self.frame]][self.direction], (self.width, self.height))

        self.change_direction()

        image = pygame.transform.flip(image, self.flipX, False)
        WINDOW.blit(image, (self.x, self.y))

        if self.velocity[0] == 0 and self.velocity[1] == 0:
            self.frame = 0
            return
        
        self.frame_timer += 1
        if self.frame_timer < ANIMATION_FRAME_RATE  :
            return
        self.frame += 1
        if self.frame >= len(self.frames):
            self.frame = 0

        self.frame_timer = 0
    def update(self):
        self.x += self.velocity[0] * self.speed
        self.y += self.velocity[1] * self.speed
        self.draw()

class Text:
    def __init__(self, text, xpos, ypos):
        self.text = text
        self.x = xpos
        self.y = ypos
        self.visible = True
        self.timer = 0

    def draw(self):
        if not self.visible:
            return
        font = pygame.font.SysFont(None, 40)
        render = font.render(self.text, True, BLACK)
        WINDOW.blit(render, (self.x, self.y))

    def flash(self, speed):
        self.timer += 1
        if self.timer >= speed:
            self.visible = not self.visible
            self.timer = 0
        self.draw()


class Player(Entity):
    def __init__(self, x, y, width, height, tileset, speed):
        super().__init__(x, y, width, height, tileset, speed)




def check_input(key, is_pressed):
    if key == pygame.K_w or key == pygame.K_UP:
        player_input["up"] = is_pressed
    elif key == pygame.K_s or key == pygame.K_DOWN:
        player_input["down"] = is_pressed
    elif key == pygame.K_a or key == pygame.K_LEFT:
        player_input["left"] = is_pressed
    elif key == pygame.K_d or key == pygame.K_RIGHT:
        player_input["right"] = is_pressed

def load_tileset(filename, width, height):
    image = pygame.image.load(filename).convert_alpha()
    image_width, image_height = image.get_size()
    tileset = []
    for tile_x in range(0, image_width // width):
        line = []
        tileset.append(line)
        for tile_y in range(0, image_height // height):
            rect = (tile_x * width, tile_y * height, width, height)
            line.append(image.subsurface(rect))
    return tileset

#Objects
#test_Object = Object(400, 400, 50, 50, pygame.image.load("Player.png"))
#test_entity = Entity(400, 200, 50, 50, "player_Sheet.png", 5)
player = Player(WINDOW_SIZE[0]//2, WINDOW_SIZE[1]//2, 144, 144, "player_Sheet.png", 5)


#while loop
start_text = Text("Press SPACE to start", 500, 500)

exit_title = False
while not exit_title:
    WINDOW.blit(menu, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                exit_title = True
            if event.key == pygame.K_q:
                pygame.quit()
                exit()

    start_text.flash(60)

    pygame.display.update()
    CLOCK.tick(60)




while True:
#Draw background and rooms
    WINDOW.fill(WHITE)
    if ROOM == 1:
        WINDOW.blit(room1, (0, 0))
    elif ROOM == 2:
        WINDOW.blit(room2, (0, 0))
    elif ROOM == 3:
        WINDOW.blit(room3, (0, 0))
    elif ROOM == 4:
        WINDOW.blit(room4, (0, 0))
    elif ROOM == 5:
        WINDOW.blit(room5, (0, 0))
    elif ROOM == 6:
        WINDOW.blit(room6, (0, 0))
    elif ROOM == 7:
        WINDOW.blit(room7, (0, 0))
    elif ROOM == 8:
        WINDOW.blit(room8, (0, 0))
    elif ROOM == 9:
        WINDOW.blit(room9, (0, 0))
#Player and other objects get loaded here
    for obj in objects:
        obj.update()
#Text for rooms
    font = pygame.font.SysFont(None, 40)

    if ROOM == 1:
        text = ""
    elif ROOM == 2:
        text = ""
    elif ROOM == 3:
        text = "(Source: Berkich, 2024), Image source: Xbox.com"
    elif ROOM == 4:
        text = "(Source: Seraphine, 2018), Image source: Steam.com"
    elif ROOM == 5:
        text = "(Source: Ashinoff, 2014), Image source: pokemon"
    elif ROOM == 6:
        text = "(Source: Rauch, 2007), Image source: Deltarune"
    elif ROOM == 7:
        text = "(Source: Mattis, 2025)"
    elif ROOM == 8:
        text = ""
    
    render = font.render(text, True, WHITE)
    WINDOW.blit(render, (50,650))
#Game Quit and input handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            check_input(event.key, True)
        if event.type == pygame.KEYUP:
            check_input(event.key, False)

    # room switching
    if player.x > WINDOW_SIZE[0]:
        ROOM += 1
        player.x = 0

    if player.x < 0:
        ROOM -= 1
        player.x = WINDOW_SIZE[0]
    ROOM = max(1, min(ROOM, MAX_ROOMS))

    player.velocity[0] = player_input ["right"] - player_input["left"]
    player.velocity[1] = player_input ["down"] - player_input["up"]

    CLOCK.tick(FRAME_RATE)
    pygame.display.update()
    
