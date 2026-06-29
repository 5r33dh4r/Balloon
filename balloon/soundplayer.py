#soundplayer that plays programmed sounds so fuck external assets. The code is copy paste btw :>)

import numpy as np
import pygame
from Config import * # Import your configuration

# Initialize the sound mixer
pygame.mixer.init()

def generate_tone(frequency, duration, volume=0.1, samplerate=44100):#tone generator function

    # Create the time steps based on the sample rate and duration
    t             = np.linspace(0, duration, int(samplerate * duration), endpoint=False) #t -> timestep
    
    # Mathematical sine wave
    wave          = np.sin(2.0 * np.pi * frequency * t)
    
    # Apply volume scaling
    wave          = wave * volume
    
    # Convert the float wave (-1.0 to 1.0) into 16-bit integers for the soundcard
    audio_buffer  = (wave * 32767).astype(np.int16)
    
    # Convert the 1D mono array into a 2D stereo array (Left and Right channels)
    stereo_buffer = np.column_stack((audio_buffer, audio_buffer))
    
    # Create and return a playable Pygame Sound object
    return pygame.sndarray.make_sound(stereo_buffer)


# Synthesize all sound assets entirely in memory
movement = generate_tone(frequency=320, duration=0.08, volume=0.05) 
point    = generate_tone(frequency=580, duration=0.12, volume=0.08) 
dead     = generate_tone(frequency=300, duration=0.50, volume=0.15)
spawn    = generate_tone(frequency=321,duration=0.08,volume=0.10)


# Execution Trigger Functions
def playsnd_movement():
    movement.play()

def playsnd_dead():
    dead.play()

def playsnd_point():
    point.play()

def playsnd_spawn():
    spawn.play



