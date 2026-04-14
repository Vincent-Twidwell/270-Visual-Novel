# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define a = Character("A100")
define d = Character("The dean")
define r = Character("R2D2")
define t = Character("Teacher")

default battery = 90
default history_grade = "B"
default art_grade = "B"
default math_grade = "B"
default lit_grade = "B"
default on_deans_list = False
default failed_school = False
default prepared_for_math = False
# The game starts here.

label start:
    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    #scene bg room 

    scene bg room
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

    jump history


label history
    scene bg history
    t "Welcome to history class. Today we will be learning about the history of machine learning. Pay attention, there is a test on Friday."
    a "History is my first class. I hope I don't fall behind."

    menu:
        "Pay attention in class":
            $ battery -= 15
            $ history_grade = "A"
            a "I paid attention in class and got an A!"
        
        "Work on homework for another class":
            $ battery -= 20
            $ history_grade = "A"
            $ prepared_for_math = True
            a "I payed enough attention to get an A and got some work done for math!"

        "Take a nap":
            $ battery += 10
            $ history_grade = "B"
            a "I took a nap and feel refreshed, but I don't know what happened in class."

        "Get notes from a classmate and take a nap":
            $ battery += 10
            $ history_grade = "A"
            a "I got notes from a classmate and took a nap. I feel refreshed"

    if battery <= 0:
        $ failed = True
        jump fail
    
    jump art

label art
    scene bg art
    t "Welcome to art class. Today we will be drawing from nature."
    a "Art is my hardest class. I hope I can do well in it."

    menu:
        "Draw a flower":
            $ battery -= 15
            $ art_grade = "B"
            a "Simple, but not enough to get an A."
        
        "Draw a boquet":
            $ battery -= 25
            $ art_grade = "A"
            a "Took a lot of effort, but I got an A!"

        "Draw a landscape":
            $ battery -= 35
            $ art_grade = "A"
            a "I can't believe I finished it! That will get me an A for sure!"


    if battery <= 0:
        $ failed = True
        jump fail
    
    jump math

label math
    scene bg math
    t "Welcome to math class. Today we will be taking a test."
    r "Hey, A100, want to goof off instead of taking the test?"
    a "Math is my favorite class. I hope I can do well in it."

    if battery >= 60:
        $ prepared = True
  
        
    menu:
        "Use a lot of compute for the test":
            $ battery -= 40
            if prepared_for_math:
                $ math_grade = "A"
                a "I nailed it."
            else:
                $ math_grade = "A"
                a "I nailed it but I am tired."
        
        "Use a moderate amount of compute for the test":
            $ battery -= 15
            if prepared_for_math:
                $ math_grade = "A"
                a "I did well on the test and got an A!"
            else:
                $ math_grade = "B"
                a "I struggled, but got a B."

        "Engage with R2D2 and goof off":
            $ battery -= 10
            $ math_grade = "C"
            a "Bad move. Teacher thought we were cheating and failed our tests."

    if battery <= 0:
        $ failed = True
        jump fail
    
    jump english

label english
    scene bg english
    t "Welcome to English class. Today we will be writing an essay."
    a "English is my second favorite class. I hope I can finish strong."

    menu:
        "Write a well thought out essay":
            $ battery -= 25
            $ lit_grade = "A"
            a "That essay really pushed me, but I did amazing!"
        
        "Write a good essay":
            $ battery -= 15
            $ lit_grade = "A"
            a "I wrote a pretty good essay."

        "Write an okay essay":
            $ battery -= 10
            $ lit_grade = "B"
            a "I wrote a decent essay but got a B."

    if battery <= 0:
        $ failed = True
        jump fail
    
    jump end

label end:
    if history_grade == "A" and art_grade == "A" and math_grade == "A" and lit_grade == "A":
        $ dean_list = True
        d "Congratulations, you made it on the Dean's List!"
    else:
        d "You passed all of your classes, but you didn't make it on the Dean's List. Better luck next time!"

    return


    
