SwimMeetRegistration

In any competition, regardless of the sport, all participants must be registered. In large-scale events, processing a high number of competitors manually can be extremely difficult and exhausting, as many factors must be taken into account—such as registration fees, specific events, club organization, age-group management, and the handling of errors or exceptions (e.g., minimum age requirements, duplicate event entries, or maximum event limits).

This project addresses the registration process for a swimming competition.

Swimming competitions are events where swimmers compete across various disciplines (butterfly, backstroke, breaststroke, freestyle) and distances (50, 100, 200, 400, 800, and 1500 meters)

"Swim Meet Registration" is a program that simulates the entire process of registration in a swimming competition, everything that goes on behind the scenes of a competition. It collects information on each swimmer (name, age, events,club, fees, etc.) and organizes their registration among the large pool of entrants.

This project is very interesting because organizing a competition involves more than just registering athletes; it entails gathering, processing, and coordinating many people within the competition schedule and for that, there is nothing better than a program or software that streamlines the entire process.

The main purpose of this project is to simulate a real-life problem or system in order to learn how it works and understand the underlying processes involved, while simultaneously applying lessons learned in programming classes.

The program includes the following options in its menu.

1.	Register swimmers
2.	Search swimmer / club / events
3.	View registration summary and club stats
4.	Save registrations to file
5.	Load registrations from file
6.	Exit

The key features that the program include are:

Automatic age-based categorization: The program automatically assigns swimmers to the appropriate category based on their age. It also prevents the registration of swimmers who do not meet the minimum age requirement for the competition and accounts for leap years.

Input validation: The program removes unnecessary whitespace, validates birth years, prevents the registration of non-existent events, and includes error-handling mechanisms.

Fee management: A base fee of $1,000 is applied, with an additional charge of $300 for each extra event; a 15% discount is automatically applied when a swimmer registers for 4 or more events.

ID generation: Each swimmer is assigned a unique ID, created by combining the first three letters of their club, their initials, and their age.

Multi-criteria search: Users can perform partial searches by swimmer name, club name, ID, or registered events; the program then displays the swimmer along with all their relevant statistics.

Exportable reports: A final summary report containing all registration data and statistics can be exported.

Summarized General Algorithm:

Input:
1.	Menu options (1-6)
2. Registration details (name,club,age,year of birth, extra events yes/no, num of events, name of events)
3. Search query (name, club, ID, event)
4. Save and load decision (yes/no)
   
Process
5. Initialize the registration matrix for each swimmer and display the menu until option 6 (exit) is reached.
6. Validate all inputs to prevent errors, assign categories, account for leap years, calculate fees—including any applicable discounts—and generate the ID.
7.Search for records and calculate financial totals overall and by club.
8. Save the record, send it back to the matrix along with all the swimmers, and save the record to a text file.
    
Output:
9. Unique ID of each swimmer along with their purchase summary.
10.Tables with the registration results (club stats, registration summary and search results)
11.The generated text files (registrations.txt and meet_summary.txt).
