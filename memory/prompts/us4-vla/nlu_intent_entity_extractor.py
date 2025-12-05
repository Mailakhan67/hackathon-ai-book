# Conceptual Code Example: Natural Language Understanding (NLU) for Robot Commands
# File: code/vla/nlu_intent_entity_extractor.py

import re

class NLUIntentEntityExtractor:
    """
    Conceptual NLU system to extract intent and entities from simple robot commands.
    This script is illustrative and demonstrates basic regex-based extraction.
    For production, consider using libraries like spaCy, NLTK, or specialized NLU services.
    """
    def __init__(self):
        # Define patterns for intents and entities
        self.patterns = {
            "move": {
                "intent_phrases": ["move", "go", "navigate", "head to"],
                "entity_patterns": {
                    "direction": r"(forward|backward|left|right)",
                    "distance": r"(\d+\.?\d*)\s*(meter|meters|cm|centimeter|centimeters)",
                    "location": r"(to the (?:kitchen|bedroom|living room|docking station))"
                }
            },
            "pick_up": {
                "intent_phrases": ["pick up", "grasp", "take"],
                "entity_patterns": {
                    "object": r"(the\s+(?:red|blue|green|yellow)?\s*(?:block|cup|bottle|tool))"
                }
            },
            "report": {
                "intent_phrases": ["report", "tell me", "what is"],
                "entity_patterns": {
                    "status_query": r"(your current status|the battery level|the temperature)"
                }
            },
            "turn": {
                "intent_phrases": ["turn", "rotate"],
                "entity_patterns": {
                    "direction": r"(left|right)",
                    "angle": r"(\d+)\s*(degree|degrees)"
                }
            }
        }

    def extract_intent_and_entities(self, command: str) -> dict:
        """
        Extracts intent and entities from a given natural language command.
        """
        command_lower = command.lower()
        
        # Initialize results
        result = {"command": command, "intent": "unknown", "entities": {}}

        # Iterate through defined intents
        for intent_name, intent_data in self.patterns.items():
            # Check for intent phrases
            for phrase in intent_data["intent_phrases"]:
                if phrase in command_lower:
                    result["intent"] = intent_name
                    
                    # Extract entities for the detected intent
                    for entity_type, pattern in intent_data["entity_patterns"].items():
                        match = re.search(pattern, command_lower)
                        if match:
                            # Use group(1) for the main captured value
                            # For locations, group(0) might be better if the "to the" is desired
                            if entity_type == "location":
                                result["entities"][entity_type] = match.group(0).replace("to the ", "").strip()
                            elif entity_type == "object":
                                result["entities"][entity_type] = match.group(1).replace("the ", "").strip()
                            else:
                                result["entities"][entity_type] = match.group(1).strip()
                                
                            # Handle units for distance
                            if entity_type == "distance":
                                value, unit = match.groups()
                                result["entities"]["distance_value"] = float(value)
                                result["entities"]["distance_unit"] = unit
                                del result["entities"]["distance"] # Remove raw distance
                                
                            # Handle units for angle
                            if entity_type == "angle":
                                value, unit = match.groups()
                                result["entities"]["angle_value"] = int(value)
                                result["entities"]["angle_unit"] = unit
                                del result["entities"]["angle"] # Remove raw angle
                                
                    return result # Return as soon as an intent is found

        return result # If no intent is found

def main():
    extractor = NLUIntentEntityExtractor()

    test_commands = [
        "Robot, move forward 5 meters.",
        "Pick up the red block.",
        "Tell me your current status.",
        "Go to the kitchen.",
        "Turn right 90 degrees.",
        "Navigate left 2 centimeters.",
        "What is the battery level?",
        "Grasp the blue bottle."
    ]

    print("--- Conceptual NLU for Robot Commands ---")
    for cmd in test_commands:
        print(f"\nCommand: '{cmd}'")
        extracted = extractor.extract_intent_and_entities(cmd)
        print(f"Extracted: {extracted}")
        
        # Simulate action based on intent
        if extracted["intent"] == "move":
            direction = extracted["entities"].get("direction", "unknown")
            distance_value = extracted["entities"].get("distance_value", 0)
            distance_unit = extracted["entities"].get("distance_unit", "")
            location = extracted["entities"].get("location", "none")
            
            if location != "none":
                print(f"  -> Robot conceptually navigates to: {location}")
            else:
                print(f"  -> Robot conceptually moves {direction} by {distance_value} {distance_unit}.")
        elif extracted["intent"] == "pick_up":
            obj = extracted["entities"].get("object", "something")
            print(f"  -> Robot conceptually attempts to pick up: {obj}.")
        elif extracted["intent"] == "report":
            query = extracted["entities"].get("status_query", "status")
            print(f"  -> Robot conceptually reports on: {query}.")
        elif extracted["intent"] == "turn":
            direction = extracted["entities"].get("direction", "unknown")
            angle_value = extracted["entities"].get("angle_value", 0)
            angle_unit = extracted["entities"].get("angle_unit", "")
            print(f"  -> Robot conceptually turns {direction} by {angle_value} {angle_unit}.")
        else:
            print(f"  -> Robot does not understand command intent: '{extracted['intent']}'.")

if __name__ == '__main__':
    main()
