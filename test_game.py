"""
Simple test to verify the game can be initialized.
This tests that all modules can be imported and the game structure is valid.
"""
import sys
import os

# Set dummy audio driver to avoid audio issues in CI (must be before pygame import)
os.environ['SDL_AUDIODRIVER'] = 'dummy'
os.environ['SDL_VIDEODRIVER'] = 'dummy'

# Import pygame first to suppress warnings
import pygame
pygame.init()

# Import the game module
from catch_the_ball import Game, Basket, Ball

def test_game_initialization():
    """Test that the game can be initialized"""
    print("Testing game initialization...")
    game = Game()
    assert game is not None
    assert game.screen is not None
    assert game.state == "menu"
    assert game.score == 0
    assert game.lives == 3
    print("✓ Game initialization successful")

def test_basket_creation():
    """Test that basket can be created"""
    print("Testing basket creation...")
    basket_surface = pygame.Surface((100, 40))
    basket = Basket(400, 500, basket_surface)
    assert basket is not None
    assert basket.rect.centerx == 400
    assert basket.speed == 7
    print("✓ Basket creation successful")

def test_ball_creation():
    """Test that ball can be created"""
    print("Testing ball creation...")
    ball_surface = pygame.Surface((30, 30))
    ball = Ball(400, 100, ball_surface, 5)
    assert ball is not None
    assert ball.rect.centerx == 400
    assert ball.speed == 5
    print("✓ Ball creation successful")

def test_high_scores():
    """Test high score system"""
    print("Testing high score system...")
    game = Game()
    initial_count = len(game.high_scores)
    game.add_high_score(100, 30)
    assert len(game.high_scores) >= initial_count
    print("✓ High score system working")

if __name__ == "__main__":
    print("Running Catch the Ball game tests...\n")
    
    try:
        test_game_initialization()
        test_basket_creation()
        test_ball_creation()
        test_high_scores()
        
        print("\n✅ All tests passed!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        pygame.quit()
