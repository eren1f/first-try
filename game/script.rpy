# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define p = Character("Penny", what_prefix='\"', what_suffix='\"', color="#164916")
define b = Character("Blake", what_prefix='\"', what_suffix='\"', color="#454574")



# The game starts here.

label start:
    pause 1.0

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene vale_day with dissolve
    pause 0.5

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show Penny:
        zoom 0.5 xalign 0.33 yalign 1.0
    with pixellate
    pause 0.5

    show Blake:
        zoom 0.5 xalign 0.66 yalign 1.0
    with pixellate

    pause 0.5

    p "Wassup my digga"

    b "These bitches be gay. Good for them."

    show Penny:
        easein 3.0 xalign 0.66
    show Blake:
        easeout 3.0 xalign 0.33

    show Penny blush

    p "Nurtouch me please please bleaseee!!!"

    pause 0.5
    jump kitty_choice

label violence:
    pause 1.0
    show Blake angry with dissolve
    b "I will touch you, you little"
    pause 0.2
    scene black
    pause 1.0


    return
label knowledge:
    pause 1.0
    show Blake surprised with dissolve
    pause 1.0
    show Penny with dissolve
    pause 1.0
    scene black
    pause 1.0

    return

menu kitty_choice:
    "This means war grrrr":
        jump violence
    "How about we just chill":
        jump knowledge


