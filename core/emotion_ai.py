import numpy as np
import gensim.downloader as api
from sklearn.linear_model import LinearRegression

class EmotionEngine:
    def __init__(self):
        print("Loading Word Embeddings (this may take a moment)...")
        # LO1: Using pre-trained Word Vectors (GloVe-twitter-25 is lightweight)
        self.model = api.load("glove-twitter-25")
        
        # LO1: We simulate a regression model by defining "Anchor Emotions"
        # We 'train' a simple linear model to map these vectors to our output parameters
        # Output Format: [Red, Green, Blue, Tempo, Pitch_Shift]
        X = []
        y = []
        
        # Training Data (Concept -> Target Values)
        training_data = {
            "happy":    [255, 255, 0,   140,  12], # Yellow, Fast, High Pitch
            "sad":      [0,   0,   255, 60,  -12], # Blue, Slow, Low Pitch
            "angry":    [255, 0,   0,   180,   0], # Red, Very Fast, Mid Pitch
            "calm":     [0,   255, 255, 70,    0], # Cyan, Slow, Mid Pitch
            "scared":   [128, 0,   128, 160,   5], # Purple, Fast, High jitter
        }
        
        for word, values in training_data.items():
            if word in self.model:
                X.append(self.model[word])
                y.append(values)
                
        # Train the Regression Model
        self.regressor = LinearRegression()
        self.regressor.fit(X, y)
        print("Emotion Regression Model Trained.")

    def get_mood_parameters(self, text):
        """
        Input: User sentence (e.g., "I feel ecstatic")
        Output: Continuous values for RGB and Music
        """
        words = text.lower().split()
        vectors = [self.model[w] for w in words if w in self.model]
        
        if not vectors:
            return None # No known words found
            
        # Average the vectors of the sentence
        avg_vector = np.mean(vectors, axis=0).reshape(1, -1)
        
        # Predict continuous values (Regression)
        prediction = self.regressor.predict(avg_vector)[0]
        
        # Clamp values to valid ranges
        r, g, b, tempo, pitch = prediction
        return {
            "color": (int(np.clip(r, 0, 255)), int(np.clip(g, 0, 255)), int(np.clip(b, 0, 255))),
            "tempo": int(np.clip(tempo, 40, 200)),
            "pitch_shift": int(np.clip(pitch, -24, 24))
        }