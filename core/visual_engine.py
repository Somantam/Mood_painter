import pygame
import random

class Visualizer:
    def __init__(self, screen_size):
        self.width, self.height = screen_size
        self.shapes = []
        
    def generate_base_shapes(self, mood_params):
        """Creates abstract shapes based on mood color"""
        self.shapes = []
        base_color = mood_params['color']
        
        for _ in range(10):
            x = random.randint(0, self.width)
            y = random.randint(0, self.height)
            radius = random.randint(20, 80)
            # Add slight variation to the base color
            color = [
                min(255, max(0, base_color[0] + random.randint(-30, 30))),
                min(255, max(0, base_color[1] + random.randint(-30, 30))),
                min(255, max(0, base_color[2] + random.randint(-30, 30)))
            ]
            self.shapes.append({"x": x, "y": y, "r": radius, "c": color, "base_r": radius})

    def update(self, current_beat):
        """
        LO3: Dynamic Sync.
        If a beat is happening roughly now, pulse the shapes.
        """
        # Logic: We use sin waves or simple expansion based on beat
        pulse_amount = 0
        
        # Check if we are on a beat (simple modulo logic for demo)
        # In a full app, we'd check against the specific note timestamps
        if (current_beat % 1.0) < 0.1: 
            pulse_amount = 20 # Expand by 20 pixels on the beat
            
        for s in self.shapes:
            # Smoothly return to base radius
            target = s['base_r'] + pulse_amount
            s['r'] += (target - s['r']) * 0.2 # Simple interpolation

    def draw(self, surface):
        surface.fill((20, 20, 20)) # Dark background
        for s in self.shapes:
            pygame.draw.circle(surface, s['c'], (s['x'], s['y']), int(s['r']))