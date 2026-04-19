from moves import move_info
from typelist import types
from categorylist import categories
from zmoves import get_z_move
from dmoves import get_d_move

def create_move(gen, move_num, z_type, pokemon):
    final_move = ""
    move_num_str = "| move"+str(move_num)
    match move_num:
        case 1:
            move_count = "first"
        case 2:
            move_count = "second"
        case 3:
            move_count = "third"
        case 4:
            move_count = "fourth" 
    new_move = input("What would you like the Pokémon's "+move_count+" move to be? ").title()
    while not(move_info.__contains__(new_move)):
        print("That is not a move.")
        custom_check = ""
        while custom_check != "Y" and custom_check != "N":
            custom_check = input("Would you like this to be a custom move? (Y/N) ").upper()
            if custom_check != "Y" and custom_check != "N":
                print("Please input either 'Y' (for yes) or 'N' (for no).")
        if custom_check == "Y":
            print()
            new_move_type = input("What type would you like this custom move to be? ").capitalize()
            while not(types.__contains__(new_move_type)):
                print("That is not a type.")
                new_move_type = input("What type would you like this custom move to be? ").capitalize()
            if gen == "1" or gen == "2" or (gen == "3" and new_move_type != "Shadow"):
                final_move = move_num_str+" = "+new_move+" "+move_num_str+"type = "+new_move_type
                new_move_cat = input("What category would you like this custom move to be? (Physical, Special or Status) ").capitalize()
                while not(categories.__contains__(new_move_cat)):
                    print("That is not a category.")
                    new_move_cat = input("What category would you like this custom move to be? (Physical, Special or Status) ").capitalize()
                if new_move_cat != "Status":
                    match new_move_type:
                        case "Normal" | "Fighting" | "Flying" | "Poison" | "Ground" | "Rock" | "Bug" | "Ghost" | "Steel" | "???": new_move_cat = "Physical"
                        case _: new_move_cat = "Special"
            else:
                new_move_cat = input("What category would you like this custom move to be? (Physical, Special or Status) ").capitalize()
                while not(categories.__contains__(new_move_cat)):
                    print("That is not a category.")
                    new_move_cat = input("What category would you like this custom move to be? (Physical, Special or Status) ").capitalize()
                final_move = move_num_str+" = "+new_move+" "+move_num_str+"type = "+new_move_type+" "+move_num_str+"cat = "+new_move_cat
        else:
            new_move = input("What would you like the Pokémon's "+move_count+" move to be? ").title()
    if final_move == "":
        if gen == "1" or gen == "2" or gen == "3" or gen == "4":
            match new_move:
                case "Ancient Power":
                    new_move = "AncientPower"
                case "Bubble Beam":
                    new_move = "BubbleBeam"
                case "Double Slap":
                    new_move = "DoubleSlap"
                case "Dragon Breath":
                    new_move = "DragonBreath"
                case "Dynamic Punch":
                    new_move = "DynamicPunch"
                case "£xtreme Speed":
                    new_move = "ExtremeSpeed"
                case "Feint Attack":
                    new_move = "Faint Attack"
                case "Feather Dance":
                    new_move = "FeatherDance"
                case "Grass Whistle":
                    new_move = "GrassWhistle"
                case "High Jump Kick":
                    new_move = "Hi Jump Kick"
                case "Poison Powder":
                    new_move = "PoisonPowder"
                case "Sand Attack":
                    new_move = "Sand-Attack"
                case "Self-Destruct":
                    new_move = "Selfdestruct"
                case "Smelling Salts":
                    new_move = "SmellingSalt"
                case "Smokescreen":
                    new_move = "SmokeScreen"
                case "Soft-Boiled":
                    new_move = "Softboiled"
                case "Solar Beam":
                    new_move = "SolarBeam"
                case "Sonic Boom":
                    new_move = "SonicBoom"
                case "Thunder Punch":
                    new_move = "ThunderPunch"
                case "Thunder Shock":
                    new_move = "ThunderShock"
                case "Vice Grip", "Vise Grip":
                    new_move = "ViceGrip"
        else:
            match new_move:
                case "AncientPower":
                    new_move = "Ancient Power"
                case "BubbleBeam":
                    new_move = "Bubble Beam"
                case "DoubleSlap":
                    new_move = "Double Slap"
                case "DragonBreath":
                    new_move = "Dragon Breath"
                case "DynamicPunch":
                    new_move = "Dynamic Punch"
                case "£xtremeSpeed":
                    new_move = "Extreme Speed"
                case "Faint Attack":
                    new_move = "Feint Attack"
                case "FeatherDance":
                    new_move = "Feather Dance"
                case "GrassWhistle":
                    new_move = "Grass Whistle"
                case "Hi Jump Kick":
                    new_move = "High Jump Kick"
                case "PoisonPowder":
                    new_move = "Poison Powder"
                case "Sand-Attack":
                    new_move = "Sand Attack"
                case "Selfdestruct":
                    new_move = "Self-Destruct"
                case "SmellingSalt":
                    new_move = "Smelling Salts"
                case "SmokeScreen":
                    new_move = "Smokescreen"
                case "Softboiled":
                    new_move = "Soft-Boiled"
                case "SolarBeam":
                    new_move = "Solar Beam"
                case "SonicBoom":
                    new_move = "Sonic Boom"
                case "ThunderPunch":
                    new_move = "Thunder Punch"
                case "ThunderShock":
                    new_move = "Thunder Shock"
                case "ViceGrip", "Vice Grip", "Vise Grip":
                    if gen == "5" or gen == "6" or gen == "7":
                        new_move = "Vice Grip"
                    else:
                        new_move = "Vise Grip"
        match new_move:
            case "Bite":
                if gen == "1":
                    new_move_type = "Normal"
                else:
                    new_move_type = "Dark"
            case "Charm", "Moonlight", "Sweet Kiss":
                if gen == "1" or gen == "2" or gen == "3" or gen == "4" or gen == "5":
                    new_move_type = "Normal"
                else:
                    new_move_type = "Fairy"
            case "Curse":
                if gen == "1" or gen == "2" or gen == "3" or gen == "4":
                    new_move_type = "???"
                else:
                    new_move_type = "Ghost"
            case "Gust":
                if gen == "1":
                    new_move_type = "Normal"
                else:
                    new_move_type = "Flying"
            case "Karate Chop":
                if gen == "1":
                    new_move_type = "Normal"
                else:
                    new_move_type = "Fighting"
            case "Sand-Attack":
                if gen == "1":
                    new_move_type = "Normal"
                else:
                    new_move_type = "Ground"
            case "Conversion2","Conversion 2":
                if gen == "1":
                    new_move = "Conversion2"
                elif gen != "2":
                    new_move = "Conversion 2"
                else:
                    is_stadium_2 = ""
                    while is_stadium_2 != "Y" and is_stadium_2 != "N":
                        is_stadium_2 = input("Is this battle taking place in Pokémon Stadium 2? (Y/N)")
                        if is_stadium_2 != "Y" and is_stadium_2 != "N":
                            print("Please input either 'Y' (for yes) or 'N' (for no).")
                    if is_stadium_2 == "Y":
                        new_move = "Conversion 2"
                    else:
                        new_move = "Conversion2"
        print()
        match new_move:
            case "Hidden Power" | "Ivy Cudgel" | "Judgement" | "Multi-Attack" | "Natural Gift" | "Raging Bull" | "Revelation Dance" | "Techno Blast":
                new_move_type = input("What type would you like this move to be? ").capitalize()
                while not(types.__contains__(new_move_type)):
                    print("That is not a type.")
                    new_move_type = input("What type would you like this move to be? ").capitalize()
            case _:
                new_move_type = move_info.get(new_move)[0]
        new_move_cat = move_info.get(new_move)[1]
        if new_move_type == "Shadow":
            new_move_cat = input("What category would you like this move to be? (Physical, Special or Status) ").capitalize()
            while not(categories.__contains__(new_move_cat)):
                print("That is not a category.")
                new_move_cat = input("What category would you like this move to be? (Physical, Special or Status) ").capitalize()
            final_move = move_num_str+" = "+new_move+" "+move_num_str+"type = "+new_move_type+" "+move_num_str+"cat = "+new_move_cat
        elif gen != "1" and gen != "2" and gen != "3":
            final_move = move_num_str+" = "+new_move+" "+move_num_str+"type = "+new_move_type+" "+move_num_str+"cat = "+new_move_cat
        else:
            final_move = move_num_str+" = "+new_move+" "+move_num_str+"type = "+new_move_type
    if gen == "7":
        final_move += get_z_move(pokemon, new_move, new_move_type, z_type, move_num_str)
    elif gen == "8":
        final_move += get_d_move(pokemon, new_move_type, new_move_cat, move_num_str)
    elif gen == "LA":
        is_master = ""
        while is_master != "Y" and is_master != "N":
            is_master = input("Has the Pokémon mastered this move? (Y/N)")
            if is_master != "Y" and is_master != "N":
                print("Please input either 'Y' (for yes) or 'N' (for no).")
        if is_master == "Y":
            final_move += " | move"+move_num_str+"master: yes"
    elif gen == "ZA":
        is_master = ""
        while is_master != "Y" and is_master != "N":
            is_master = input("Is this a Plus Move? (Y/N)")
            if is_master != "Y" and is_master != "N":
                print("Please input either 'Y' (for yes) or 'N' (for no).")
        if is_master == "Y":
            final_move += " | move"+move_num_str+"master: yes"
    return final_move