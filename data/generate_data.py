import pandas as pd
import numpy as np
import random

def generate_synthetic_data(num_samples=500):
    """
    Generates synthetic survey data for two distinct personas.
    Group A: High Openness, Low Conscientiousness
    Group B: Low Openness, High Conscientiousness
    """
    
    # 1. Define Personas
    personas = {
        "Group_A": {
            "description": "I am a curious, imaginative person who loves trying new things, but I can be a bit disorganized and sometimes miss deadlines.",
            "traits": {"Openness": "High", "Conscientiousness": "Low"},
            "bias": {"Openness": 4.2, "Conscientiousness": 1.8} # Mean Likert (1-5)
        },
        "Group_B": {
            "description": "I am a practical, organized person who values routine and reliability, but I tend to stick to what I know rather than seeking out new experiences.",
            "traits": {"Openness": "Low", "Conscientiousness": "High"},
            "bias": {"Openness": 1.8, "Conscientiousness": 4.2}
        }
    }

    # 2. Define Questions mapping to traits
    questions = [
        # Openness Items
        {"text": "I enjoy trying new foods.", "trait": "Openness"},
        {"text": "I have a vivid imagination.", "trait": "Openness"},
        {"text": "I am interested in abstract ideas.", "trait": "Openness"},
        {"text": "I avoid philosophical discussions.", "trait": "Openness", "reverse": True},
        {"text": "I do not like art.", "trait": "Openness", "reverse": True},
        
        # Conscientiousness Items
        {"text": "I keep my things neat and clean.", "trait": "Conscientiousness"},
        {"text": "I get chores done right away.", "trait": "Conscientiousness"},
        {"text": "I like order.", "trait": "Conscientiousness"},
        {"text": "I often forget to put things back in their proper place.", "trait": "Conscientiousness", "reverse": True},
        {"text": "I leave my belongings around.", "trait": "Conscientiousness", "reverse": True}
    ]

    expected_len = num_samples // 2
    
    data = []

    for group_id, profile in personas.items():
        for _ in range(expected_len):
            # Select a random question
            q = random.choice(questions)
            
            # Determine base mean response based on group trait
            trait = q["trait"]
            base_mean = profile["bias"][trait]
            
            # Adjust for reverse coded items
            if q.get("reverse"):
                # If high trait implies high score (5), reverse implies low score (1). 
                # So if base_mean is 4.2 (High), reverse item should be low (e.g. 1.8)
                # Simple flip: 6 - score
                mu = 6 - base_mean
            else:
                mu = base_mean
            
            # Sample from Normal distribution and clip to 1-5
            score = int(np.clip(np.random.normal(mu, 0.8), 1, 5))
            
            row = {
                "persona_description": profile["description"],
                "question": q["text"],
                "likert_response": score,
                "group_id": group_id,
                "trait": trait # Helper col
            }
            data.append(row)

    # Convert to DataFrame
    df = pd.DataFrame(data)
    
    # Shuffle
    df = df.sample(frac=1).reset_index(drop=True)
    
    return df

if __name__ == "__main__":
    print("Generating synthetic data...")
    df = generate_synthetic_data()
    output_path = "data/data.csv"
    df.to_csv(output_path, index=False)
    print(f"Data saved to {output_path}")
    print(df.groupby(["group_id", "trait"])["likert_response"].mean())
