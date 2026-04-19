d_move_info = {
    "Normal": "Max Strike",
    "Fighting": "Max Knuckle",
    "Flying": "Max Airstream",
    "Poison": "Max Ooze",
    "Ground": "Max Quake",
    "Rock": "Max Rockfall",
    "Bug": "Max Flutterby",
    "Ghost": "Max Phantasm",
    "Steel": "Max Steelspike",
    "Fire": "Max Flare",
    "Water": "Max Geyser",
    "Grass": "Max Overgrowth",
    "Electric": "Max Lightning",
    "Psychic": "Max Mindstorm",
    "Ice": "Max Hailstorm",
    "Dragon": "Max Wyrmwind",
    "Dark": "Max Darkness",
    "Fairy": "Max Starfall"
}

g_move_info = {
    "Venusaur": ["Grass", "G-Max Vine Lash"],
    "Charizard": ["Fire", "G-Max Wildfire"],
    "Blastoise": ["Water", "G-Max Cannonade"],
    "Butterfree": ["Bug", "G-Max Befuddle"],
    "Pikachu": ["Electric", "G-Max Volt Crash"],
    "Meowth": ["Normal", "G-Max Gold Rush"],
    "Machamp": ["Fighting", "G-Max Chi Strike"],
    "Gengar": ["Ghost", "G-Max Terror"],
    "Kingler": ["Water", "G-Max Foam Burst"],
    "Lapras": ["Ice", "G-Max Resonance"],
    "Eevee": ["Normal", "G-Max Cuddle"],
    "Snorlax": ["Normal", "G-Max Replenish"],
    "Garbodor": ["Poison", "G-Max Malodor"],
    "Melmetal": ["Steel", "G-Max Meltdown"],
    "Rillaboom": ["Grass", "G-Max Drum Solo"],
    "Cinderace": ["Fire", "G-Max Fireball"],
    "Inteleon": ["Water", "G-Max Hydrosnipe"],
    "Corviknight": ["Flying", "G-Max Wind Rage"],
    "Orbeetle": ["Psychic", "G-Max Gravitas"],
    "Drednaw": ["Water", "G-Max Stonesurge"],
    "Coalossal": ["Rock", "G-Max Volcalith"],
    "Flapple": ["Grass", "G-Max Tartness"],
    "Appletun": ["Grass", "G-Max Sweetness"],
    "Sandaconda": ["Ground", "G-Max Sandblast"],
    "Toxtricity": ["Electric", "G-Max Stun Shock"],
    "Centiskorch": ["Fairy", "G-Max Centiferno"],
    "Hatterene": ["Fire", "G-Max Smite"],
    "Grimmsnarl": ["Dark", "G-Max Snooze"],
    "Alcremie": ["Fairy", "G-Max Finale"],
    "Copperajah": ["Steel", "G-Max Steelsurge"],
    "Duraludon": ["Dragon", "G-Max Depletion"],
}

def get_d_move(pokemon, movetype, movecat, num):
    if type != "Special":
        if movecat == "Status":
            return " | maxmove"+num+" = Max Guard"
        return " | maxmove"+num+" = "+d_move_info[movetype]
    if pokemon == "Urshifu":
        if movetype == "Dark":
            is_single = ""
            while is_single != "Y" and is_single != "N":
                is_single = input("Is this Urshify in its Single Strike forme? (Y/N) ").upper()
                if is_single != "Y" and is_single != "N":
                    print("Please input either 'Y' (for yes) or 'N' (for no).")
            if is_single == "N":
                return " | maxmove"+num+" = G-Max One Blow"
        elif movetype == "Water":
            is_rapid = ""
            while is_rapid != "Y" and is_rapid != "N":
                is_rapid = input("Is this Urshify in its Rapid Strike forme? (Y/N) ").upper()
                if is_rapid != "Y" and is_rapid != "N":
                    print("Please input either 'Y' (for yes) or 'N' (for no).")
            if is_rapid == "Y":
                return " | maxmove"+num+" = G-Max Rapid Flow"
    elif g_move_info.__contains__(pokemon):
        return " | maxmove"+num+" = "+g_move_info[pokemon]
    return ""
