from natdexnumbers import nat_dex
from pokemontypes import pokemon_types
from movecreator import create_move
from limitedgenders import gender_unknown, all_male, all_female
from itemlist import mega_stone_list, tm_list, gen_4_cannot_hold_list, held_item_list, tm_list_gen_9, z_move_list, special_z_move_list
from typelist import types

def create_pokemon(game):
    #Finding internal_game and gen
    match game:
        case "RG" | "RGB" | "RGBY" | "Y" | "RB" | "RBY" | "Stadium":
            max_dex = 151
            gen = "1"
        case "GS" | "GSC" | "C" | "Stadium2":
            max_dex = 251
            gen = "2"
        case "Ru" | "Sa" | "RS" | "RuSa" | "RSE" | "RE" | "SE" | "E" | "FL" | "FRLG" | "Colo" | "XD":
            max_dex = 386
            gen = "3"
        case "DP" | "DPP" | "DPPt" | "Pt" | "HS" | "HGSS" | "PtHGSS" | "PBR":
            max_dex = 493
            gen = "4"
        case "Bl" | "BW" | "W" | "B2" | "W2" | "B2W2" | "BWB2W2":
            max_dex = 649
            gen = "5"
        case "X" | "Y" | "XY" | "OR" | "AS" | "ORAS" | "XYORAS":
            max_dex = 721
            gen = "6"
        case "Su" | "M" | "SM" | "SMUSUM" | "SUS" | "MUM":
            max_dex = 802
            gen = "7"
        case "US" | "UM" | "USUM":
            max_dex = 807
            gen = "7"
        case "LGP" | "LGE" | "PE" | "LGPE":
            max_dex = 151
            gen = "LG"
        case "Sw" | "Sh" | "SwSh":
            max_dex = 898
            gen = "8"
        case "BD" | "SP" | "BDSP":
            max_dex = 493
            gen = "8"
        case "LA":
            max_dex = 905
            gen = "LA"
        case "Sc" | "V" | "SV":
            max_dex = 1025
            gen = "9"
        case "ZA":
            max_dex = 1025
            gen = "ZA"
        case "Champs":
            max_dex = 1025
            gen = "9"
    
    #Start of Pokémon info
    data = "{{Pokémon"+"\n"
    data += "| gen = "+gen+"\n"

    #Shadow
    if game == "Colo" or game == "XD":
        is_shadow = ""
        while is_shadow != "Y" and is_shadow != "N":
            is_shadow = input("Is this Pokémon a Shadow Pokémon? (Y/N) ").upper()
            if is_shadow != "Y" and is_shadow != "N":
                print("Please input either 'Y' (for yes) or 'N' (for no).")
        if is_shadow == "Y":
            data += "| shadow = yes"

    #Species
    species = input("What species of Pokémon would you like to add? ")
    if species == "NidoranM" or species == "Nidoran-M":
        species = "Nidoran♂"
    if species == "NidoranF" or species == "Nidoran-F":
        species = "Nidoran♀"
    if species == "Flabebe":
        species = "Flabébé"
    if nat_dex.__contains__(species):
        too_large = (nat_dex.get(species) > max_dex)
        if too_large and (nat_dex.get(species) == 808 or nat_dex.get(species) == 809) and gen == "LG":
            too_large = False
    else:
        too_large = False
    while not(nat_dex.__contains__(species) or too_large):
        if too_large:
            print("That Pokémon is not in the game you have specified.")
        else:
            print("That is not a Pokémon.")
        species = input("What species of Pokémon would you like to add? ")
        if species == "NidoranM" or species == "Nidoran-M":
            species = "Nidoran♂"
        if species == "NidoranF" or species == "Nidoran-F":
            species = "Nidoran♀"
        if nat_dex.__contains__(species):
            too_large = (nat_dex.get(species) > max_dex)
            if too_large and (nat_dex.get(species) == 808 or nat_dex.get(species) == 809) and gen == "LG":
                too_large = False
        else:
            too_large = False
    data += "| ndex = "+str(nat_dex.get(species))+"\n"
    data += "| pokemon = "+species+"\n"
    print()

    #Form
    if gen != "1":
        has_form = ""
        while has_form != "Y" and has_form != "N":
            has_form = input("Would you like this Pokémon to be an alternate form? (Y/N) ").upper()
            if has_form != "Y" and has_form != "N":
                print("Please input either 'Y' (for yes) or 'N' (for no).")
        if has_form == "Y":
            form = input("Please input the form you would you like this Pokémon to be (e.g. Alola, Bloodmoon, Hearthflame Mask, etc.): ")
            if has_form == "Y":
                data += "| form = -"+form+"\n"
        print()

    #Nickname
    has_nickname = ""
    while has_nickname != "Y" and has_nickname != "N":
        has_nickname = input("Would you like this Pokémon to be a nickname? (Y/N) ").upper()
        if has_nickname != "Y" and has_nickname != "N":
            print("Please input either 'Y' (for yes) or 'N' (for no).")
    if has_nickname == "Y":
        nickname = input("Please input the nickname you would you like this Pokémon to have: ")
        if has_nickname == "Y":
            data += "| nickname = "+nickname+"\n"
    print()
    
    #TODO: Add compatability for Pokéstar Studios opponents

    #Special Icons
    ignore = False
    if gen.isdigit():
        if (int(gen) < 6):
            ignore = True
    if not ignore:
        icon_list = ["alpha", "max", "mega", "tera", "z-power"]
        has_icon = ""
        while has_icon != "Y" and has_icon != "N":
            has_icon = input("Does this Pokémon fall under the following: Alpha, Dyna/Gigantamax, Mega, Tera, Z-Powered? (Y/N) ").upper()
            if has_icon != "Y" and has_icon != "N":
                print("Please input either 'Y' (for yes) or 'N' (for no).")
        if has_icon == "Y":
            icon = ""
            while not(icon_list.__contains__(mega_stone)):
                icon = input("Which icon would you like this Pokémon to be displayed with? Input an empty string to cancel. ").lower()
                if icon == "":
                    has_icon = False
                    break
                if not(icon_list.__contains__(icon)):
                    print("That is not a valid icon! The options are:")
                    for i in icon_list:
                        print(i)
            if has_icon == "Y":
                data += "| icon = "+icon+"\n"
        print()

    #Shiny
    if gen != "1":
        is_shiny = ""
        while is_shiny != "Y" and is_shiny != "N":
            is_shiny = input("Is this Pokémon shiny? (Y/N) ").upper()
            if is_shiny != "Y" and is_shiny != "N":
                print("Please input either 'Y' (for yes) or 'N' (for no).")
        if is_shiny == "Y":
            data += "| shiny = yes"
    
    #Gender
    if gen != "1":
        if gen.isdigit():
            if species == "Greninja" and int(gen) >= 7:
                is_special_form = ""
                while is_special_form != "Y" and is_special_form != "N":
                    is_special_form = input("Is this Greninja's ability Battle Bond? (Y/N) ").upper()
                    if is_special_form != "Y" and is_special_form != "N":
                        print("Please input either 'Y' (for yes) or 'N' (for no).")
                if is_special_form == "Y":
                    data += "| gender = male\n"
            elif species == "Ursaluna" and int(gen) >= 9:
                is_special_form = ""
                while is_special_form != "Y" and is_special_form != "N":
                    is_special_form = input("Is this Ursaluna in its Blood Moon form? (Y/N) ").upper()
                    if is_special_form != "Y" and is_special_form != "N":
                        print("Please input either 'Y' (for yes) or 'N' (for no).")
                if is_special_form == "Y":
                    data += "| gender = male\n"
                    print("Note: Under normal circumstances, this Pokémon can only have the ability Mind's Eye.")
            elif species == "Pikachu" and int(gen) >= 6:
                is_special_form = ""
                while is_special_form != "Y" and is_special_form != "N":
                    is_special_form = input("Is this a Cosplay Pikachu? (Y/N) ").upper()
                    if is_special_form != "Y" and is_special_form != "N":
                        print("Please input either 'Y' (for yes) or 'N' (for no).")
                if is_special_form == "Y":
                    data += "| gender = female\n"
                elif int(gen) >= 7:
                    is_special_form = ""
                    while is_special_form != "Y" and is_special_form != "N":
                        is_special_form = input("Is this Pikachu wearing a cap? (Y/N) ").upper()
                        if is_special_form != "Y" and is_special_form != "N":
                            print("Please input either 'Y' (for yes) or 'N' (for no).")
                    if is_special_form == "Y":
                        data += "| gender = male\n"
            elif species == "Pichu" and (game == "HG" or game == "SS" or game == "HGSS"):
                is_special_form = ""
                while is_special_form != "Y" and is_special_form != "N":
                    is_special_form = input("Is this a Spiky-Eared Pichu? (Y/N) ").upper()
                    if is_special_form != "Y" and is_special_form != "N":
                        print("Please input either 'Y' (for yes) or 'N' (for no).")
                if is_special_form == "Y":
                    data += "| gender = female\n"
                    print("Note: Under normal circumstances, this Pokémon can only have the ability Static.")
            elif species == "Terapagos":
                is_special_form = ""
                while is_special_form != "Y" and is_special_form != "N":
                    is_special_form = input("Was this Terapagos obtained by a player? (Y/N) ").upper()
                    if is_special_form != "Y" and is_special_form != "N":
                        print("Please input either 'Y' (for yes) or 'N' (for no).")
                if is_special_form == "Y":
                    data += "| gender = male\n"
            else:
                if gender_unknown.__contains__(species):
                    gender = ""
                else:
                    if all_male.__contains__(species):
                        gender = "male"
                    elif all_female.__contains__(species):
                        gender = "female"
                    else:
                        gender = ""
                        while gender != "male" and gender != "female":
                            gender = input("What gender is this Pokémon? ").lower()
                            if gender == "m":
                                gender = "male"
                            elif gender == "f":
                                gender = "female"
                            if gender != "male" and gender != "female" and gender != "none" and gender != "both":
                                print("Please input either 'male', 'female', 'none' or 'both'.")
                    data += "| gender = "+gender+"\n"
        else:
            if all_male.__contains__(species):
                gender = "male"
            elif all_female.__contains__(species):
                gender = "female"
            else:
                gender = ""
                while gender != "male" and gender != "female":
                    gender = input("What gender is this Pokémon? (Male, Female, Both or None) ").lower()
                    if gender == "m":
                        gender = "male"
                    elif gender == "f":
                        gender = "female"
                    if gender != "male" and gender != "female" and gender != "none" and gender != "both":
                        print("Please input either 'male', 'female', 'none' or 'both'.")
            data += "| gender = "+gender+"\n"
        print()
    
    #Level
    level = input("What level is the Pokémon would you like to add? ")
    if level.isdigit():
        if gen == "ZA":
            out_of_range = int(level) < 1 or int(level) > 200
        else:
            out_of_range = int(level) < 1 or int(level) > 100
    while (not level.isdigit()) or out_of_range:
        if out_of_range and gen == "ZA":
            print("You have input a level outside of the allowed range. A Pokémon's level must be between 1 and 100 (or 200, in Hyperspace Lumiose), inclusive.")
        elif out_of_range:
            print("You have input a level outside of the allowed range. A Pokémon's level must be between 1 and 100, inclusive.")
        else:
            print("You have not input an integer.")
        level = input("What level is the Pokémon would you like to add? ")
        if level.isdigit():
            if gen == "ZA":
                out_of_range = int(level) < 1 or int(level) > 200
            else:
                out_of_range = int(level) < 1 or int(level) > 100
    data += "| level = "+level+"\n"
    print()

    #Type
    type1 = ""
    type2 = ""
    if isinstance(pokemon_types.get(species), dict):
        print("This Pokémon has multiple forms of different types!")
        print("These forms are:")
        for key in pokemon_types.get(species):
            print(key)
        form = ""
        while not(form in pokemon_types.get(species)):
            form = input("Which form would you like to add? ")
            if not(form in pokemon_types.get(species)):
                print("That is not a valid form! The valid forms are:")
                for key in pokemon_types.get(species):
                    print(key)
        type1 = list(pokemon_types.get(species).get(form))[0]
        if len(pokemon_types.get(species).get(form)) == 2:
            type2 = list(pokemon_types.get(species).get(form))[1]
        print()
    else:
        type1 = list(pokemon_types.get(species))[0]
        if len(pokemon_types.get(species)) == 2:
            type2 = list(pokemon_types.get(species))[1]
    data += "| type1 = "+type1+"\n"
    if type2 != "":
        data += "| type2 = "+type2+"\n"

    #Ability
    if gen.isdigit():
        if int(gen) >= 3:
            ability = input("What ability would you like this Pokémon to have? ")
            data += "| ability = "+ability+"\n"
            print()

    #Held Item
    z_type = ""
    if gen.isdigit():
        if int(gen) >= 2:
            has_held_item = ""
            while has_held_item != "Y" and has_held_item != "N":
                has_held_item = input("Would you like this Pokémon to hold an item? (Y/N) ").upper()
                if has_held_item != "Y" and has_held_item != "N":
                    print("Please input either 'Y' (for yes) or 'N' (for no).")
            if has_held_item == "Y":
                held_item = ""
                while not(held_item_list.__contains__(held_item)):
                    held_item = input("Which item would you like this Pokémon to hold? Input an empty string to cancel. ")
                    if held_item == "":
                        has_held_item = "N"
                        break
                    if int(gen) < 5 and tm_list.__contains__(held_item):
                        break
                    if int(gen) == 9 and tm_list_gen_9.__contains__(held_item):
                        break
                    if not(held_item_list.__contains__(held_item) or (gen == "4" and (gen_4_cannot_hold_list.__contains__(held_item)) or (held_item == "Griseous Orb" and not(species == "Giratina")))):
                        print("That is not a holdable item!")
                if has_held_item == "Y":
                    data += "| held = "+held_item+"\n"
                    if z_move_list.__contains__(held_item):
                        z_type = z_move_list.get(held_item)
                    if special_z_move_list.__contains__(held_item):
                        z_type = "Special"
                    match held_item:
                        case "Charizardite X":
                            data += "| megatype1 = Fire\n"
                            data += "| megatype2 = Dragon\n"
                        case "Pinsirite":
                            data += "| megatype1 = Bug\n"
                            data += "| megatype2 = Flying\n"
                        case "Gyaradosite":
                            data += "| megatype1 = Water\n"
                            data += "| megatype2 = Dark\n"
                        case "Ampharosite":
                            data += "| megatype1 = Electric\n"
                            data += "| megatype2 = Dragon\n"
                        case "Mewtwonite X":
                            data += "| megatype1 = Psychic\n"
                            data += "| megatype2 = Fighting\n"
                        case "Aggronite":
                            data += "| megatype1 = Steel\n"
                        case "Sceptilite":
                            data += "| megatype1 = Grass\n"
                            data += "| megatype2 = Dragon\n"
                        case "Altarianite":
                            data += "| megatype1 = Dragon\n"
                            data += "| megatype2 = Fairy\n"
                        case "Lopunnite":
                            data += "| megatype1 = Normal\n"
                            data += "| megatype2 = Fighting\n"
                        case "Audinite":
                            data += "| megatype1 = Normal\n"
                            data += "| megatype2 = Fairy\n"
                        case "Clefablite":
                            data += "| megatype1 = Fairy\n"
                            data += "| megatype2 = Flying\n"
                        case "Meganiumite":
                            data += "| megatype1 = Grass\n"
                            data += "| megatype2 = Fairy\n"
                        case "Feraligite":
                            data += "| megatype1 = Water\n"
                            data += "| megatype2 = Dragon\n"
                        case "Barbaracite":
                            data += "| megatype1 = Rock\n"
                            data += "| megatype2 = Fighting\n"
                        case "Chimechite":
                            data += "| megatype1 = Psychic\n"
                            data += "| megatype2 = Steel\n"
                        case "Absolite Z":
                            data += "| megatype1 = Dark\n"
                            data += "| megatype2 = Ghost\n"
                        case "Staraptite":
                            data += "| megatype1 = Fighting\n"
                            data += "| megatype2 = Flying\n"
                        case "Garchompite Z":
                            data += "| megatype1 = Dragon\n"
                        case "Golisopite":
                            data += "| megatype1 = Bug\n"
                            data += "| megatype2 = Steel\n"
            print()

    #Mega Stone (Let's Go)
    if (game == "LGP" or game == "LGE" or game == "PE" or game == "LGPE") and icon == "mega":
        mega_stone = ""
        while not(mega_stone_list.__contains__(mega_stone)):
            mega_stone = input("Which mega stone would you like this Pokémon to use? Input an empty string to cancel. ")
            if mega_stone == "":
                has_held_item = False
                break
            if not(mega_stone_list.__contains__(mega_stone)):
                print("That is not a mega stone!")
        if has_held_item == "Y":
            data += "| megastone = "+mega_stone+"\n"
            match mega_stone:
                case "Charizardite X":
                    data += "| megatype1 = Fire\n"
                    data += "| megatype2 = Dragon\n"
                case "Pinsirite":
                    data += "| megatype1 = Bug\n"
                    data += "| megatype2 = Flying\n"
                case "Gyaradosite":
                    data += "| megatype1 = Water\n"
                    data += "| megatype2 = Dark\n"
                case "Ampharosite":
                    data += "| megatype1 = Electric\n"
                    data += "| megatype2 = Dragon\n"
                case "Mewtwonite X":
                    data += "| megatype1 = Psychic\n"
                    data += "| megatype2 = Fighting\n"
        print()
    
    #Tera Type
    if gen == "9" and icon == "tera":
        tera_type = input("What Tera Type would you like this Pokémon to have? ").capitalize()
        while not(types.__contains__(tera_type)):
            print("That is not a type.")
            tera_type = input("What type would you like this move to be? ").capitalize()
        data += "| tera = "+tera_type+"\n"

    #Effort Levels
    if gen == "LA":
        has_el = ""
        while has_el != "Y" and has_el != "N":
            has_el = input("Does this Pokémon have any Effort Levels? (Y/N)")
            if has_el != "Y" and has_el != "N":
                print("Please input either 'Y' (for yes) or 'N' (for no).")
        if has_el == "Y":
            el = input("What is the Pokémon's HP effort level? ")
            if el.isdigit():
                out_of_range = int(el) < 0 or int(el) > 10
            while (not el.isdigit()) or out_of_range:
                if out_of_range:
                    print("You have input an effort level outside of the allowed range. A Pokémon's effort levels must be between 0 and 10, inclusive.")
                else:
                    print("You have not input an integer.")
                el = input("What level is the Pokémon would you like to add? ")
                if el.isdigit():
                    out_of_range = int(el) < 1 or int(el) > 100
            data += "| el-hp = "+el+"\n"
            print()
            el = input("What is the Pokémon's Attack effort level? ")
            if el.isdigit():
                out_of_range = int(el) < 0 or int(el) > 10
            while (not el.isdigit()) or out_of_range:
                if out_of_range:
                    print("You have input an effort level outside of the allowed range. A Pokémon's effort levels must be between 0 and 10, inclusive.")
                else:
                    print("You have not input an integer.")
                el = input("What level is the Pokémon would you like to add? ")
                if el.isdigit():
                    out_of_range = int(el) < 1 or int(el) > 100
            data += "| el-attack = "+el+"\n"
            print()
            el = input("What is the Pokémon's Defense effort level? ")
            if el.isdigit():
                out_of_range = int(el) < 0 or int(el) > 10
            while (not el.isdigit()) or out_of_range:
                if out_of_range:
                    print("You have input an effort level outside of the allowed range. A Pokémon's effort levels must be between 0 and 10, inclusive.")
                else:
                    print("You have not input an integer.")
                el = input("What level is the Pokémon would you like to add? ")
                if el.isdigit():
                    out_of_range = int(el) < 1 or int(el) > 100
            data += "| el-defense = "+el+"\n"
            print()
            el = input("What is the Pokémon's Speed effort level? ")
            if el.isdigit():
                out_of_range = int(el) < 0 or int(el) > 10
            while (not el.isdigit()) or out_of_range:
                if out_of_range:
                    print("You have input an effort level outside of the allowed range. A Pokémon's effort levels must be between 0 and 10, inclusive.")
                else:
                    print("You have not input an integer.")
                el = input("What level is the Pokémon would you like to add? ")
                if el.isdigit():
                    out_of_range = int(el) < 1 or int(el) > 100
            data += "| el-speed = "+el+"\n"
            print()
            el = input("What is the Pokémon's Special Attack effort level? ")
            if el.isdigit():
                out_of_range = int(el) < 0 or int(el) > 10
            while (not el.isdigit()) or out_of_range:
                if out_of_range:
                    print("You have input an effort level outside of the allowed range. A Pokémon's effort levels must be between 0 and 10, inclusive.")
                else:
                    print("You have not input an integer.")
                el = input("What level is the Pokémon would you like to add? ")
                if el.isdigit():
                    out_of_range = int(el) < 1 or int(el) > 100
            data += "| el-spatk = "+el+"\n"
            print()
            el = input("What is the Pokémon's Special Defense effort level? ")
            if el.isdigit():
                out_of_range = int(el) < 0 or int(el) > 10
            while (not el.isdigit()) or out_of_range:
                if out_of_range:
                    print("You have input an effort level outside of the allowed range. A Pokémon's effort levels must be between 0 and 10, inclusive.")
                else:
                    print("You have not input an integer.")
                el = input("What level is the Pokémon would you like to add? ")
                if el.isdigit():
                    out_of_range = int(el) < 1 or int(el) > 100
            data += "| el-spdef = "+el+"\n"
            print()

    #Moves and End of Pokémon Info
    valid_move_count = False
    while not valid_move_count:
        move_count = input("How many moves does this Pokémon have? ")
        if move_count.isdigit():
            move_count = int(move_count)
            if move_count <= 0:
                print("That is too few moves! A Pokémon must have between 1 and 4 moves, inclusive.")
            elif move_count >= 5:
                print("That is too many moves! A Pokémon must have between 1 and 4 moves, inclusive.")
            else:
                valid_move_count = True
        else:
            print("You have not input an integer.")
    print()
    if (move_count == 1):
        data += create_move(gen, 1, z_type, species)+"}}\n"
    else:
        data += create_move(gen, 1, z_type, species)+"\n"
        if (move_count == 2):
            data += create_move(gen, 2, z_type, species)+"}}\n"
        else:
            data += create_move(gen, 2, z_type, species)+"\n"
            if move_count == 3:
                data += create_move(gen, 3, z_type, species)+"}}\n"
            else:
                data += create_move(gen, 3, z_type, species)+"\n"
                data += create_move(gen, 4, z_type, species)+"}}\n"
    return data