import pygame
import math

pygame.init()

WIDTH = 1400
HEIGHT = 800
MAX_FRAMERATE = 60
offsetW = WIDTH / 2
offsetH = HEIGHT / 2

win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("planet simulator")

FONT = pygame.font.SysFont("comicsans", 16)
class Planet:
      
    AU = 149.6e6 * 1000 #*1000 = km to m
    G = 6.67428e-11
    SCALE = 250/AU #give ration to make it equal -> 1 AU is 100 px
    TIMESTEP = 86400 #No of steps or secs each frame


    def __init__(self, x, y, radius, color, mass):
        self.x = x
        self.y = y
        self.radius = radius
        self.mass = mass
        self.color = color

        self.sun = False #dont wanna draw the orbit for the sun
        self.distance_to_sun = 0
        
        self.orbit = []
        self.x_vel = 0
        self.y_vel = 0

    def draw(self, win):
        x = self.x * self.SCALE + offsetW
        y = self.y * self.SCALE + offsetH

        if len(self.orbit) > 2:
        
            updated_points = []

            for point in self.orbit:
                 x, y = point
                 x = x * self.SCALE + offsetW
                 y = y * self.SCALE + offsetH

                 updated_points.append((x, y))

            pygame.draw.lines(win, self.color, False, updated_points, 2)
        
        pygame.draw.circle(win, self.color, (x, y), self.radius)

        if not self.sun :
            distance_text = FONT.render(f"{round(self.distance_to_sun/1000, 1)}km", 1, (0, 0, 0))
            xO = distance_text.get_width()/2
            yO = distance_text.get_height()/2
            win.blit(distance_text, (xO, yO))


    def attraction(self, other):
        other_x, other_y = other.x, other.y
        distance_x = other_x - self.x
        distance_y = other_y - self.y

        distance = math.sqrt(distance_x ** 2 + distance_y ** 2)

        if other.sun:
            self.distance_to_sun = distance
        
        force = (self.G * other.mass * self.mass) / distance**2 
        theta = math.atan2(distance_y, distance_x)
        force_x = math.cos(theta) * force
        force_y = math.sin(theta) * force

        return force_x, force_y
    
    def updatePosition(self, planets):
        total_forceX = 0 
        total_forceY = 0 
        for planet in planets:
             if self == planet:
                  continue
             
             fx, fy = self.attraction(planet)
             total_forceX += fx
             total_forceY += fy
        
        self.x_vel += total_forceX / self.mass * self.TIMESTEP 
        self.y_vel += total_forceY / self.mass * self.TIMESTEP 

        self.x += self.x_vel * self.TIMESTEP
        self.y += self.y_vel * self.TIMESTEP

        self.orbit.append((self.x, self.y))



def main():
    run = True
    clock = pygame.time.Clock() 

    sun = Planet(0, 0, 30, (255, 255, 0), 1.98892 * 10**30)
    sun.sun = True

    mercury = Planet(0.387 * Planet.AU, 0, 8, (128, 128, 128), 3.30 * 10 **23)
    mercury.y_vel = -47.4*1000

    venus = Planet(0.723 * Planet.AU, 0, 14, (128, 0, 0), 4.865* 10** 24)
    venus.y_vel = -35.02*1000

    earth = Planet(-1 * Planet.AU, 0, 16, (0, 128, 1), 5.9742 * 10**24)
    earth.y_vel = 29.783*1000


    mars = Planet(-1.524 * Planet.AU, 0, 12, (188, 39, 50), 6.39 * 10 ** 23)
    mars.y_vel = 24.077*1000

    planets = [sun, mercury, venus, earth, mars]

    #drawing onto the screen

    while run:
            #setting up the max frame rate
            clock.tick(MAX_FRAMERATE)
            win.fill((0, 0 , 0))

            #for quitting
            for event in pygame.event.get():
                  if event.type == pygame.QUIT:
                        run = False
            
            for planet in planets:
                 planet.updatePosition(planets)
                 planet.draw(win)
            
            pygame.display.update()
                 
    
    pygame.quit()


main()