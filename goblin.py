#This program determines whether you are a peaceful creature, slightly goblin, or full cave goblin.

sleep = int(input("How many hours did you sleep? "))

if (sleep >= 7):
  print("You are a peaceful creature today.")
elif (sleep >= 5):
  print("You are slightly goblin today.")
else:
  print("You're full cave goblin today.")