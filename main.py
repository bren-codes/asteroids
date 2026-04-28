import sys

import pygame
from asteroid import Asteroid
import asteroid
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from asteroidfield import AsteroidField
from logger import log_event
import player
from shot import Shot


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    dt = 0

    print(f"Starting Asteroids...")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)
    player_obj = player.Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    AsteroidField.containers = (updatable,)
    myasteroidfield = AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)


    





    while True:

        log_state()
        for event in pygame.event.get(): 
            if event.type == pygame.QUIT:
               return
        
        updatable.update(dt)

        for asteroid in asteroids:
            if player_obj.collides_with(asteroid):
                log_event("player_hit")
                print("Game Over!") 
                sys.exit() 

        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()   

        screen.fill("black")

        for obj in drawable:
            obj.draw(screen) 

       
   
        pygame.display.flip()
        dt = clock.tick(60) / 1000
       
               
                  
        
        

if __name__ == "__main__":
 main()
