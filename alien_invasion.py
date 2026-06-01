import sys

import pygame

class AlienInvasion:
    '''Overall class to manage game assets and behavior'''

    def __init__(self):
        '''Initialize the game and create resources'''
        pygame.init()

        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption('Alien Invasion')

        #Set background color
        self.bg_color = (230, 230, 230)

    def run_game(self):
        '''Starting the main loop for the game'''
        while True:
            # Watching for keyobard and mouse events.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
            #Redraw screen on each pass of loop
                self.screen.fill(self.bg_color)
            #Make the most recently drawn screen visible
                pygame.display.flip()
            #Instance of clock ticking for frame-rate
                self.clock.tick(60)

if __name__ == '__main__':
    # Make a game instance, and run the game
    ai = AlienInvasion()
    ai.run_game()
