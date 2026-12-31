def generate_sekai_prompt(character_name, setting="modern Tokyo"):
    prompt = f"""
    # Character Profile: {character_name}
    - **Appearance:** Detailed physical description including hair color, eye shape, and unique accessories.
    - **Personality:** A mix of tsundere and kuudere traits, with a hidden soft spot for the protagonist.
    - **Backstory:** Grew up in a high-tech apartment complex in {setting}, where they discovered their ability to manipulate digital interfaces.
    
    # Scene Description
    The scene takes place in a neon-lit alleyway at midnight. Rain is falling, reflecting the holographic advertisements above. {character_name} is leaning against a vending machine, holding a glowing smartphone that displays a secret message from the user.
    
    # Interaction
    When the user approaches, {character_name} will initially act aloof but quickly reveal their vulnerability by sharing a memory about their childhood home.
    """
    return prompt