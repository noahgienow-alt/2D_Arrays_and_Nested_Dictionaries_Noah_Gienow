#2D Arrays and Nested Dictionaries - Noah Gienow
#April 24, 2026

# This program creates a dictionary to store characters
#and their basic information such as powers, locations,
#and inventories

characters = {
    "Captain America": {  # Character name (key)
        "true identity": "Steve Rogers",  # Captain America's real name
        "Power": "Super Soldier Serum",  # Gives enhanced strength, speed, and endurance
        "hp": "100 health points"  # Amount of health the character has
        },
    "The Hulk": {  # Another character entry
        "true identity": "Bruce Banner",  # Hulk's human identity
        "Power": "Super Strength",  # Hulk has extremely high strength
        "hp": "300 health points"  # Hulk has very high health
        },
    "Spiderman": {  # Third character
        "true identity": "Peter Parker",  # Spiderman's real identity
        "Power": "Spider Sense",  # Ability to sense danger before it happens
        "hp": "150 health points"  # Medium health level
        },
    }

# Loop through each character and their information
for character, character_info in characters.items():  # character = name, character_info = inner dictionary
    name = character_info["true identity"]  # Extract the real name
    power = character_info["Power"]  # Extract the power
    hp = character_info["hp"]  # Extract health points
    
    print(f"{character}'s secret identity is {name}")  # Display identity
    print(f"{character}'s power is {power}")  # Display power
    print(f"{character} has {hp}\n")  # Display health with spacing


# Create a dictionary to store location information for each character
locations = {
    "Captain America": {  # Character name
        "Home": "Brooklyn",  # Where the character currently lives
        "Birth Place": "New Jersey",  # Where the character was born
        "Headquarters": "SHIELD HQ"  # Main base of operations
        },
    "The Hulk": {
        "Home": "Brazil",  # Hulk hides in remote places
        "Birth Place": "Ohio",  # Bruce Banner's birthplace
        "Headquarters": "a private island in Mexico"  # Secret location used as base
        },
    "Spiderman": {
        "Home": "New York City",  # Lives in NYC
        "Birth Place": "Queens",  # Born in Queens, NY
        "Headquarters": "Avengers Tower"  # Works with Avengers here
        },
    }

# Loop through each character's location info
for location, location_info in locations.items():  # location = character name
    home = location_info["Home"]  # Get home location
    birthplace = location_info["Birth Place"]  # Get birthplace
    headquarters = location_info["Headquarters"]  # Get headquarters
    
    print(f"{location}'s Home is {home}")  # Display home
    print(f"{location}'s Birth place is {birthplace}")  # Display birthplace
    print(f"{location}'s Headquarters is {headquarters}\n")  # Display HQ


# Create a dictionary for each character's inventory (items and stats)
Inventories = {
    "Captain America": {
        "Shield": {  # Item name
            "Description": "Made from unbreakable metal",  # Vibranium shield that cannot be destroyed easily
            "Damage": "15",  # Can be used offensively
            "Protection": "30"  # High defensive capability
            },
        "Uniform": {
            "Description": "Kevlar-lined fire resistant suit",  # Protective suit that resists bullets and fire
            "Damage": "0",  # Does not deal damage
            "Protection": "20"  # Provides decent protection
            },
        "Utility Belt": {
            "Description": "Pouches with various tools",  # Contains gadgets and useful tools
            "Damage": "5",  # Small offensive capability
            "Protection": "5"  # Minimal protection
            }
        },
    "The Hulk": {
        "Healing factor": {
            "Description": "Can heal from almost any injury",  # Rapid regeneration ability
            "Damage": "0",  # Not used for attacking
            "Protection": "50"  # Extremely high durability
            },
        "Fists": {
            "Description": "Can punch through anything",  # Massive physical strength in attacks
            "Damage": "80",  # Very high damage output
            "Protection": "20"  # Some defensive capability
            },
        "Indestructible skin": {
            "Description": "Stops the hulk from being hurt",  # Skin resists most damage
            "Damage": "0",  # No offensive use
            "Protection": "70"  # Very high protection
            }
        },
    "Spiderman": {
        "Web Slingers": {
            "Description": "Allows spiderman to shoot webs",  # Used for movement and trapping enemies
            "Damage": "10",  # Can restrain or hit enemies
            "Protection": "10"  # Some defensive use
            },
        "Friday": {
            "Description": "Artificial intelligence given to him by tony stark",  # AI assistant for support
            "Damage": "0",  # No direct attack ability
            "Protection": "15"  # Helps with awareness and defense
            },
        "Suit": {
            "Description": "A simple suit designed to protect his identity",  # Basic suit for anonymity
            "Damage": "0",  # No damage capability
            "Protection": "5"  # Very low protection
            }
        }
    }

# Loop through each character and their inventory
for character, items in Inventories.items():  # character = name, items = their inventory
    print(f"\n{character}'s Inventory:")  # Print character inventory header
    
    # Loop through each item in the inventory
    for item_name, item_info in items.items():  # item_name = item, item_info = details
        description = item_info["Description"]  # Get item description
        damage = item_info["Damage"]  # Get damage value
        protection = item_info["Protection"]  # Get protection value
        
        print(f"Item: {item_name}")  # Display item name
        print(f"Description: {description}")  # Display description
        print(f"Damage: {damage}")  # Display damage stat
        print(f"Protection: {protection}")  # Display protection stat