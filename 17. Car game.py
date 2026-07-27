command =  ""
is_started = False
while True:
    command = input("> ").lower()

    if(command == "start"):
        if(is_started):
            print("Car is already started")
        else:
            is_started = True
        print("Welcome to Car Game")
    elif(command == "stop"):
        if not is_started:
            print("Car is already stopped")
        else:
            is_started = False
        print("Thank you for playing")

    elif(command == "help"):
        print("""
Start - to start the car
Stop - stop
quit - bye
        """)
    elif(command == "exit"):
        break
    else:
        print("Invalid command")

