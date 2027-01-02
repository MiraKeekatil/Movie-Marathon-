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
    best = None
    best_score = None

    middle_row = (len(chart) + 1) / 2
    
    for row_number, row in enumerate(chart, start=1):
        middle_seat = (len(row) + 1) /2
        
        for start in range(len(row) - size + 1):
            group = row[start:start + size]

            if group != "O" * size:
                continue
            left_space = start == 0 or row[start -1] == "O"
            right_space = start + size == len(row) or row[start + size] == "O"
            if not left_space or not right_space:
                continue
            group_middle = start + (size + 1) / 2
            distance = abs(row_number - middle_row) + abs(group_middle - middle_seat)
            score = (distance, -row_number, start)
            if best_score is None or score < best_score:
                best_score = score
                best = (row_number, start + 1)
    return best
# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    final_chart = chart.copy()
    seated = {}
    booking_sizes = {}
    waitlist = []
    for event in events:
        action = event[0]
        if action == "book":
            name = event[1]
            size = event[2]


            spot = best_spot(final_chart, size)


            if spot is None:
                waitlist.append((name, size))
            else:
                row, seat = spot
                seated[name] = spot
                booking_sizes[name] = size


                row_list = list(final_chart[row -1])


                for i in range(size):
                    row_list[seat - 1 + i] = "X"


                final_chart[row - 1] = "".join(row_list)
          
        elif action == "cancel":
                name = event[1]


                if name in seated:
                    row, seat = seated[name]
                    size = booking_sizes[name]


                    row_list = list(final_chart[row -1])
                    for i in range(size):
                        row_list[seat - 1 + i] = "O"
                    final_chart[row - 1] = "".join(row_list)
                    del seated[name]
                    del booking_sizes[name]


                    remaining_waitlist = []


                    for person in waitlist:
                        waiting_name = person[0]
                        waiting_size = person[1]


                        spot = best_spot(final_chart, waiting_size)


                        if spot is None:
                            remaining_waitlist.append(person)


                        else:
                            row, seat = spot
                            seated[waiting_name] = spot
                            booking_sizes[waiting_name] = waiting_size


                            row_list = list(final_chart[row -1])
                      
                            for i in range(waiting_size):
                                row_list[seat - 1 + i] = "X"
                      
                            final_chart[row - 1] = "".join(row_list)
              
                    waitlist = remaining_waitlist
                else:
                    for person in waitlist:
                        if person[0] == name:
                            waitlist.remove(person)
                            break
    return final_chart, seated, [person[0] for person in waitlist]







# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    options = []

    for show in shows:
        chart = show[1]
        groups = all_spots(chart, size)
        spots = []

        for group in groups:
            row_number = group[0][0]
            first_seat = group[0][1]
            row = chart[row_number - 1]

            left_space = first_seat == 1 or row[first_seat - 2] == "O"
            last_seat = first_seat + size - 1
            right_space = last_seat == len(row) or row[last_seat] == "O"

            if left_space and right_space:
                spots.append((row_number, first_seat))

        if not spots:
            return None

        options.append(spots)

    plans = [[]]

    for spots in options:
        new_plans = []
        for plan in plans:
            for spot in spots:
                new_plans.append(plan + [spot])
        plans = new_plans

    best_plan = None
    best_score = None

    for plan in plans:
        moves = 0
        for i in range(1, len(plan)):
            if plan[i] != plan[i - 1]:
                moves += 1

        total_distance = 0
        for i, spot in enumerate(plan):
            row, seat = spot
            chart = shows[i][1]

            middle_row = (len(chart) + 1) / 2
            middle_seat = (len(chart[0]) + 1) / 2
            group_middle = seat + (size - 1) / 2

            distance = abs(row - middle_row) + abs(group_middle - middle_seat)
            total_distance += distance

        score = (moves, total_distance)

        if best_score is None or score < best_score:
            best_score = score
            best_plan = plan

    return best_plan

if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
    print(EVENTS)
    print("SHOWS:", SHOWS)
    print("MARATHON:", marathon_plan(SHOWS, 2))