import pandas as pd
import pickle
from config.premium_label_map import PREMIUM_LABEL_MAP

#import the ml model
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)


class_labels = model.classes_.tolist()

#It should be from MLFlow registry
MODEL_VERSION = '1.0.0'

def predict_output(user_input: dict):
    input_df = pd.DataFrame(user_input)
    #predict the class 
    predicted_class = PREMIUM_LABEL_MAP[int(model.predict(input_df)[0])]

    # Get probabilities for all the classes
    probabilities = model.predict_proba(input_df)[0]
    confidence = max(probabilities)

    #create a mappping{class_name: prob}
    class_prob = {
        PREMIUM_LABEL_MAP[class_id]: round(prob,4)
        for class_id , prob in zip(class_labels,probabilities)
    }

    
    return{
        "predicted_category": predicted_class,
        "confidence": confidence,
        'class_probabilities': class_prob
     }
