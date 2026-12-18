import time
import sys
import webbrowser
def digit(text:str, delay:float=0.08, line:bool=True, pause:float=0.6):
    for letter in text:
        print(letter, end="", flush=True)
        time.sleep(delay)
    if bool:
        print()
    time.sleep(pause)
def exit():
    sys.exit(0)
error = False
digit("hello molten!")
digit("i mean  ryat!")
digit("I wrote this code in Python to show how important your birthday is")
digit("but you’re probably wondering")
digit("why?", 0.2, pause=1)
digit("idk")
digit("but, i will ask you some questions (very importants)")
digit("ok")
digit("what is your favorite number?")
while True:
    try:
        number = int(input("> "))
    except ValueError:
        digit("what fuck are you talking about?")
        digit("write a valid number bro >:(")
        error = True
        continue
    if number == 67:
        digit("haha! very funny chud")
        digit("/kill ryat")
        exit()
    break

digit("Okay, i will forgot this, now a very important question")
digit("If I were gay, would you date me? (Y/N)")
love = False
while True:
    answer = input(">  ").lower();
    if answer == "y":
        digit("...", 1)
        digit("I didn't expect that")
        digit("(even though I wrote this code lol)")
        digit("...", 0.8)
        digit("(do you love me?)")
        love = True
        break
    elif answer  == "n":
        digit("what?", 0.15)
        digit("hmmm, ok ok")
        love = False
        break
    else:
        if error:
              digit("again bro???")
              digit("damn brooo")
              continue
        digit("just write S or N bro")
        digit("what is your problem??")
        error = True
    digit()
digit("ok then")
digit("if i am rock, do you will like me? (Y/N)")
like = False
while True:
    answer = input("> ").lower()
    if answer == "y":
        like = True
        if love:
            digit("awwww, you actually love me :3 the cute goat")
        else:
            digit("aw, thank you :3 the best goat")
        break
    elif answer == "n":
        like = False
        if love:
            digit("WHAT? you lied to me, your asshole")
            digit("ok sorry")
        else:
            digit("DAMN BRO")
            digit("Do you hate me??")
            digit("omg dude")
        break
    else:
        if error:
            digit("...", 0.8)
            digit("/ragebait")
            exit()
        digit("you know, just y and n bro")
digit("anyway, I hope you have years of happiness and many dreams come true.")
digit("Molten...")
digit("i mean... Ryat")
digit("you were also a really great person who came into my life.")
digit("I wish you many more years of life ahead.")
digit("You are a special person to me, and I appreciate that.")
digit("so...")
digit("happy birthday Ryat!! :3")
if love and like:
    digit("",line=False, pause=2)
    digit("hehehe, you love me? mhh")
if not love and not like:
    digit("but...")
    digit("you hate me :c")
    digit("...")
digit("anyway, byeeee :3")
time.sleep(10)
digit("you still here?")
digit("so, wait more 5 seconds, and you will have a suprise")
digit("1", pause=1)
digit("2", pause=1)
digit("3", pause=1)
digit("4", pause=1)
digit("5", pause=1)
webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")







