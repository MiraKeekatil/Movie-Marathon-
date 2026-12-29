# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from data import CHART, EVENTS, SHOWS

CHART = [
    "XXOOXOOOX",
    "OOOXXOOOO",
    "XOOOOXXOO",
    "OOXXOOOOO",
    "XXXOOOXXX",
]

# -------- Level 1 --------
# Every open seat, as a list of (row, seat).
def open_seats(chart):
    seats = []

    for row_number, row in enumerate(chart, start=1):
        for seat_number, seat in enumerate(row, start=1):
            if seat == "O":
                seats.append((row_number, seat_number))
    
    return seats 


# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    spots = []

    for row_number, row in enumerate(chart, start=1):
        for start in range(len(row) - size +1):
            group = []
            
            for seat_index in range (start, start + size):
                if row[seat_index] == "O":
                    group.append((row_number, seat_index + 1))
            
            if len(group) == size:
                spots.append(group)
    return spots


# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spot(chart, size):
    return None


# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    return None


# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
