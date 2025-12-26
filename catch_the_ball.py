"""
Catch the Ball Game
A simple pygame-based game where you catch falling balls with a basket.

Controls:
- LEFT/RIGHT Arrow Keys or A/D: Move basket
- SPACE: Start game / Play again
- ESC: Return to menu / Quit game
- M: Toggle music

Features:
- Score tracking
- Timer
- Leaderboard (top 10 high scores)
- Sound effects and background music
- Play again option
- Settings menu
"""

import pygame
import random
import json
import os
from datetime import datetime

# Initialize Pygame
pygame.init()
pygame.mixer.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)

# Game States
STATE_MENU = "menu"
STATE_PLAYING = "playing"
STATE_PAUSED = "paused"
STATE_GAME_OVER = "game_over"
STATE_LEADERBOARD = "leaderboard"
STATE_OPTIONS = "options"

class Game:
    """Main game class"""
    
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Catch the Ball")
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = STATE_MENU
        
        # Game settings
        self.difficulty = "medium"
        self.music_enabled = True
        self.sfx_enabled = True
        self.music_volume = 0.3
        self.sfx_volume = 0.5
        
        # Load or create assets
        self.load_assets()
        
        # Game variables
        self.score = 0
        self.lives = 3
        self.game_time = 0
        self.start_time = 0
        self.basket = None
        self.balls = []
        self.ball_spawn_timer = 0
        self.ball_spawn_rate = 60  # Frames between ball spawns
        
        # Leaderboard
        self.leaderboard_file = "scores.json"
        self.high_scores = self.load_high_scores()
        
        # Menu selection
        self.menu_selection = 0
        self.menu_options = ["Play", "Leaderboard", "Options", "Quit"]
        
    def load_assets(self):
        """Load game assets (images and sounds)"""
        # Create font objects
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 36)
        self.font_tiny = pygame.font.Font(None, 24)
        
        # Load or create images
        try:
            self.basket_img = pygame.image.load('assets/images/basket.png').convert_alpha()
            self.ball_img = pygame.image.load('assets/images/ball.png').convert_alpha()
            self.background_img = pygame.image.load('assets/images/background.png').convert()
        except (pygame.error, FileNotFoundError):
            # Create simple placeholder surfaces if images don't exist
            self.basket_img = self.create_basket_surface()
            self.ball_img = self.create_ball_surface()
            self.background_img = self.create_background_surface()
        
        # Load or create sounds
        try:
            self.catch_sound = pygame.mixer.Sound('assets/sounds/catch.wav')
            self.miss_sound = pygame.mixer.Sound('assets/sounds/miss.wav')
            self.gameover_sound = pygame.mixer.Sound('assets/sounds/gameover.wav')
            self.click_sound = pygame.mixer.Sound('assets/sounds/click.wav')
            
            # Set volumes
            self.catch_sound.set_volume(self.sfx_volume)
            self.miss_sound.set_volume(self.sfx_volume)
            self.gameover_sound.set_volume(self.sfx_volume)
            self.click_sound.set_volume(self.sfx_volume)
        except (pygame.error, FileNotFoundError):
            # Create dummy sound objects if sounds don't exist
            self.catch_sound = None
            self.miss_sound = None
            self.gameover_sound = None
            self.click_sound = None
    
    def create_basket_surface(self):
        """Create a simple basket surface"""
        surface = pygame.Surface((100, 40), pygame.SRCALPHA)
        pygame.draw.rect(surface, (139, 69, 19), (0, 10, 100, 30))
        return surface
    
    def create_ball_surface(self):
        """Create a simple ball surface"""
        surface = pygame.Surface((30, 30), pygame.SRCALPHA)
        pygame.draw.circle(surface, RED, (15, 15), 15)
        return surface
    
    def create_background_surface(self):
        """Create a simple gradient background"""
        surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        for y in range(SCREEN_HEIGHT):
            color = int(135 + (206 - 135) * (y / SCREEN_HEIGHT))
            pygame.draw.line(surface, (color, color + 20, 255), (0, y), (SCREEN_WIDTH, y))
        return surface
    
    def load_high_scores(self):
        """Load high scores from file"""
        if os.path.exists(self.leaderboard_file):
            try:
                with open(self.leaderboard_file, 'r') as f:
                    return json.load(f)
            except (FileNotFoundError, json.JSONDecodeError, PermissionError) as e:
                print(f"Warning: Could not load high scores: {e}")
                return []
        return []
    
    def save_high_scores(self):
        """Save high scores to file"""
        try:
            with open(self.leaderboard_file, 'w') as f:
                json.dump(self.high_scores, f, indent=2)
        except (PermissionError, OSError) as e:
            print(f"Warning: Could not save high scores: {e}")
    
    def add_high_score(self, score, game_time):
        """Add a new high score"""
        self.high_scores.append({
            'score': score,
            'time': game_time,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M')
        })
        # Sort by score (descending) and keep top 10
        self.high_scores.sort(key=lambda x: x['score'], reverse=True)
        self.high_scores = self.high_scores[:10]
        self.save_high_scores()
    
    def play_sound(self, sound):
        """Play a sound effect if enabled"""
        if self.sfx_enabled and sound:
            sound.play()
    
    def init_game(self):
        """Initialize a new game"""
        self.score = 0
        self.lives = 3
        self.game_time = 0
        self.start_time = pygame.time.get_ticks()
        
        # Create basket
        self.basket = Basket(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 60, self.basket_img)
        
        # Clear balls
        self.balls = []
        self.ball_spawn_timer = 0
        
        # Set ball spawn rate based on difficulty
        if self.difficulty == "easy":
            self.ball_spawn_rate = 80
        elif self.difficulty == "medium":
            self.ball_spawn_rate = 60
        else:  # hard
            self.ball_spawn_rate = 40
    
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                if self.state == STATE_MENU:
                    self.handle_menu_input(event.key)
                elif self.state == STATE_PLAYING:
                    self.handle_playing_input(event.key)
                elif self.state == STATE_GAME_OVER:
                    self.handle_game_over_input(event.key)
                elif self.state == STATE_LEADERBOARD:
                    self.handle_leaderboard_input(event.key)
                elif self.state == STATE_OPTIONS:
                    self.handle_options_input(event.key)
    
    def handle_menu_input(self, key):
        """Handle menu input"""
        if key == pygame.K_UP:
            self.menu_selection = (self.menu_selection - 1) % len(self.menu_options)
            self.play_sound(self.click_sound)
        elif key == pygame.K_DOWN:
            self.menu_selection = (self.menu_selection + 1) % len(self.menu_options)
            self.play_sound(self.click_sound)
        elif key == pygame.K_RETURN or key == pygame.K_SPACE:
            self.play_sound(self.click_sound)
            if self.menu_selection == 0:  # Play
                self.init_game()
                self.state = STATE_PLAYING
            elif self.menu_selection == 1:  # Leaderboard
                self.state = STATE_LEADERBOARD
            elif self.menu_selection == 2:  # Options
                self.state = STATE_OPTIONS
            elif self.menu_selection == 3:  # Quit
                self.running = False
    
    def handle_playing_input(self, key):
        """Handle playing state input"""
        if key == pygame.K_ESCAPE:
            self.state = STATE_MENU
        elif key == pygame.K_m:
            self.music_enabled = not self.music_enabled
    
    def handle_game_over_input(self, key):
        """Handle game over input"""
        if key == pygame.K_SPACE:
            self.play_sound(self.click_sound)
            self.init_game()
            self.state = STATE_PLAYING
        elif key == pygame.K_ESCAPE:
            self.state = STATE_MENU
    
    def handle_leaderboard_input(self, key):
        """Handle leaderboard input"""
        if key == pygame.K_ESCAPE or key == pygame.K_SPACE:
            self.play_sound(self.click_sound)
            self.state = STATE_MENU
    
    def handle_options_input(self, key):
        """Handle options input"""
        if key == pygame.K_ESCAPE or key == pygame.K_SPACE:
            self.play_sound(self.click_sound)
            self.state = STATE_MENU
        elif key == pygame.K_1:
            self.difficulty = "easy"
            self.play_sound(self.click_sound)
        elif key == pygame.K_2:
            self.difficulty = "medium"
            self.play_sound(self.click_sound)
        elif key == pygame.K_3:
            self.difficulty = "hard"
            self.play_sound(self.click_sound)
        elif key == pygame.K_s:
            self.sfx_enabled = not self.sfx_enabled
            self.play_sound(self.click_sound)
    
    def update(self):
        """Update game state"""
        if self.state == STATE_PLAYING:
            self.update_playing()
    
    def update_playing(self):
        """Update playing state"""
        # Update game time
        self.game_time = (pygame.time.get_ticks() - self.start_time) // 1000
        
        # Handle keyboard input for basket movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.basket.move(-1)
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.basket.move(1)
        
        # Spawn new balls
        self.ball_spawn_timer += 1
        if self.ball_spawn_timer >= self.ball_spawn_rate:
            self.ball_spawn_timer = 0
            x = random.randint(30, SCREEN_WIDTH - 30)
            speed = random.randint(3, 6) if self.difficulty != "easy" else random.randint(2, 4)
            self.balls.append(Ball(x, 0, self.ball_img, speed))
        
        # Update balls
        balls_to_remove = []
        for ball in self.balls:
            ball.update()
            
            # Check collision with basket
            if ball.check_collision(self.basket):
                self.score += 10
                balls_to_remove.append(ball)
                self.play_sound(self.catch_sound)
            
            # Check if ball fell off screen
            elif ball.y > SCREEN_HEIGHT:
                self.lives -= 1
                balls_to_remove.append(ball)
                self.play_sound(self.miss_sound)
                
                if self.lives <= 0:
                    self.state = STATE_GAME_OVER
                    self.play_sound(self.gameover_sound)
                    self.add_high_score(self.score, self.game_time)
        
        # Remove collected or missed balls
        for ball in balls_to_remove:
            self.balls.remove(ball)
    
    def draw(self):
        """Draw everything"""
        if self.state == STATE_MENU:
            self.draw_menu()
        elif self.state == STATE_PLAYING:
            self.draw_playing()
        elif self.state == STATE_GAME_OVER:
            self.draw_game_over()
        elif self.state == STATE_LEADERBOARD:
            self.draw_leaderboard()
        elif self.state == STATE_OPTIONS:
            self.draw_options()
        
        pygame.display.flip()
    
    def draw_menu(self):
        """Draw main menu"""
        self.screen.blit(self.background_img, (0, 0))
        
        # Draw title
        title = self.font_large.render("CATCH THE BALL", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(title, title_rect)
        
        # Draw menu options
        for i, option in enumerate(self.menu_options):
            color = YELLOW if i == self.menu_selection else WHITE
            text = self.font_medium.render(option, True, color)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, 250 + i * 70))
            self.screen.blit(text, text_rect)
        
        # Draw controls hint
        hint = self.font_tiny.render("Use UP/DOWN and ENTER to navigate", True, WHITE)
        hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
        self.screen.blit(hint, hint_rect)
    
    def draw_playing(self):
        """Draw playing state"""
        self.screen.blit(self.background_img, (0, 0))
        
        # Draw basket
        self.basket.draw(self.screen)
        
        # Draw balls
        for ball in self.balls:
            ball.draw(self.screen)
        
        # Draw HUD
        score_text = self.font_small.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
        lives_text = self.font_small.render(f"Lives: {self.lives}", True, WHITE)
        self.screen.blit(lives_text, (10, 50))
        
        time_text = self.font_small.render(f"Time: {self.game_time}s", True, WHITE)
        self.screen.blit(time_text, (SCREEN_WIDTH - 150, 10))
        
        # Draw controls hint
        hint = self.font_tiny.render("Arrow Keys / A-D to move | ESC to menu", True, WHITE)
        hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 20))
        self.screen.blit(hint, hint_rect)
    
    def draw_game_over(self):
        """Draw game over screen"""
        self.screen.blit(self.background_img, (0, 0))
        
        # Draw game over text
        game_over_text = self.font_large.render("GAME OVER", True, RED)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(game_over_text, game_over_rect)
        
        # Draw score
        score_text = self.font_medium.render(f"Final Score: {self.score}", True, YELLOW)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 250))
        self.screen.blit(score_text, score_rect)
        
        # Draw time
        time_text = self.font_medium.render(f"Time: {self.game_time}s", True, WHITE)
        time_rect = time_text.get_rect(center=(SCREEN_WIDTH // 2, 320))
        self.screen.blit(time_text, time_rect)
        
        # Draw play again hint
        hint1 = self.font_small.render("Press SPACE to play again", True, GREEN)
        hint1_rect = hint1.get_rect(center=(SCREEN_WIDTH // 2, 420))
        self.screen.blit(hint1, hint1_rect)
        
        hint2 = self.font_small.render("Press ESC for menu", True, WHITE)
        hint2_rect = hint2.get_rect(center=(SCREEN_WIDTH // 2, 470))
        self.screen.blit(hint2, hint2_rect)
    
    def draw_leaderboard(self):
        """Draw leaderboard"""
        self.screen.blit(self.background_img, (0, 0))
        
        # Draw title
        title = self.font_large.render("LEADERBOARD", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 60))
        self.screen.blit(title, title_rect)
        
        # Draw high scores
        if self.high_scores:
            for i, entry in enumerate(self.high_scores[:10]):
                y_pos = 150 + i * 40
                rank_text = self.font_small.render(f"{i+1}.", True, WHITE)
                self.screen.blit(rank_text, (150, y_pos))
                
                score_text = self.font_small.render(f"Score: {entry['score']}", True, YELLOW)
                self.screen.blit(score_text, (220, y_pos))
                
                time_text = self.font_small.render(f"Time: {entry['time']}s", True, WHITE)
                self.screen.blit(time_text, (420, y_pos))
        else:
            no_scores = self.font_medium.render("No high scores yet!", True, WHITE)
            no_scores_rect = no_scores.get_rect(center=(SCREEN_WIDTH // 2, 300))
            self.screen.blit(no_scores, no_scores_rect)
        
        # Draw back hint
        hint = self.font_small.render("Press ESC or SPACE to return", True, WHITE)
        hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 40))
        self.screen.blit(hint, hint_rect)
    
    def draw_options(self):
        """Draw options screen"""
        self.screen.blit(self.background_img, (0, 0))
        
        # Draw title
        title = self.font_large.render("OPTIONS", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 80))
        self.screen.blit(title, title_rect)
        
        # Draw difficulty options
        diff_label = self.font_medium.render("Difficulty:", True, WHITE)
        self.screen.blit(diff_label, (150, 180))
        
        difficulties = ["Easy (1)", "Medium (2)", "Hard (3)"]
        for i, diff in enumerate(difficulties):
            color = YELLOW if self.difficulty == diff.split()[0].lower() else WHITE
            text = self.font_small.render(diff, True, color)
            self.screen.blit(text, (150, 240 + i * 50))
        
        # Draw sound options
        sfx_text = f"Sound Effects (S): {'ON' if self.sfx_enabled else 'OFF'}"
        sfx_color = GREEN if self.sfx_enabled else RED
        sfx_render = self.font_small.render(sfx_text, True, sfx_color)
        self.screen.blit(sfx_render, (150, 400))
        
        # Draw back hint
        hint = self.font_small.render("Press ESC or SPACE to return", True, WHITE)
        hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 40))
        self.screen.blit(hint, hint_rect)
    
    def run(self):
        """Main game loop"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()


class Basket:
    """Basket class for catching balls"""
    
    def __init__(self, x, y, image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        self.speed = 7
    
    def move(self, direction):
        """Move basket left (-1) or right (1)"""
        self.rect.x += direction * self.speed
        
        # Keep basket on screen
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
    
    def draw(self, screen):
        """Draw basket"""
        screen.blit(self.image, self.rect)


class Ball:
    """Ball class for falling objects"""
    
    def __init__(self, x, y, image, speed):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        self.speed = speed
        # Use float for smooth sub-pixel movement, sync to rect for collision
        self.y = float(y)
    
    def update(self):
        """Update ball position"""
        self.y += self.speed
        self.rect.centery = int(self.y)
    
    def check_collision(self, basket):
        """Check collision with basket"""
        return self.rect.colliderect(basket.rect)
    
    def draw(self, screen):
        """Draw ball"""
        screen.blit(self.image, self.rect)


if __name__ == "__main__":
    game = Game()
    game.run()
