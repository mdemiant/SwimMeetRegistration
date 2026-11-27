# Imported the tabulate library (install via: pip install tabulate) to
# avoid having to create the tables in the code by hand, in this case
# using fancy_grid to have a nicely formatted table.
from tabulate import tabulate

# Official list of events in the meet
AVAILABLE_EVENTS = [
    "50 free", "100 free", "200 free", "400 free", "800 free", "1500 free",
    "50 fly", "100 fly", "200 fly",
    "50 back", "100 back", "200 back",
    "50 breastroke", "100 breastroke", "200 breastroke"
]


# With this function we can determine if the year the user was born is a
# leap year or not, by dividing the year and checking if it has residue or
# not
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


# With this function we can categorize the age of the user
# Returns a message when the swimmer is under 11 years old so the
# registration stops
def category(age):
    if 11 <= age <= 12:
        return "11-12 years old"
    elif 13 <= age <= 14:
        return "13-14 years old"
    elif 15 <= age <= 16:
        return "15-16 years old"
    elif 17 <= age <= 18:
        return "17-18 years old"
    elif age >= 19:
        return "19 and older"
    else:
        return "Not old enough to participate"


# With this function we charge the base fee of the meet
def calculate_base_fee():
    return 1000


# This function calculates the cost of the extraordinary events (15%
# discount if more than 3)
def extraordinary(num_events):
    cost = num_events * 300
    if num_events > 3:
        cost = cost * 0.85
    return cost


# To increase complexity in the usage of strings using .strip() and
# .split(), and capitalizes each word consistently
def format_text(text):
    words = text.strip().split()
    formatted = ""
    for i in range(len(words)):
        w = words[i]
        cap_word = w[0].upper() + w[1:].lower()
        if i == 0:
            formatted = cap_word
        else:
            formatted = formatted + " " + cap_word
    return formatted


# In this function we generate a type of ID using strings, giving the
# first 3 letters of the club-the initials of the swimmer name-the age of
# the swimmer.
def generate_swimmer_id(name, club, age):
    clean_club = club.replace(" ", "")
    club_code = clean_club[:3].upper()
    while len(club_code) < 3:
        club_code = club_code + "X"

    name_parts = name.split()
    initials = ""
    for part in name_parts:
        initials = initials + part[0].upper()

    return club_code + "-" + initials + "-" + str(age)


# Saves the data of the swimmers in a file with "w" (write).
# ALGORITHM:
# - Input: Two-dimensional matrix of registered swimmers (swimmatrixx) and
#   target file path (filename).
# - Process:
#   1. Open the target file in write ("w") mode.
#   2. Iterate through each swimmer row in swimmatrixx.
#   3. Join the list of extraordinary events into a single string separated
#      by ";" (or "None" if empty).
#   4. Concatenate all 8 fields of the swimmer separated by "|" and write
#      the formatted line into the file.
#   5. Close the file stream.
# - Output: Writes all swimmer records to disk (registrations.txt) and prints
#   a confirmation message in the console.
def save_to_file(swimmatrixx, filename):
    f = open(filename, "w")
    for row in swimmatrixx:
        # Aggregates the extraordinary events into a string separated with ;.
        events_str = "None"
        if len(row[5]) > 0:
            events_str = ""
            for i in range(len(row[5])):
                if i == 0:
                    events_str = row[5][i]
                else:
                    events_str = events_str + ";" + row[5][i]

        # Saves all the data of the swimmer separated with |, ex. name, age,
        # club, etc. and adds the ID.
        line = (
            row[0] + "|" +
            row[1] + "|" +
            str(row[2]) + "|" +
            row[3] + "|" +
            str(row[4]) + "|" +
            events_str + "|" +
            str(row[6]) + "|" +
            row[7] + "\n"
        )
        f.write(line)
    f.close()
    print("\nData successfully saved to", filename)


# Reads the file with "r" (read) and inserts the data into a matrix, also
# using strip() and split() to maintain clean data.
# ALGORITHM:
# - Input: Source file path (filename) containing pipe-delimited swimmer records.
# - Process:
#   1. Initialize an empty matrix (loaded_matrix) and open filename in read ("r") mode.
#   2. Read each line, strip whitespace, and split fields by "|".
#   3. Cast fields back to their original data types (age -> int, born_leap -> bool,
#      events -> list split by ";", total_payment -> float).
#   4. Append the reconstructed 8-element row into loaded_matrix and close the file.
# - Output: Returns loaded_matrix with all restored swimmer records and prints
#   the total number of loaded swimmers.
def load_from_file(filename):
    loaded_matrix = []
    f = open(filename, "r")
    for line in f:
        clean_line = line.strip()
        if len(clean_line) > 0:
            parts = clean_line.split("|")
            name = parts[0]
            club = parts[1]
            age = int(parts[2])
            cat = parts[3]
            born_leap = (parts[4] == "True")

            events = []
            if parts[5] != "None":
                events = parts[5].split(";")

            total_payment = float(parts[6])
            swimmer_id = parts[7]

            loaded_matrix.append(
                [
                    name,
                    club,
                    age,
                    cat,
                    born_leap,
                    events,
                    total_payment,
                    swimmer_id
                ]
            )
    f.close()
    print(f"\nLoaded {len(loaded_matrix)} swimmer(s) from {filename}.")
    return loaded_matrix


# This function works the matrix generating data for the clubs, saving the
# club names, swimmers from each club, and the money spent by each club,
# and with report_file export the club statistics into a file.
# ALGORITHM:
# - Input: Matrix of registered swimmers (swimmatrixx) and output report file
#   name (report_file).
# - Process:
#   1. Initialize parallel lists for unique clubs, swimmer counts, and total fees.
#   2. Loop through swimmatrixx; if the club already exists, increment its
#      swimmer count and accumulate its total payment; otherwise append a new club.
#   3. Build a summary matrix and render it in the console with tabulate.
#   4. Open report_file in write ("w") mode, write the club statistics, and close it.
# - Output: Prints the formatted Club Stats table in the console and exports
#   the plain-text report to meet_summary.txt.
def teamstats(swimmatrixx, report_file):
    clubs = []
    swimmersintheclub = []
    totalswimmers = []

    for row in swimmatrixx:
        teamname = row[1]
        totalpaid = row[6]

        if teamname in clubs:
            for i in range(len(clubs)):
                if clubs[i] == teamname:
                    swimmersintheclub[i] += 1
                    totalswimmers[i] += totalpaid
        else:
            clubs.append(teamname)
            swimmersintheclub.append(1)
            totalswimmers.append(totalpaid)

    # With the library tabulate, the club statistics were formatted into a
    # clean table.
    club_table = []
    for i in range(len(clubs)):
        club_table.append(
            [clubs[i], swimmersintheclub[i], f"${totalswimmers[i]}"])

    print("\n--- CLUB STATS ---")
    print(
        tabulate(
            club_table,
            headers=[
                "Club",
                "Swimmers",
                "Total Paid"],
            tablefmt="fancy_grid"))

    # Exports the club statistics to a summary text file
    f = open(report_file, "w")
    f.write("MEET REGISTRATION 2026 - CLUB REPORT\n")
    f.write("------------------------------------\n")
    for i in range(len(clubs)):
        f.write(
            f"Club: {
                clubs[i]} | Swimmers: {
                swimmersintheclub[i]} | Total paid: ${
                totalswimmers[i]}\n")
    f.close()
    print("\nClub report exported to", report_file)


# This function collects all swimmer data, validates the inputs with
# strip() to ensure that the user doesn´t leave any white spaces, and
# appends info to the matrix.
# ALGORITHM:
# - Input: Active swimmers matrix (swimmersmatrixxx) and interactive user inputs
#   (name, club, age, birth year, extraordinary events choice/count/names, and
#   loop continuation answer).
# - Process:
#   1. Display official meet events and start a registration loop while answer == "yes".
#   2. Read and normalize name and club via format_text(), and validate positive age.
#   3. Determine age category via category(age); stop registration immediately if age < 11.
#   4. Validate birth year (1910-2026) and check leap year status via is_leap_year().
#   5. If extraordinary events are requested, validate event count (1-15) and ensure
#      each event exists in AVAILABLE_EVENTS without duplicates.
#   6. Compute base fee, extraordinary fee (with 15% discount if > 3 events), total
#      payment, and generate a unique swimmer ID via generate_swimmer_id().
#   7. Append the 8-element swimmer record to swimmersmatrixxx.
# - Output: Updates swimmersmatrixxx in place with new swimmer records and prints
#   each swimmer's ID and itemized payment breakdown.
def register_swimmers(swimmersmatrixxx):
    print("\nAvailable events:")
    print("50 free, 100 free, 200 free, 400 free, 800 free, 1500 free,")
    print("50 fly, 100 fly, 200 fly, 50 back, 100 back, 200 back,")
    print("50 breastroke, 100 breastroke, 200 breastroke.")

    # With this while we can offer the user to add another swimmer
    seguirregistro = "yes"

    while seguirregistro == "yes":
        raw_name = input("\nInsert name: ").strip()
        while len(raw_name) == 0:
            print("Enter a name:")
            raw_name = input("Insert name: ").strip()
        name = format_text(raw_name)

        # Adding club to the registration so the code can run with many clubs
        raw_club = input("Insert club's name: ").strip()
        while len(raw_club) == 0:
            print("Insert a club's name:")
            raw_club = input("Insert club: ").strip()
        club = format_text(raw_club)

        # Use of while to make sure the user gives a positive number for age
        age = int(input("Age: "))
        while age <= 0:
            print("Only positive numbers will be accepted")
            age = int(input("Age: "))

        cat = category(age)
        print("Category:", cat)

        # Use of break to end the registration immediately when the swimmer is
        # 10 years or younger
        if cat == "Not old enough to participate":
            print(
                "You are not eligible for the competition. "
                "Returning to menu."
            )
            break

        # With this while we verify that the birth year the user gave is valid,
        # using the birth year of the oldest person alive and 2026
        birth_year = int(input("Birth year: "))
        while birth_year <= 1909 or birth_year > 2026:
            print("Please enter a valid birth year.")
            birth_year = int(input("Birth year: "))

        born_leap = is_leap_year(birth_year)
        print("Born in a leap year:", born_leap)

        # Ensures that the user only gives "yes" or "no".
        want_extra = input(
            "\nDo you want to add extraordinary events? (yes/no): "
        ).strip().lower()
        while want_extra != "yes" and want_extra != "no":
            print("Invalid answer. Please type 'yes' or 'no'.")
            want_extra = input(
                "Do you want to add extraordinary events? (yes/no): "
            ).strip().lower()

        # List for the extraordinary events.
        selected_events = []

        if want_extra == "yes":
            # Ensures that the number of events is positive and between 1 and
            # 15.
            extra_count = int(input("Number of extraordinary events (1-15): "))
            while extra_count <= 0 or extra_count > len(AVAILABLE_EVENTS):
                print("Please enter a valid number between 1 and 15.")
                extra_count = int(
                    input("Number of extraordinary events (1-15): "))

            for i in range(extra_count):
                event_name = input(
                    f"Enter name for extraordinary event #{i + 1}: "
                ).strip().lower()
                # Ensures that the event exists in AVAILABLE_EVENTS and is not
                # duplicated
                while (
                    event_name not in AVAILABLE_EVENTS
                    or event_name in selected_events
                ):
                    if event_name not in AVAILABLE_EVENTS:
                        print(
                            "Invalid event. Choose strictly from the "
                            "available events list."
                        )
                    else:
                        print(
                            "Event already selected for this swimmer. "
                            "Choose a different one."
                        )
                    event_name = input(
                        f"Enter name for extraordinary event #{i + 1}: "
                    ).strip().lower()
                selected_events.append(event_name)
        else:
            extra_count = 0

        # Calculate the cost for the swimmer.
        base = calculate_base_fee()
        extra_cost = extraordinary(extra_count)
        total_payment = base + extra_cost

        # Generate the swimmer ID and append it to the matrix.
        swimmer_id = generate_swimmer_id(name, club, age)
        swimmersdata = [
            name,
            club,
            age,
            cat,
            born_leap,
            selected_events,
            total_payment,
            swimmer_id]
        swimmersmatrixxx.append(swimmersdata)

        # Print the swimmer's data
        print("\n------ Swimmer data ------")
        print("Swimmer ID:", swimmer_id)
        print("Base registration fee:", base)
        print("Total price for extraordinary events:", extra_cost)
        print("Total to pay for", name, ":", total_payment)

        # Validates that the response is "yes" or "no".
        seguirregistro = input(
            "\nDo you want to add another swimmer? (yes/no): "
        ).strip().lower()
        while seguirregistro != "yes" and seguirregistro != "no":
            print("Invalid answer. Please type 'yes' or 'no'.")
            seguirregistro = input(
                "\nDo you want to add another swimmer? (yes/no): "
            ).strip().lower()


# Following the feedback, a function for the search_records was agregated,
# so the option 2 in the main can be used without crashing.
# ALGORITHM:
# - Input: Active swimmers matrix (swimmersmatrixxx) and a non-empty search
#   keyword (query) entered by the user.
# - Process:
#   1. Return early if swimmersmatrixxx is empty.
#   2. Read and normalize query using .strip().lower(), ensuring it is not blank.
#   3. Iterate over every row in swimmersmatrixxx and check case-insensitive
#      substring matches against name (row[0]), club (row[1]), ID (row[7]), and
#      each event inside row[5].
#   4. Format matching rows with comma-separated events and store them in results.
# - Output: Prints a fancy_grid table with all matching records (or a "No
#   coincidences found" message if results is empty).
def search_records(swimmersmatrixxx):
    if len(swimmersmatrixxx) == 0:
        print("\nNo swimmers registered yet.")
        return

    query = input(
        "\nEnter swimmer name, club, ID, or event to search: "
    ).strip().lower()
    while len(query) == 0:
        print("Search query cannot be empty.")
        query = input(
            "Enter swimmer name, club, ID, or event to search: "
        ).strip().lower()

    # It collects all the matching records and for each row in the matrix it
    # checks the name (row[0]), club (row[1]), and ID (row[7]).
    results = []
    for row in swimmersmatrixxx:
        name_lower = row[0].lower()
        club_lower = row[1].lower()
        id_lower = row[7].lower()

        # Checks if the search text matches any of the swimmer's registered
        # events
        event_match = False
        for ev in row[5]:
            if query in ev.lower():
                event_match = True

        if (query in name_lower) or (query in club_lower) or (
                query in id_lower) or event_match:
            eventstring = ""
            if len(row[5]) > 0:
                for j in range(len(row[5])):
                    if j == 0:
                        eventstring = row[5][j]
                    else:
                        eventstring = eventstring + ", " + row[5][j]
            else:
                eventstring = "None"
            results.append([row[7], row[0], row[1], row[3],
                           eventstring, f"${row[6]}"])

    print("\n--- Search Results ---")
    if len(results) == 0:
        print("No coincidences found for:", query)
    else:
        print(
            tabulate(
                results,
                headers=[
                    "ID",
                    "Name",
                    "Club",
                    "Category",
                    "Events",
                    "Total"],
                tablefmt="fancy_grid"))


# It shows the registration summary and at the end it calls teamstats() to
# generate the club report.
# ALGORITHM:
# - Input: Active swimmers matrix (swimmersmatrixxx).
# - Process:
#   1. Return early if swimmersmatrixxx is empty.
#   2. Iterate through all swimmers to accumulate total_income, count leap-year
#      athletes, and format event lists into summary_table rows.
#   3. Print the full registration table with tabulate and compute averageincome.
#   4. Invoke teamstats(swimmersmatrixxx, "meet_summary.txt") for per-club totals.
# - Output: Displays the full registration summary table, aggregate financial
#   metrics, club statistics table, and exports meet_summary.txt.
def show_summary(swimmersmatrixxx):
    if len(swimmersmatrixxx) == 0:
        print("\nNo swimmers registered to display summary.")
        return

    print("\n--- FINAL REGISTRATION SUMMARY ---")

    total_income = 0
    leap_year_count = 0
# With this summary matrix we can display all registered swimmers cleanly
# using the library imported'tabulate'.
    summary_table = []

    for i in range(len(swimmersmatrixxx)):
        row = swimmersmatrixxx[i]
        name = row[0]
        club = row[1]
        cat = row[3]
        leap = row[4]
        events = row[5]
        total = row[6]
        swimmer_id = row[7]

        total_income = total_income + total
        if leap:
            leap_year_count += 1

        eventstring = ""
        if len(events) > 0:
            for j in range(len(events)):
                if j == 0:
                    eventstring = events[j]
                else:
                    eventstring = eventstring + ", " + events[j]
        else:
            eventstring = "None"

        summary_table.append(
            [i + 1, swimmer_id, name, club, cat, eventstring, f"${total}"])

    print(
        tabulate(
            summary_table,
            headers=[
                "#",
                "ID",
                "Name",
                "Club",
                "Category",
                "Extra Events",
                "Total"],
            tablefmt="fancy_grid"))

    averageincome = total_income / len(swimmersmatrixxx)

    print("\n-------------------------------")
    print("Swimmers registered:", len(swimmersmatrixxx))
    print("Total:", total_income, "pesos")
    print("Average payment per swimmer:", averageincome, "pesos")
    print("Swimmers born in leap years:", leap_year_count)

    teamstats(swimmersmatrixxx, "meet_summary.txt")


# Main function to control the menu.
# ALGORITHM:
# - Input: Interactive menu selections ("1" through "6") and load confirmations
#   ("yes"/"no") entered by the user.
# - Process:
#   1. Initialize an empty swimmersmatrixxx, target filename ("registrations.txt"),
#      and the boolean guard file_saved = False.
#   2. Loop continuously until option == "6", displaying the 6 menu choices.
#   3. Dispatch execution to register_swimmers(), search_records(), show_summary(),
#      save_to_file() (setting file_saved = True), or load_from_file() (only if
#      file_saved is True and user confirms).
# - Output: Orchestrates the entire CLI session and terminates cleanly upon
#   selecting option "6".
def main():
    swimmersmatrixxx = []
    filename = "registrations.txt"
    # With this boolean, we can verify if the file has been already saved
    # before trying to load it.
    file_saved = False

    print("\n===============================")
    print("    MEET REGISTRATION 2026     ")
    print("===============================")

    option = ""
    while option != "6":
        print("\n--- MAIN MENU ---")
        print("1. Register swimmers")
        print("2. Search swimmer / club / event")
        print("3. View registration summary & club stats")
        print("4. Save registrations to file")
        print("5. Load registrations from file")
        print("6. Exit")

        option = input("Select an option (1-6): ").strip()

        if option == "1":
            register_swimmers(swimmersmatrixxx)
        elif option == "2":
            search_records(swimmersmatrixxx)
        elif option == "3":
            show_summary(swimmersmatrixxx)
        elif option == "4":
            if len(swimmersmatrixxx) > 0:
                save_to_file(swimmersmatrixxx, filename)
                file_saved = True
            else:
                print(
                    "\nNothing to save. "
                    "Register at least one swimmer first."
                )
        elif option == "5":
            # Checks if a file has already been saved before trying to load it.
            if not file_saved:
                print(
                    "\nNo saved file found yet. Please save registrations "
                    "(option 4) before loading."
                )
            else:
                confirm = input(
                    "Load data from 'registrations.txt'? (yes/no): "
                ).strip().lower()
                if confirm == "yes":
                    swimmersmatrixxx = load_from_file(filename)
        elif option == "6":
            print("\nExiting MEET REGISTRATION 2026. Goodbye!")
        else:
            print("\nInvalid option. Please choose a number from 1 to 6.")


main()


          
    


