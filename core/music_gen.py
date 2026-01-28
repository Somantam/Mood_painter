from midiutil import MIDIFile
import time

class MusicGenerator:
    def generate_midi(self, mood_params, filename="mood_music.mid"):
        tempo = mood_params['tempo']
        pitch_shift = mood_params['pitch_shift']
        
        # Create MIDI object
        midi = MIDIFile(1)
        midi.addTempo(0, 0, tempo)
        
        # Select Scale based on pitch/tempo (Simplistic mapping for demo)
        # Fast/High = Major, Slow/Low = Minor
        if pitch_shift >= 0:
            scale = [0, 2, 4, 5, 7, 9, 11] # Major
            root = 60 + pitch_shift # Middle C + shift
        else:
            scale = [0, 2, 3, 5, 7, 8, 10] # Minor
            root = 60 + pitch_shift
            
        # Generate a procedural melody (fractal-like structure)
        notes = [] # Store for visualization sync
        current_time = 0
        
        for i in range(16): # 16 beats
            degree = scale[i % len(scale)]
            note = root + degree
            duration = 1 # Quarter note
            
            # Add note to MIDI
            midi.addNote(0, 0, note, current_time, duration, 100)
            
            # Store for visual sync: (Time, Pitch)
            notes.append({"time": current_time, "pitch": note})
            
            current_time += 1
            
        with open(filename, "wb") as output_file:
            midi.writeFile(output_file)
            
        return filename, notes