z_move_info = {
    "Normal": "Breakneck Blitz",
    "Fighting": "All-Out Pummeling",
    "Flying": "Supersonic Skystrike",
    "Poison": "Acid Downpour",
    "Ground": "Tectonic Rage",
    "Rock": "Continental Crush",
    "Bug": "Savage Spin-Out",
    "Ghost": "Never-Ending Nightmare",
    "Steel": "Corkscrew Crash",
    "Fire": "Inferno Overdrive",
    "Water": "Hydro Vortex",
    "Grass": "Bloom Doom",
    "Electric": "Gigavolt Havoc",
    "Psychic": "Shattered Psyche",
    "Ice": "Subzero Slammer",
    "Dragon": "Devastating Drake",
    "Dark": "Black Hole Eclipse",
    "Fairy": "Twinkle Tackle"
}

special_z_move_info = {
    "Raichu": ["Thunderbolt", "Stoked Sparksurfer"],
    "Eevee": ["Last Resort", "Extreme Evoboost"],
    "Snorlax": ["Giga Impact", "Pulverizing Pancake"],
    "Mew": ["Psychic", "Genesis Supernova"],
    "Decidueye": ["Spirit Shackle", "Sinister Arrow Raid"],
    "Incineroar": ["Darkest Lariat", "Malicious Moonsault"],
    "Primarina": ["Sparkling Aria", "Oceanic Operetta"],
    "Lycanroc": ["Stone Edge", "Splintered Stormshards"],
    "Mimikyu": ["Play Rough", "Let's Snuggle Forever"],
    "Kommo-o": ["Clanging Scales", "Clangorous Soulblaze"],
    "Tapu Koko": ["Nature's Madness", "Guardian of Alola"],
    "Tapu Lele": ["Nature's Madness", "Guardian of Alola"],
    "Tapu Bulu": ["Nature's Madness", "Guardian of Alola"],
    "Tapu Fini": ["Nature's Madness", "Guardian of Alola"],
    "Solgaleo": ["Sunsteel Strike", "Searing Sunraze Smash"],
    "Lunala": ["Moongeist Beam", "Menacing Moonraze Maelstrom"],
    "Marshadow": ["Spectral Thief", "Soul-Stealing 7-Star Strike"]
}

def get_z_move(pokemon, move, movetype, type, num):
    if type != "Special":
        if movetype == type:
            return " | z-move"+num+" = "+z_move_info[type]
        return ""
    if pokemon == "Pikachu":
        if move == "Volt Tackle":
            is_cap = ""
            while is_cap != "Y" and is_cap != "N":
                is_cap = input("Is this Pikachu wearing a cap? (Y/N) ").upper()
                if is_cap != "Y" and is_cap != "N":
                    print("Please input either 'Y' (for yes) or 'N' (for no).")
            if is_cap == "N":
                return " | z-move"+num+" = Catastropika"
        elif move == "Thunderbolt":
            is_cap = ""
            while is_cap != "Y" and is_cap != "N":
                is_cap = input("Is this Pikachu wearing a cap? (Y/N) ").upper()
                if is_cap != "Y" and is_cap != "N":
                    print("Please input either 'Y' (for yes) or 'N' (for no).")
            if is_cap == "Y":
                return " | z-move"+num+" = 10,000,000 Volt Thunderbolt"
    elif pokemon == "Necrozma":
        if move == "Sunsteel Strike":
            is_dusk = ""
            while is_dusk != "Y" and is_dusk != "N":
                is_dusk = input("Is this Necrozma in Dusk Mane forme? (Y/N) ").upper()
                if is_dusk != "Y" and is_dusk != "N":
                    print("Please input either 'Y' (for yes) or 'N' (for no).")
            if is_dusk == "Y":
                return " | z-move"+num+" = Searing Sunraze Smash"
        elif move == "Moongeist Beam":
            is_dawn = ""
            while is_dawn != "Y" and is_dawn != "N":
                is_dawn = input("Is this Necrozma in Dawn Wings forme? (Y/N) ").upper()
                if is_dawn != "Y" and is_dawn != "N":
                    print("Please input either 'Y' (for yes) or 'N' (for no).")
            if is_dawn == "Y":
                return " | z-move"+num+" = Menacing Moonraze Maelstrom"
        elif move == "Photon Geyser":
            is_ultra = ""
            while is_ultra != "Y" and is_ultra != "N":
                is_ultra = input("Is this Necrozma in Ultra forme? (Y/N) ").upper()
                if is_ultra != "Y" and is_ultra != "N":
                    print("Please input either 'Y' (for yes) or 'N' (for no).")
            if is_ultra == "Y":
                return " | z-move"+num+" = Light That Burns The Sky"
    elif special_z_move_info.__contains__(pokemon):
        return " | z-move"+num+" = "+special_z_move_info[pokemon]
    return ""
