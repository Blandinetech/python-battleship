print("Welcome to Battleship!")

from battleship.ship_utils import Point, Ship 

ships_data = [
    {
        "name": "Aircraft Carrier",
        "values": [
            [0,1],
            [0,2],
            [0,3],
            [0,4],
        ]
    },
    {
        "name": "Submarine",
        "values": [
            [1,1],
            [1,2],
            [1,3],
        ]
    },
]

# Create a list of ship objects
ship_objects = []
for ship in ships_data:

    # Create a Ship object using the name and coordinates from the ship data
     
    ship_object = Ship(ship["name"], ship["values"]) # I convert each ship data dictionary into a ship object
    ship_objects.append(ship_object) # I append the newly created Ship object to the ship-objects


# Game Loop
while True:
    # Get user input for coordinates
    user_input = input("Enter coordinates (x,y) or 'quit' to quit: ")

    if user_input.lower() == 'quit':
        break

    try:
        # x and y are integers here
        x, y = map(int, user_input.split(','))


        user_point = Point(x, y)

        print(f"Checking point: {(user_point)}") # show the user_point using the Point class dunder method __str__()
        
        is_hit = False

        for ship in ship_objects: # looping through all ship objects and check if this point hits any of them
            
            if ship.check_hit(user_point):

                is_hit = True
                               
                print(f"Hit on {ship.name} at {(user_point)}!")
                
                if ship.is_sunk():  # checking if all the positions of the ship are hit
                    print(f"{ship.name} is sunk!")
                break        # stop checking other ships

        if not is_hit:
            print("Miss!")


    except ValueError:
        print("Invalid input. Please enter coordinates in the format x,y.")
