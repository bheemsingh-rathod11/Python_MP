print("Welcome to Movie Ticket Booking System")
print("-------------------------------------")

# Movie list (movie name, ticket price)
movies = {
    1: ("Avengers:Doomsday", 300),
    2: ("Inception", 180),
    3: ("Interstellar", 200),
    4: ("The Dark Knight", 250),
    5: ("Avatar:way of water", 300)
}

# Display movies
print("\nAvailable Movies:")
for key in movies:
    print(str(key) + ". " + movies[key][0] + " - Rs." + str(movies[key][1]))

# Movie selection with validation
while True:
    choice = input("\nSelect a movie (1-5): ")
    if choice.isdigit() and int(choice) in movies:
        choice = int(choice)
        break
    else:
        print("Invalid choice. Please select again.")

movie_name = movies[choice][0]
price = movies[choice][1]

print("\nYou selected:", movie_name)
print("Ticket Price: Rs.", price)

# Seat layout
seats = [
    ["A1", "A2", "A3","A4", "A5", "A6"],
    ["B1", "B2", "B3","B4", "B5", "B6"],
    ["C1", "C2", "C3","C4", "C5", "C6"],
    ["D1", "D2", "D3","D4", "D5", "D6"],
    ["E1", "E2", "E3","E4", "E5", "E6"]
]

print("\nAvailable Seats:")
for row in seats:
    print(" ".join(row))

# Seat selection
seat_input = input("\nSelect seats (comma separated, example A1,B2): ")
selected_seats = seat_input.upper().split(",")

# Calculate total
seat_count = len(selected_seats)
total_price = seat_count * price

# Update seat layout
for i in range(len(seats)):
    for j in range(len(seats[i])):
        if seats[i][j] in selected_seats:
            seats[i][j] = "X"

print("\nUpdated Seat Layout:")
for row in seats:
    print(" ".join(row))

# Payment simulation
print("\nTotal Seats:", seat_count)
print("Total Amount: Rs.", total_price)

confirm = input("Confirm payment (yes/no): ")

if confirm.lower() == "yes":
    print("\nPayment Successful!")
    print("Booking Confirmed.")
    print("Movie:", movie_name)
    print("Seats Booked:", ", ".join(selected_seats))
else:
    print("\nBooking Cancelled.")

print("\nThank you for using Movie Ticket Booking System")
