#!/usr/bin/env python3
import json
from datetime import datetime, timezone

def generate_prediction(match):
    return {
        "match_id": match["id"],
        "prediction": "home_win" if match["home_strength"] > match["away_strength"] else "away_win",
        "confidence": 0.62,
        "generated_at": datetime.now(timezone.utc).isoformat()
    }

def main():
    try:
        with open("fixtures.json", "r") as f:
            fixtures = json.load(f)
    except FileNotFoundError:
        print("fixtures.json not found. Crie o arquivo e rode novamente.")
        return

    predictions = [generate_prediction(m) for m in fixtures]

    with open("predictions.json", "w") as f:
        json.dump(predictions, f, indent=2, ensure_ascii=False)

    print("Predictions saved to predictions.json")

if __name__ == "__main__":
    main()
