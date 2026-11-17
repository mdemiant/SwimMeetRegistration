# Official list of events in the meet
AVAILABLE_EVENTS = [
    "50 free", "100 free", "200 free", "400 free", "800 free", "1500 free",
    "50 fly", "100 fly", "200 fly",
    "50 back", "100 back", "200 back",
    "50 breastroke", "100 breastroke", "200 breastroke"
]


# With this function we can determine if the year the user was born is a leap year or not, by dividing the year and checking if it has residue or not
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


# With this function we can categorize the age of the user
# Returns a message when the swimmer is under 11 years old so the registration stops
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


# This function calculates the cost of the extraordinary events (15% discount if more than 3)
def extraordinary(num_events):
    cost = num_events * 300
    if num_events > 3:
        cost = cost * 0.85
    return cost


# To increase complexity in the usage of strings using .strip() and .split(), and capitalizes each word consistently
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


# In this function we generate a type of ID using strings, giving the first 3 letters of the club-the initials of the swimmer name-the age of the swimmer.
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


# It saves the data of the swimmer in a file with "w" (write).
def save_to_file(swimmatrixx, filename):
    f = open(filename, "w")
    for row in swimmatrixx:
        # It agregates the extraordinary events into a string separated with ;.
        events_str = "None"
        if len(row[5]) > 0:
            events_str = ""
            for i in range(len(row[5])):
                if i == 0:
                    events_str = row[5][i]
                else:
                    events_str = events_str + ";" + row[5][i]

        # It saves all the data of the swimmer separated with |, ex. name, age, club, etc. and agregates the ID.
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


# Reads the file with "r" (read) and inserts the data into a matrix, also using strip() and split() to mantain clean the data.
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

            loaded_matrix.append([name, club, age, cat, born_leap, events, total_payment, swimmer_id])
    f.close()
    return loaded_matrix


# This function works the matrix generating data for the clubs, saving the club names, swimmers from each club, and the money spent by each club, and with the function "report_file" export the club statistics into a file.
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

    # For the looks and to print the info of the clubs
    print("\n--------------------------------")
    print("           Club stats           ")
    print("--------------------------------")
    for i in range(len(clubs)):
        print(f"Club: {clubs[i]} | Swimmers: {swimmersintheclub[i]} | Total paid: ${totalswimmers[i]}")

    # Exports the club statistics to a summary text file
    f = open(report_file, "w")
    f.write("MEET REGISTRATION 2026 - CLUB REPORT\n")
    f.write("------------------------------------\n")
    for i in range(len(clubs)):
        f.write(f"Club: {clubs[i]} | Swimmers: {swimmersintheclub[i]} | Total paid: ${totalswimmers[i]}\n")
    f.close()
    print("\nClub report exported to", report_file)


# This function was make to make the code more organized and validate the inputs with strip() to ensure that the user doesn´t leave any white spaces, in this function all the data of the swimmer is asked and saved in the matrix instead of in the main function.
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

        # Use of nested loop to make sure the user gives a positive number for age
        age = int(input("Age: "))
        while age <= 0:
            print("Only positive numbers will be accepted")
            age = int(input("Age: "))

        cat = category(age)
        print("Category:", cat)

        # Use of break to end the registration immediately when the swimmer is 10 years or younger
        if cat == "Not old enough to participate":
            print("You are not eligible for the competition. Returning to menu.")
            break

        # With this while we verify that the birth year the user gave is valid, using the birth year of the oldest person alive and the current year
        birth_year = int(input("Birth year: "))
        while birth_year <= 1909 or birth_year > 2026:
            print("Please enter a valid birth year.")
            birth_year = int(input("Birth year: "))

        born_leap = is_leap_year(birth_year)
        print("Born in a leap year:", born_leap)

        # It ensures that the user only gives a "yes" or "no".
        want_extra = input("\nDo you want to add extraordinary events? (yes/no): ").strip().lower()
        while want_extra != "yes" and want_extra != "no":
            print("Invalid answer. Please type 'yes' or 'no'.")
            want_extra = input("Do you want to add extraordinary events? (yes/no): ").strip().lower()

        # List for the extraordinary events.
        selected_events = []

        if want_extra == "yes":
            # It ensures that the number of events is positive and between 1 and 15 (the limit of the extr. events).
            extra_count = int(input("Number of extraordinary events (1-15): "))
            while extra_count <= 0 or extra_count > len(AVAILABLE_EVENTS):
                print("Please enter a valid number between 1 and 15.")
                extra_count = int(input("Number of extraordinary events (1-15): "))

            for i in range(extra_count):
                event_name = input(f"Enter name for extraordinary event #{i + 1}: ").strip().lower()
                # This ensures that the event exists in the official list of events (AVAILABLE_EVENTS) and is not duplicated
                while event_name not in AVAILABLE_EVENTS or event_name in selected_events:
                    if event_name not in AVAILABLE_EVENTS:
                        print("Invalid event. Choose strictly from the available events list.")
                    else:
                        print("Event already selected for this swimmer. Choose a different one.")
                    event_name = input(f"Enter name for extraordinary event #{i + 1}: ").strip().lower()
                selected_events.append(event_name)
        else:
            extra_count = 0

        # We calculate the cost for the swimmer.
        base = calculate_base_fee()
        extra_cost = extraordinary(extra_count)
        total_payment = base + extra_cost

        # It gives the swimmer ID and appends it to the matrix.
        swimmer_id = generate_swimmer_id(name, club, age)
        swimmersdata = [name, club, age, cat, born_leap, selected_events, total_payment, swimmer_id]
        swimmersmatrixxx.append(swimmersdata)

        # For the looks and to print the swimmer's data
        print("\n------ Swimmer data ------")
        print("Swimmer ID:", swimmer_id)
        print("Base registration fee:", base)
        print("Total price for extraordinary events:", extra_cost)
        print("Total to pay for", name, ":", total_payment)

        # Validates that the response is still "yes" or "no".
        seguirregistro = input("\nDo you want to add another swimmer? (yes/no): ").strip().lower()
        while seguirregistro != "yes" and seguirregistro != "no":
            print("Invalid answer. Please type 'yes' or 'no'.")
            seguirregistro = input("Do you want to add another swimmer? (yes/no): ").strip().lower()


#This function gives the user the option in the menu to search for a swimmer with the name, club, ID, event.
    if len(swimmersmatrixxx) == 0:
        print("\nNo swimmers registered yet.")
        return

    query = input("\nEnter swimmer name, club, ID, or event to search: ").strip().lower()
    while len(query) == 0:
        print("Search query cannot be empty.")
        query = input("Enter swimmer name, club, ID, or event to search: ").strip().lower()

    found_count = 0
    print("\n--- Search Results ---")
    for row in swimmersmatrixxx:
        name_lower = row[0].lower()
        club_lower = row[1].lower()
        id_lower = row[7].lower()

        # Checks if the search text matches any of the swimmer's registered events
        event_match = False
        for ev in row[5]:
            if query in ev.lower():
                event_match = True

        if (query in name_lower) or (query in club_lower) or (query in id_lower) or event_match:
            found_count += 1
            print(f"[{row[7]}] {row[0]} | Club: {row[1]} | Cat: {row[3]} | Events: {row[5]} | Total: ${row[6]}")

    if found_count == 0:
        print("No coincidencies found for:", query)


# With this function we give the summary of the registration with the matrix and adding the looks(making it look preetier with lines) and to keep it out of the main.
def show_summary(swimmersmatrixxx):
    if len(swimmersmatrixxx) == 0:
        print("\nNo swimmers registered to display summary.")
        return

    print("\n-------------------------------")
    print("   FINAL REGISTRATION SUMMARY  ")
    print("-------------------------------")

    total_income = 0
    leap_year_count = 0

    #This loop helps to registrate the data of each swimmer.
    for i in range(len(swimmersmatrixxx)):
        row = swimmersmatrixxx[i]
        name = row[0]
        club = row[1]
        leap = row[4]
        events = row[5]
        total = row[6]
        swimmer_id = row[7]

        total_income = total_income + total
        if leap:
            leap_year_count += 1

        # Use of strings (also changing x to i in the whole code) because it started giving erros for confusions.
        eventstring = ""
        if len(events) > 0:
            for j in range(len(events)):
                if j == 0:
                    eventstring = events[j]
                else:
                    eventstring = eventstring + ", " + events[j]
        else:
            eventstring = "None"

        print(f"{i + 1}. [{swimmer_id}] {name} ({club}) - Total: ${total} | Extraordinary events: {eventstring}")

    averageincome = total_income / len(swimmersmatrixxx)

    print("\n-------------------------------")
    print("Swimmers registered:", len(swimmersmatrixxx))
    print("Total:", total_income, "pesos")
    print("Average payment per swimmer:", averageincome, "pesos")
    print("Swimmers born in leap years:", leap_year_count)

    teamstats(swimmersmatrixxx, "meet_summary.txt")

# The main f(x) was changed to only have the menu with the options to make it more organized.
def main():
    swimmersmatrixxx = []
    filename = "registrations.txt"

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
            else:
                print("\nNothing to save. Register at least one swimmer first.")
        elif option == "5":
            confirm = input("Make sure 'registrations.txt' exists in your folder. Load now? (yes/no): ").strip().lower()
            if confirm == "yes":
                swimmersmatrixxx = load_from_file(filename)
                print(f"\nLoaded {len(swimmersmatrixxx)} swimmer(s) from {filename}.")
        elif option == "6":
            print("\nExiting MEET REGISTRATION 2026. Goodbye!")
        else:
            print("\nInvalid option. Please choose a number from 1 to 6.")


main()
