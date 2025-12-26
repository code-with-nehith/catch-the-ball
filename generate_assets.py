"""
Generate placeholder game assets for Catch the Ball game.
Run this script to create basic placeholder images and sounds.
"""
import pygame
import os
import math

# Initialize pygame
pygame.init()
pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)

# Create assets directories if they don't exist
os.makedirs('assets/images', exist_ok=True)
os.makedirs('assets/sounds', exist_ok=True)

# Generate basket image (100x40 pixels)
basket_surface = pygame.Surface((100, 40), pygame.SRCALPHA)
pygame.draw.rect(basket_surface, (139, 69, 19), (0, 10, 100, 30))  # Brown basket
pygame.draw.rect(basket_surface, (160, 82, 45), (5, 15, 90, 20))  # Lighter brown interior
pygame.draw.line(basket_surface, (101, 67, 33), (0, 10), (100, 10), 3)  # Top edge
pygame.image.save(basket_surface, 'assets/images/basket.png')
print("✓ Created basket.png")

# Generate ball image (30x30 pixels)
ball_surface = pygame.Surface((30, 30), pygame.SRCALPHA)
pygame.draw.circle(ball_surface, (255, 0, 0), (15, 15), 15)  # Red ball
pygame.draw.circle(ball_surface, (255, 100, 100), (15, 15), 15, 2)  # Highlight
pygame.draw.circle(ball_surface, (200, 0, 0), (18, 12), 5)  # Shading
pygame.image.save(ball_surface, 'assets/images/ball.png')
print("✓ Created ball.png")

# Generate background image (800x600 pixels)
background_surface = pygame.Surface((800, 600))
# Create gradient background
for y in range(600):
    color_value = int(135 + (206 - 135) * (y / 600))
    pygame.draw.line(background_surface, (color_value, color_value + 20, 255), (0, y), (800, y))
pygame.image.save(background_surface, 'assets/images/background.png')
print("✓ Created background.png")

# Generate button image (200x50 pixels)
button_surface = pygame.Surface((200, 50), pygame.SRCALPHA)
pygame.draw.rect(button_surface, (0, 150, 0), (0, 0, 200, 50), border_radius=10)
pygame.draw.rect(button_surface, (0, 200, 0), (5, 5, 190, 40), border_radius=8)
pygame.image.save(button_surface, 'assets/images/button.png')
print("✓ Created button.png")

# Generate simple sounds using pygame.mixer
def generate_simple_sound(filename, frequency, duration):
    """Generate a simple beep sound"""
    import numpy as np
    import wave
    import struct
    
    sample_rate = 22050
    n_samples = int(sample_rate * duration)
    
    # Generate sine wave
    t = np.linspace(0, duration, n_samples, False)
    wave_data = np.sin(2.0 * np.pi * frequency * t)
    
    # Convert to 16-bit integer
    audio = (wave_data * 32767).astype(np.int16)
    
    # Write WAV file
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 2 bytes (16-bit)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(audio.tobytes())

# Generate catch sound (high pitch beep)
generate_simple_sound('assets/sounds/catch.wav', 800, 0.1)
print("✓ Created catch.wav")

# Generate miss sound (low pitch beep)
generate_simple_sound('assets/sounds/miss.wav', 200, 0.2)
print("✓ Created miss.wav")

# Generate game over sound (descending tones)
import numpy as np
import wave

sample_rate = 22050
duration = 0.5
n_samples = int(sample_rate * duration)

t = np.linspace(0, duration, n_samples, False)
# Descending frequency from 600 to 200 Hz
freq = 600 - (400 * t / duration)
wave_data = np.sin(2.0 * np.pi * freq * t)

# Convert to 16-bit integer
audio = (wave_data * 32767).astype(np.int16)

# Write WAV file
with wave.open('assets/sounds/gameover.wav', 'w') as wav_file:
    wav_file.setnchannels(1)
    wav_file.setsampwidth(2)
    wav_file.setframerate(sample_rate)
    wav_file.writeframes(audio.tobytes())

print("✓ Created gameover.wav")

# Generate button click sound (short beep)
generate_simple_sound('assets/sounds/click.wav', 1000, 0.05)
print("✓ Created click.wav")

print("\n✅ All placeholder assets created successfully!")
print("\nNote: These are basic placeholder assets. You can replace them with:")
print("  - Better images from sites like: itch.io, OpenGameArt.org, Kenney.nl")
print("  - Better sounds from: freesound.org, OpenGameArt.org")

pygame.quit()
