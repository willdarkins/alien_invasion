import pygame

class Ship:
    '''A class to manage the main ship'''
    def __init__ (self, ai_game):
        '''Initializing ship and setting starting position'''
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        #Load ship image and get rect
        self.image = pygame.image.load('images/ship.png') 
        self.rect = self.image.get_rect()

        #Start each new ship at bottom center of screen
        self.rect.midbottom = self.screen_rect.midbottom
    
    def biltme(self):
        '''Draw ship at current location'''
        self.screen.blit(self.image, self.rect)