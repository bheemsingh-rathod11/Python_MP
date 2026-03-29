import datetime
import os

print("Welcome to Movie Ticket Booking System")
print("-------------------------------------")

# Movie list (movie name, ticket price)
movies = {
    1: ("Avengers: Doomsday", 300),
    2: ("Inception", 180),
    3: ("Interstellar", 200),
    4: ("The Dark Knight", 250),
    5: ("Avatar: Way of Water", 300)
}

# Display movies
print("\nAvailable Movies:")
for key in movies:
    print(f"  {key}. {movies[key][0]} - Rs. {movies[key][1]}")

# ─── Movie selection with validation ───────────────────────────────────────────
while True:
    choice = input("\nSelect a movie (1-5): ").strip()
    if choice.isdigit() and int(choice) in movies:
        choice = int(choice)
        break
    else:
        print("  ⚠  Invalid choice. Please enter a number between 1 and 5.")

movie_name = movies[choice][0]
price      = movies[choice][1]
print(f"\nYou selected : {movie_name}")
print(f"Ticket Price : Rs. {price}")

# ─── Seat layout ───────────────────────────────────────────────────────────────
seats = [
    ["A1", "A2", "A3", "A4", "A5", "A6"],
    ["B1", "B2", "B3", "B4", "B5", "B6"],
    ["C1", "C2", "C3", "C4", "C5", "C6"],
    ["D1", "D2", "D3", "D4", "D5", "D6"],
    ["E1", "E2", "E3", "E4", "E5", "E6"],
]

# Build a flat set of valid seat labels for quick look-up
all_seats = {seat for row in seats for seat in row}

def display_seats(seats):
    print("\nAvailable Seats (X = already booked):")
    for row in seats:
        print("  " + "  ".join(row))

display_seats(seats)

# ─── Seat selection with full validation ───────────────────────────────────────
booked_seats = set()   # tracks seats already taken this session

while True:
    seat_input = input("\nSelect seats (comma-separated, e.g. A1,B2,C3): ").strip()

    # Guard against empty input
    if not seat_input:
        print("  ⚠  No seats entered. Please try again.")
        continue

    # Parse and clean the input
    raw_seats     = [s.strip().upper() for s in seat_input.split(",")]
    selected_seats = [s for s in raw_seats if s]   # drop blank tokens

    if not selected_seats:
        print("  ⚠  No valid seat tokens found. Please try again.")
        continue

    # Check for duplicates within the user's own input
    if len(selected_seats) != len(set(selected_seats)):
        print("  ⚠  You entered the same seat more than once. Please try again.")
        continue

    # Validate every seat against the master list
    invalid = [s for s in selected_seats if s not in all_seats]
    if invalid:
        print(f"  ⚠  Invalid seat(s): {', '.join(invalid)}")
        print(f"     Valid seats are A1–A6, B1–B6, C1–C6, D1–D6, E1–E6.")
        continue

    # Check whether any seat is already booked
    already_taken = [s for s in selected_seats if s in booked_seats]
    if already_taken:
        print(f"  ⚠  Seat(s) already booked: {', '.join(already_taken)}. Please choose others.")
        continue

    # All checks passed
    break

# ─── Calculate total ───────────────────────────────────────────────────────────
seat_count  = len(selected_seats)
total_price = seat_count * price

# ─── Mark seats as booked in the layout ───────────────────────────────────────
for i in range(len(seats)):
    for j in range(len(seats[i])):
        if seats[i][j] in selected_seats:
            seats[i][j] = " X"   # padded so alignment stays tidy

display_seats(seats)

# ─── Payment confirmation ──────────────────────────────────────────────────────
print(f"\nTotal Seats  : {seat_count}")
print(f"Total Amount : Rs. {total_price}")

while True:
    confirm = input("\nConfirm payment? (yes / no): ").strip().lower()
    if confirm in ("yes", "no"):
        break
    print("  ⚠  Please type 'yes' or 'no'.")

if confirm == "yes":
    # Mark seats as truly booked only after payment confirmation
    booked_seats.update(selected_seats)

    # Generate booking ID and timestamp
    booking_id = datetime.datetime.now().strftime("BKG%Y%m%d%H%M%S")
    timestamp  = datetime.datetime.now().strftime("%d-%m-%Y  %I:%M:%S %p")

    # ── Print receipt to console ──────────────────────────────────────────────
    print("\n" + "=" * 40)
    print("  Payment Successful! ")
    print("=" * 40)
    print(f"  Booking ID   : {booking_id}")
    print(f"  Date & Time  : {timestamp}")
    print(f"  Movie        : {movie_name}")
    print(f"  Seats Booked : {', '.join(selected_seats)}")
    print(f"  Total Seats  : {seat_count}")
    print(f"  Amount Paid  : Rs. {total_price}")
    print("=" * 40)

    # ── Save booking details to TXT file ─────────────────────────────────────
    filename = f"booking_{booking_id}.txt"

    receipt_lines = [
        "=" * 40,
        "   MOVIE TICKET BOOKING - RECEIPT",
        "=" * 40,
        f"  Booking ID   : {booking_id}",
        f"  Date & Time  : {timestamp}",
        f"  Movie        : {movie_name}",
        f"  Seats Booked : {', '.join(selected_seats)}",
        f"  Total Seats  : {seat_count}",
        f"  Ticket Price : Rs. {price} per seat",
        f"  Amount Paid  : Rs. {total_price}",
        "=" * 40,
        "  Thank you for your booking!",
        "=" * 40,
    ]

    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("\n".join(receipt_lines) + "\n")
        print(f"\n  Receipt saved to  →  {os.path.abspath(filename)}")
    except IOError as e:
        print(f"\n  ⚠  Could not save receipt file: {e}")

else:
    print("\n  Booking Cancelled. No amount was charged. ")

print("\nThank you for using Movie Ticket Booking System!")
