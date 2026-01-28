import pygame
import time
from core.emotion_ai import EmotionEngine
from core.music_gen import MusicGenerator
from core.visual_engine import Visualizer
from core.sound_synth import SoundSynth  # <--- NEW IMPORT

# Initialize
pygame.init()
pygame.mixer.init(frequency=44100, size=-16, channels=2) # Init Audio Mixer

SCREEN_SIZE = (800, 600)
screen = pygame.display.set_mode(SCREEN_SIZE)
pygame.display.set_caption("AI Music Mood Painter (LO1 + LO3)")
font = pygame.font.Font(None, 36)

# Load AI Components
engine = EmotionEngine()
music_gen = MusicGenerator()
viz = Visualizer(SCREEN_SIZE)
synth = SoundSynth() # <--- NEW SYNTH

# State
input_text = ""
mood_params = None
music_notes = []
is_playing = False
start_time = 0
tempo_bpm = 120
played_notes = set() # Track which notes we have already played

running = True
while running:
    # 1. Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                # PROCESS INPUT
                print(f"Analyzing: {input_text}")
                mood_params = engine.get_mood_parameters(input_text)
                
                if mood_params:
                    # Generate Art & Music Structure
                    viz.generate_base_shapes(mood_params)
                    midi_file, music_notes = music_gen.generate_midi(mood_params)
                    tempo_bpm = mood_params['tempo']
                    
                    # Start Playback Simulation
                    is_playing = True
                    start_time = time.time()
                    played_notes.clear() # Reset notes
                    input_text = "" # Clear input
            elif event.key == pygame.K_BACKSPACE:
                input_text = input_text[:-1]
            else:
                input_text += event.unicode

    # 2. Update Logic (LO3 Dynamic Sync)
    current_beat = 0
    if is_playing:
        elapsed = time.time() - start_time
        beats_per_sec = tempo_bpm / 60.0
        current_beat = elapsed * beats_per_sec
        
        # --- AUDIO SYNC START ---
        # Check if we should play a note
        for note in music_notes:
            note_time = note["time"]
            note_pitch = note["pitch"]
            note_id = f"{note_time}_{note_pitch}"
            
            # If the song time just passed the note time (within a small window)
            # and we haven't played it yet...
            if note_time <= current_beat < (note_time + 0.5) and note_id not in played_notes:
                synth.play_note(note_pitch, duration=0.5)
                played_notes.add(note_id)
                viz.update(current_beat) # Pulse the visuals ONLY when a note hits
        # --- AUDIO SYNC END ---

        # Stop after 16 beats
        if current_beat > 17:
            is_playing = False

    # 3. Drawing
    if mood_params:
        viz.draw(screen) 
    else:
        screen.fill((30, 30, 30))
        
    # UI Overlay
    txt_surf = font.render("Type mood & Press Enter: " + input_text, True, (255, 255, 255))
    screen.blit(txt_surf, (20, 20))
    
    if is_playing:
        status = font.render(f"Playing... Tempo: {tempo_bpm} BPM", True, (100, 255, 100))
        screen.blit(status, (20, 60))

    pygame.display.flip()

pygame.quit()