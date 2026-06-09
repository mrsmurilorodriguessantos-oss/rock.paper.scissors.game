import turtle as turt
import random as rand
import time
score=0
texter=turt.Turtle()
texter.hideturtle()
texter.penup()
texter.write(
 f"Score: {score}",
 align="center",
 font=("Arial", 16, "normal")
)

def win():
 screen.title("You won!")
 global score
 score+=1
 time.sleep(3)
 texter.clear()
 texter.write(
 f"Score: {score}",
 align="center",
 font=("Arial", 16, "normal")
 )

 screen.title("Rock paper scissors!")


def lose():
 screen.title("You lost...")
 time.sleep(3)
 screen.title("Rock paper scissors!")

def tie():
 screen.title("Tie.")
 time.sleep(3)
 screen.title("Rock paper scissors!")

options=["Rock", "Paper", "Scissors"]
screen=turt.Screen()
while True:
 rps=screen.textinput("Rock, paper, or scissors!", "Type in your choice:")
 rpsai=rand.choice(options)
 rps=rps.lower()

 if rpsai == ("Rock"):
  screen.title("The AI played rock!")
  time.sleep(2)
  if rps == ("paper"):
   win()
 elif rps == ("scissors"):
  lose()
 elif rps == ("rock"):
  tie()


 if rpsai == ("Scissors"):
  screen.title("The AI played scissors!")
  time.sleep(2)
  if rps == ("paper"):
     lose()
  elif rps == ("scissors"):
   tie()
  elif rps == ("rock"):
   win()


 if rpsai == ("Paper"):
  screen.title("The AI played paper!")
  time.sleep(2)
  if rps == ("paper"):
    tie()
  elif rps == ("scissors"):
   lose()
  elif rps == ("rock"):
   win()

screen.mainloop()