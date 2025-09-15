from games import valid_games
from colours import colour_options as valid_schemes
from pokemoncreator import create_pokemon

def create_trainer():
    #Get Game
    game = ""
    while not(valid_games.__contains__(game)):
        game = input("What game is this trainer in? Input an empty string to see the options. ")
        if game == "":
            print("The list of games is as follows:")
            for option in valid_games:
                print(option)
        elif not(valid_games.__contains__(game)):
            print("This game isn't supported!")
    print()

    #Get Battle Type (Single or Tag)
    if game == "RGB" or game == "Y" or game == "RGBY" or game == "G" or game == "S" or game == "C" or game == "GS" or game == "GSC":
        battle_type = "Single"
    else:
        is_tag_battle = ""
        while is_tag_battle != "Y" and is_tag_battle != "N":
            is_tag_battle = input("Is this a Tag Battle? (Y/N) ").upper()
            if is_tag_battle != "Y" and is_tag_battle != "N":
                print("Please input either 'Y' (for yes) or 'N' (for no).")
        match is_tag_battle:
            case "Y": battle_type = "Tag"
            case "N": battle_type = "Single"
    data = "{{Party/"+battle_type+"\n"
    print()

    #Get Colour Scheme
    colour_scheme = ""
    while not(valid_schemes.__contains__(colour_scheme)):
        if battle_type == "Single":
            colour_scheme = input("What colour scheme do you want to use for this trainer? Input an empty string to see the options. ")
        else: #battle_type == "Tag"
            colour_scheme = input("What colour scheme do you want to use for this overall tag team? Input an empty string to see the options. ")
        if colour_scheme == "":
            print("The list of colour schemes is as follows:")
            for option in valid_schemes:
                print(option)
        elif not(valid_schemes.__contains__(colour_scheme)):
            print("This colour scheme isn't supported!")
    if colour_scheme.startswith("|"):
        data += "|color={{Locationcolor/med"+colour_scheme+"}}\n"
        data += "|bordercolor={{Locationcolor/dark"+colour_scheme+"}}\n"
        data += "|headcolor={{Locationcolor/light"+colour_scheme+"}}\n"
    elif colour_scheme != "Custom":
        data += "|color={{"+colour_scheme+" color}}\n"
        data += "|bordercolor={{"+colour_scheme+" color dark}}\n"
        data += "|headcolor={{"+colour_scheme+" color light}}\n"
    else:
        print()
        regular_colour = input("Please input a 6-character hex code, without the #, for the regular colour in your custom colour scheme: ")
        dark_colour = input("Please input a 6-character hex code, without the #, for the dark (border) colour in your custom colour scheme: ")
        light_colour = input("Please input a 6-character hex code, without the #, for the light (head) colour in your custom colour scheme: ")
        data += "|color="+regular_colour+"\n"
        data += "|bordercolor="+dark_colour+"\n"
        data += "|headcolor="+light_colour+"\n"
    print()

    #Get Tag Battle Colour Schemes
    if battle_type == "Tag":
        colour_scheme_1 = ""
        while not(valid_schemes.__contains__(colour_scheme_1)):
            colour_scheme_1 = input("What colour scheme do you want to use for the first trainer? Input an empty string to see the options. ")
            if colour_scheme_1 == "":
                print("The list of colour schemes is as follows:")
                for option in valid_schemes:
                    print(option)
            elif not(valid_schemes.__contains__(colour_scheme)):
                print("This colour scheme isn't supported!")
        if colour_scheme_1.startswith("|"):
            data += "|color1={{Locationcolor/med"+colour_scheme_1+"}}\n"
            data += "|bordercolor1={{Locationcolor/dark"+colour_scheme_1+"}}\n"
            data += "|headcolor1={{Locationcolor/light"+colour_scheme_1+"}}\n"
        elif colour_scheme_1 != "Custom":
            data += "|color1={{"+colour_scheme_1+" color}}\n"
            data += "|bordercolor1={{"+colour_scheme_1+" color dark}}\n"
            data += "|headcolor1={{"+colour_scheme_1+" color light}}\n"
        else:
            print()
            regular_colour_1 = input("Please input a 6-character hex code, without the #, for the regular colour in your custom colour scheme: ")
            dark_colour_1 = input("Please input a 6-character hex code, without the #, for the dark (border) colour in your custom colour scheme: ")
            light_colour_1 = input("Please input a 6-character hex code, without the #, for the light (head) colour in your custom colour scheme: ")
            data += "|color1="+regular_colour_1+"\n"
            data += "|bordercolor1="+dark_colour_1+"\n"
            data += "|headcolor1="+light_colour_1+"\n"
        print()

        colour_scheme_2 = ""
        while not(valid_schemes.__contains__(colour_scheme_2)):
            colour_scheme_2 = input("What colour scheme do you want to use for the first trainer? Input an empty string to see the options. ")
            if colour_scheme_2 == "":
                print("The list of colour schemes is as follows:")
                for option in valid_schemes:
                    print(option)
            elif not(valid_schemes.__contains__(colour_scheme)):
                print("This colour scheme isn't supported!")
        if colour_scheme_2.startswith("|"):
            data += "|color2={{Locationcolor/med"+colour_scheme_2+"}}\n"
            data += "|bordercolor2={{Locationcolor/dark"+colour_scheme_2+"}}\n"
            data += "|headcolor2={{Locationcolor/light"+colour_scheme_2+"}}\n"
        elif colour_scheme_2 != "Custom":
            data += "|color2={{"+colour_scheme_2+" color}}\n"
            data += "|bordercolor2={{"+colour_scheme_2+" color dark}}\n"
            data += "|headcolor2={{"+colour_scheme_2+" color light}}\n"
        else:
            print()
            regular_colour_2 = input("Please input a 6-character hex code, without the #, for the regular colour in your custom colour scheme: ")
            dark_colour_2 = input("Please input a 6-character hex code, without the #, for the dark (border) colour in your custom colour scheme: ")
            light_colour_2 = input("Please input a 6-character hex code, without the #, for the light (head) colour in your custom colour scheme: ")
            data += "|color2="+regular_colour_2+"\n"
            data += "|bordercolor2="+dark_colour_2+"\n"
            data += "|headcolor2="+light_colour_2+"\n"
        print()
    
    #Get Sprite(s)
    if battle_type == "Single":
        sprite = input("What sprite do you want to use for this trainer? Bulbapedia must support this image; please include the file extension (e.g. .png). ")
        data += "|sprite="+sprite+"\n"
    else:
        sprite = input("What sprite do you want to use for the first trainer? Bulbapedia must support this image; please include the file extension (e.g. .png). ")
        sprite_2 = input("What sprite do you want to use for the second trainer? Bulbapedia must support this image; please include the file extension (e.g. .png). ")
        data += "|sprite="+sprite+"\n"
        data += "|sprite2="+sprite_2+"\n"
    print()

    #Get Size Modification(s)
    has_size_change = ""
    while has_size_change != "Y" and has_size_change != "N":
        if battle_type == "Single":
            has_size_change = input("Does this sprite need a size declaration? (Y/N) ").upper()
        else:
            has_size_change = input("Does the first trainer's sprite need a size declaration? (Y/N) ").upper()
        if has_size_change != "Y" and has_size_change != "N":
            print("Please input either 'Y' (for yes) or 'N' (for no).")
    if has_size_change == "Y":
        size = ""
        while not(size.endswith("px")):
            size = input("Please input the size declaration for this sprite. It must end with 'px'. ")
            if not(size.endswith("px")):
                print("Please input a value ending with 'px'.")
        data += "|size="+size+"\n"
        print()
        has_width = ""
        while has_width != "Y" and has_width != "N":
            has_width = input("Does this sprite need a width declaration? (Y/N) ").upper()
            if has_width != "Y" and has_width != "N":
                print("Please input either 'Y' (for yes) or 'N' (for no).")
        if has_width == "Y":
            width = ""
            while not(width.endswith(".px")):
                size = input("Please input the width declaration for this sprite. It must end with '.px'. ")
                if not(width.endswith(".px")):
                    print("Please input a value ending with '.px'.")
            data += "|width="+width+"\n"
    if battle_type == "Tag":
        has_size_change_2 = ""
        while has_size_change_2 != "Y" and has_size_change_2 != "N":
            has_size_change_2 = input("Does the second trainer's sprite need a size declaration? (Y/N) ").upper()
            if has_size_change_2 != "Y" and has_size_change_2 != "N":
                print("Please input either 'Y' (for yes) or 'N' (for no).")
        if has_size_change_2 == "Y":
            size_2 = ""
            while not(size_2.endswith(".px")):
                size_2 = input("Please input the size declaration for this sprite. It must end with '.px'. ")
                if not(size_2.endswith(".px")):
                    print("Please input a value ending with '.px'.")
            data += "|size2="+size_2+"\n"
            print()
            has_width_2 = ""
            while has_width_2 != "Y" and has_width_2 != "N":
                has_width_2 = input("Does this sprite need a width declaration? (Y/N) ").upper()
                if has_width_2 != "Y" and has_width_2 != "N":
                    print("Please input either 'Y' (for yes) or 'N' (for no).")
            if has_width_2 == "Y":
                width_2 = ""
                while not(width_2.endswith(".px")):
                    size = input("Please input the width declaration for this sprite. It must end with '.px'. ")
                    if not(width_2.endswith(".px")):
                        print("Please input a value ending with '.px'.")
                data += "|width2="+width_2+"\n"
    print()
    
    #Get Prize Money
    prize_money = input("How much prize money do you want this battle to award? ")
    data += "|prize={{pdollar}}"+prize_money+"\n"
    print()

    #Get Class(es)
    if game == "RGB" or game == "Y" or game == "RGBY":
        data += "<!--GEN I HAD NO CLASSES-->"
    else:
        if battle_type == "Single":
            trainer_class = input("What is the class this trainer belongs to? ")
        else:
            trainer_class = input("What is the class the first trainer belongs to? ")
        trainer_class_page = input("What is the title of the article about this trainer's class? ")
        data += "|class="+trainer_class+"\n"
        data += "|classlink="+trainer_class_page+"\n"
        if battle_type == "Tag":
            trainer_class_2 = input("What is the class the second trainer belongs to? ")
            trainer_class_page_2 = input("What is the title of the article about this trainer's class? ")
            data += "|class2="+trainer_class_2+"\n"
            data += "|classlink2="+trainer_class_page_2+"\n"
    print()
    
    #Get Name(s) and Add Game
    if battle_type == "Single":
        name = input("What is the name of this trainer? ")
        data += "|name="+name+"\n"
    else:
        name = input("What is the name of the first trainer? ")
        name2 = input("What is the name of the second trainer? ")
        data += "|name="+name+"\n"

        data += "|name2="+name2+"\n"
    data += "|game="+game+"\n"
    print()

    #Get Location
    location = input("What is the title of the article about the location of this battle? ")
    location_name = input("What is the actual name of this location? ")
    data += "|location="+location+"\n"
    if location_name != location:
        data += "|locationname="+location_name+"\n"
    print()
    
    #Get Pokémon Count(s)
    pokemon_count = ""
    while not(pokemon_count.isdigit()):
        if battle_type == "Single":
            pokemon_count = input("How many Pokémon do you want this trainer to use? ")
        else:
            pokemon_count = input("How many Pokémon do you want the first trainer to use? ")
        if not(pokemon_count.isdigit()):
            print("Please input a number.")
        if int(pokemon_count) < 1 or int(pokemon_count) > 6:
            print("You have input a count outside of the allowed range. A trainer must have between 1 and 6 Pokémon, inclusive.")
            pokemon_count = "X"
        elif battle_type == "Tag" and int(pokemon_count) > 3:
            print("In a Tag Battle, it is heavily encouraged for a trainer to not have more than 3 Pokémon.")
            is_sure = ""
            while is_sure != "Y" and is_sure != "N":
                is_sure = input("Are you sure you want this trainer to have that many Pokémon? (Y/N) ").upper()
                if is_sure != "Y" and is_sure != "N":
                    print("Please input either 'Y' (for yes) or 'N' (for no).")
            if is_sure == "N":
                pokemon_count = "X"
    if battle_type == "Single":
        data += "|pokemon="+pokemon_count+"}}\n"
    else:
        data += "|pokemon1="+pokemon_count+"\n"
        pokemon_count_2 = ""
        while not(pokemon_count_2.isdigit()):
            pokemon_count = input("How many Pokémon do you want the second trainer to use? ")
            if not(pokemon_count_2.isdigit()):
                print("Please input a number.")
            if int(pokemon_count_2) < 1 or int(pokemon_count_2) > 6:
                print("You have input a count outside of the allowed range. A trainer must have between 1 and 6 Pokémon, inclusive.")
                pokemon_count_2 = "X"
            elif int(pokemon_count) > 3:
                print("In a Tag Battle, it is heavily encouraged for a trainer to not have more than 3 Pokémon.")
                is_sure = ""
                while is_sure != "Y" and is_sure != "N":
                    is_sure = input("Are you sure you want this trainer to have that many Pokémon? (Y/N) ").upper()
                    if is_sure != "Y" and is_sure != "N":
                        print("Please input either 'Y' (for yes) or 'N' (for no).")
                if is_sure == "N":
                    pokemon_count_2 = "X"
        data += "|pokemon2="+pokemon_count_2+"}}\n"
    print()

    #Get Pokémon
    if pokemon_count == 4:
        for i in range(2):
            data += create_pokemon(game)
        if battle_type == "Tag":
            cs = colour_scheme_1
        else:
            cs = colour_scheme
        if cs.startswith("|"):
            data += "{{Party/Div|color={{Locationcolor/med"+cs+"}}}}\n"
        elif cs != "Custom":
            data += "{{Party/Div|color={{"+border_colour+" color}}}}\n"
        else:
            data += "{{Party/Div|color="+cs+"}}"
        for i in range(2):
            data += create_pokemon(game)
    elif pokemon_count == 5:
        for i in range(3):
            data += create_pokemon(game)
        if battle_type == "Tag":
            cs = colour_scheme_1
        else:
            cs = colour_scheme
        if cs.startswith("|"):
            data += "{{Party/Div|color={{Locationcolor/med"+cs+"}}}}\n"
        elif cs != "Custom":
            data += "{{Party/Div|color={{"+border_colour+" color}}}}\n"
        else:
            data += "{{Party/Div|color="+cs+"}}"
        for i in range(2):
            data += create_pokemon(game)
    else:
        for i in range(int(pokemon_count)):
            data += create_pokemon(game)
            print()
    
    #Get Remaining Tag Battle Pokémon
    if battle_type == "Tag":
        border_colour = input("What colour would you like the dividing line between the two teams to be? Please use a 6-digit hex code, without the #, or a non-custom colour scheme (if you do this, you will be asked whether you want light, regular or dark; input nothing to receive a list of colour schemes): ")
        if border_colour == "":
            print("The list of colour schemes is as follows:")
            for option in valid_schemes:
                print(option)
        elif valid_schemes.__contains__(border_colour):
            border_shade = input("Would you ike to use the light, regular or dark version of this colour scheme? ").lower()
            match border_shade:
                case "light","dark":
                    if border_colour.startswith("|"):
                        data += "{{Party/Div|color={{Locationcolor/"+border_shade+border_colour+"}}}}\n"
                    else:
                        data += "{{Party/Div|color={{"+border_colour+" color "+border_shade+"}}}}\n"
                case "regular":
                    if border_colour.startswith("|"):
                        data += "{{Party/Div|color={{Locationcolor/med"+border_colour+"}}}}\n"
                    else:
                        data += "{{Party/Div|color={{"+border_colour+" color}}}}\n"
        else:
            data += "{{Party/Div|color="+border_colour+"}}\n"
        
        if pokemon_count_2 == 4:
            for i in range(2):
                data += create_pokemon(game)
            if battle_type == "Tag":
                cs = colour_scheme_1
            else:
                cs = colour_scheme
            if cs.startswith("|"):
                data += "{{Party/Div|color={{Locationcolor/med"+cs+"}}}}\n"
            elif cs != "Custom":
                data += "{{Party/Div|color={{"+border_colour+" color}}}}\n"
            else:
                data += "{{Party/Div|color="+cs+"}}"
            data += "|style="+'"'+"margin:auto"+'"'+"\n"
            for i in range(2):
                data += create_pokemon(game)
        elif pokemon_count_2 == 5:
            for i in range(3):
                data += create_pokemon(game)
            if battle_type == "Tag":
                cs = colour_scheme_1
            else:
                cs = colour_scheme
            if cs.startswith("|"):
                data += "{{Party/Div|color={{Locationcolor/med"+cs+"}}}}\n"
            elif cs != "Custom":
                data += "{{Party/Div|color={{"+border_colour+" color}}}}\n"
            else:
                data += "{{Party/Div|color="+cs+"}}"
            for i in range(2):
                data += create_pokemon(game)
        else:
            for i in range(int(pokemon_count_2)):
                data += create_pokemon(game)
                print()

    data += "{{Party/Footer}}"
    return data