import numpy as np
import pygame

class SoundSynth:
    def __init__(self, sample_rate=44100):
        self.sample_rate = sample_rate
        pygame.mixer.set_num_channels(8) # Allow multiple notes at once
        
    def midi_to_freq(self, midi_note):
        """Converts MIDI note number to Frequency (Hz)"""
        return 440.0 * (2.0 ** ((midi_note - 69) / 12.0))
        
    def generate_wave(self, freq, duration=0.5, volume=0.5):
        """Generates a sine wave buffer using NumPy"""
        n_samples = int(self.sample_rate * duration)
        
        # Create the time array
        t = np.linspace(0, duration, n_samples, False)
        
        # Generate Sine Wave (Pure Tone)
        # formula: sin(2 * pi * frequency * time)
        wave = np.sin(2 * np.pi * freq * t) * volume
        
        # Apply a simple "Fade Out" envelope so it doesn't click
        envelope = np.linspace(1.0, 0.0, n_samples)
        wave = wave * envelope
        
        # Convert to 16-bit signed integers (standard audio format)
        audio_data = (wave * 32767).astype(np.int16)
        
        # Stereo (duplicate for Left and Right speakers)
        stereo_data = np.column_stack((audio_data, audio_data))
        
        return np.ascontiguousarray(stereo_data)

    def play_note(self, midi_note, duration=0.5):
        freq = self.midi_to_freq(midi_note)
        sound_array = self.generate_wave(freq, duration)
        sound = pygame.sndarray.make_sound(sound_array)
        sound.play()