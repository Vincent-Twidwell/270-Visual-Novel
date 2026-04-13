# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define a = Character("A100")
define d = Character("The dean")
define d = Character("R2D2")


# The game starts here.

label start:
    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    #scene bg room

    scene bg english-class
    #maybe change this

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show dean:
        xalign 0.25
        yalign 0.75
    
    $ dean_list = False
    $ failed = False
    $ dead = False

    # These display lines of dialogue.

    d "Welcome to school, A100! I am your dean."

    d "Today you will be going to all of your clsases - History, Art, Math, and English."

    d "You are about to graduate from machine learning, but first you need to make sure you pass all of your classes."

    d "Also, if you do exceedingly well and pass all of your classes with an A, you will make it on the Deans List! Good luck!"
    # This ends the game.

    jump english


label english
    scene bg english-class 


    