from natdexnumbers import nat_dex
from pokemontypes import pokemon_types
from movecreator import create_move
from limitedgenders import gender_unknown, all_male, all_female
from itemlist import mega_stone_list, tm_list, gen_4_cannot_hold_list, held_item_list, tm_list_gen_9

def create_pokemon(game):
    #Finding internal_game and gen
    match game:
        case "RGB":
            max_dex = 151
            internal_game = "Blue"
            gen = "1"
        case "Y" | "RGBY":
            max_dex = 151
            internal_game = "Yellow"
            gen = "1"
        case "G" | "S" | "C" | "GS" | "GSC":
            max_dex = 251
            internal_game = "Crystal"
            gen = "2"
        case "Ru" | "Sa" | "RS":
            max_dex = 386
            internal_game = "Ruby"
            gen = "3"
        case "E" | "RSE":
            max_dex = 386
            internal_game = "Emerald"
            gen = "3"
        case "FR" | "LG" | "FRLG":
            max_dex = 386
            internal_game = "FireRed"
            gen = "3"
        case "D" | "P" | "DP":
            max_dex = 493
            internal_game = "Diamond"
            gen = "4"
        case "Pt" | "DPPt":
            max_dex = 493
            internal_game = "Platinum"
            gen = "4"
        case "HG" | "SS" | "HGSS":
            max_dex = 493
            internal_game = "HeartGold"
            gen = "4"
        case "Bl" | "BW":
            max_dex = 649
            internal_game = "Black"
            gen = "5"
        case "W":
            max_dex = 649
            internal_game = "White"
            gen = "5"
        case "B2" | "B2W2":
            max_dex = 649
            internal_game = "Black 2"
            gen = "5"
        case "W2":
            max_dex = 649
            internal_game = "White 2"
            gen = "5"
        case "X" | "Y" | "XY" | "OR" | "AS" | "ORAS":
            max_dex = 721
            internal_game = ""
            gen = "6"
        case "S" | "M" | "SM" | "SMUSUM" | "SUS" | "MUM":
            max_dex = 802
            internal_game = "SM"
            gen = "7"
        case "US" | "UM" | "USUM":
            max_dex = 807
            internal_game = "USUM"
            gen = "7"
        case "LGP" | "LGE" | "PE" | "LGPE":
            max_dex = 151
            internal_game = ""
            gen = "7/LG"
        case "Sw" | "Sh" | "SwSh":
            max_dex = 898
            internal_game = "SwSh"
            gen = "8"
        case "BD" | "SP" | "BDSP":
            max_dex = 493
            internal_game = ""
            gen = "8"
        case "LA":
            max_dex = 905
            internal_game = ""
            gen = "7/LG"
        case "Sc" | "V" | "SV":
            max_dex = 1025
            internal_game = "SV"
            gen = "9"
    
    #Start of Pokémon info
    data = "|{{Pokémon/"+str(gen)+"\n"
    data += "|game="+internal_game+"\n"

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
        if too_large and (nat_dex.get(species) == 808 or nat_dex.get(species) == 809) and gen == "7/LG":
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
            if too_large and (nat_dex.get(species) == 808 or nat_dex.get(species) == 809) and gen == "7/LG":
                too_large = False
        else:
            too_large = False
    data += "|ndex="+str(nat_dex.get(species))+"\n"
    data += "|pokemon="+species+"\n"
    print()

    #Mega Stone (Let's Go)
    if game == "LGP" or game == "LGE" or game == "PE" or game == "LGPE":
        has_held_item = ""
        while has_held_item != "Y" and has_held_item != "N":
            has_held_item = input("Would you like this Pokémon to use a mega stone? (Y/N) ").upper()
            if has_held_item != "Y" and has_held_item != "N":
                print("Please input either 'Y' (for yes) or 'N' (for no).")
        if has_held_item == "Y":
            mega_stone = ""
            while not(mega_stone_list.__contains__(mega_stone)):
                mega_stone = input("Which mega stone would you like this Pokémon to use? Input an empty string to cancel. ")
                if mega_stone == "":
                    has_held_item = False
                    break
                if not(mega_stone_list.__contains__(mega_stone)):
                    print("That is not a mega stone!")
            if has_held_item == "Y":
                data += "|megastone="+mega_stone+"\n"
        print()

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
                    data += "|gender=male\n"
            elif species == "Ursaluna" and int(gen) >= 9:
                is_special_form = ""
                while is_special_form != "Y" and is_special_form != "N":
                    is_special_form = input("Is this Ursaluna in its Blood Moon form? (Y/N) ").upper()
                    if is_special_form != "Y" and is_special_form != "N":
                        print("Please input either 'Y' (for yes) or 'N' (for no).")
                if is_special_form == "Y":
                    data += "|gender=male\n"
                    print("Note: Under normal circumstances, this Pokémon can only have the ability Mind's Eye.")
            elif species == "Pikachu" and int(gen) >= 6:
                is_special_form = ""
                while is_special_form != "Y" and is_special_form != "N":
                    is_special_form = input("Is this a Cosplay Pikachu? (Y/N) ").upper()
                    if is_special_form != "Y" and is_special_form != "N":
                        print("Please input either 'Y' (for yes) or 'N' (for no).")
                if is_special_form == "Y":
                    data += "|gender=female\n"
                elif int(gen) >= 7:
                    is_special_form = ""
                    while is_special_form != "Y" and is_special_form != "N":
                        is_special_form = input("Is this Pikachu wearing a cap? (Y/N) ").upper()
                        if is_special_form != "Y" and is_special_form != "N":
                            print("Please input either 'Y' (for yes) or 'N' (for no).")
                    if is_special_form == "Y":
                        data += "|gender=male\n"
            elif species == "Pichu" and internal_game == "HeartGold":
                is_special_form = ""
                while is_special_form != "Y" and is_special_form != "N":
                    is_special_form = input("Is this a Spiky-Eared Pichu? (Y/N) ").upper()
                    if is_special_form != "Y" and is_special_form != "N":
                        print("Please input either 'Y' (for yes) or 'N' (for no).")
                if is_special_form == "Y":
                    data += "|gender=female\n"
                    print("Note: Under normal circumstances, this Pokémon can only have the ability Static.")
            elif species == "Terapagos":
                is_special_form = ""
                while is_special_form != "Y" and is_special_form != "N":
                    is_special_form = input("Was this Terapagos obtained by a player? (Y/N) ").upper()
                    if is_special_form != "Y" and is_special_form != "N":
                        print("Please input either 'Y' (for yes) or 'N' (for no).")
                if is_special_form == "Y":
                    data += "|gender=male\n"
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
                            if gender != "male" and gender != "female":
                                print("Please input either 'male' or 'female'.")
                    data += "|gender="+gender+"\n"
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
                    if gender != "male" and gender != "female":
                        print("Please input either 'male' or 'female'.")
            data += "|gender="+gender+"\n"
        print()
    
    #Level
    level = input("What level is the Pokémon would you like to add? ")
    if level.isdigit():
        out_of_range = int(level) < 1 or int(level) > 100
    while (not level.isdigit()) or out_of_range:
        if out_of_range:
            print("You have input a level outside of the allowed range. A Pokémon's level must be between 1 and 100, inclusive.")
        else:
            print("You have not input an integer.")
        level = input("What level is the Pokémon would you like to add? ")
        if level.isdigit():
            out_of_range = int(level) < 1 or int(level) > 100
    data += "|level="+level+"\n"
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
    data += "|type1="+type1+"\n"
    if type2 != "":
        data += "|type2="+type2+"\n"
    
    #Ability
    if gen.isdigit():
        if int(gen) >= 3:
            ability = input("What ability would you like this Pokémon to have? ")
            data += "|ability="+ability+"\n"
            print()

    #Held Item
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
                    if not(held_item_list.__contains__(held_item) or (int(gen) == 4 and (gen_4_cannot_hold_list.__contains__(held_item)) or (held_item == "Griseous Orb" and not(species == "Giratina")))):
                        print("That is not a holdable item!")
                if has_held_item == "Y":
                    data += "|held="+held_item+"\n"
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
        data += create_move(gen, 1)+"}}\n"
    else:
        data += create_move(gen, 1)+"\n"
        if (move_count == 2):
            data += create_move(gen, 2)+"}}\n"
        else:
            data += create_move(gen, 2)+"\n"
            if move_count == 3:
                data += create_move(gen, 3)+"}}\n"
            else:
                data += create_move(gen, 3)+"\n"
                data += create_move(gen, 4)+"}}\n"
    return data