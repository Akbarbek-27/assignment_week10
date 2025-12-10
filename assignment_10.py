# You manage a movie theater. You have a list of ticket sales from different showtimes. You need to group the sales by Movie Title and calculate the Total Tickets Sold for each movie to decide which ones to keep showing next week.

# Requirements:

# Create a function organize_sales(ticket_log):
# Input: A list of strings. Format: "MovieTitle::ShowTime::TicketsSold".
# Logic: Parse the list and build a dictionary:
# Key: MovieTitle (String)
# Value: A List of Tuples, where each tuple is (ShowTime, TicketsSold).
# Return: The dictionary.
# Create a function calculate_box_office(cinema_dict):
# Input: The dictionary from step 1.
# Logic: Loop through each movie. Sum the tickets sold from all showtimes in that movie’s list.
# Output: Print the Movie Title and the Total Tickets.
# Testing Inputs (Copy this into your code):

# ticket_log = [
#     "Avatar::10:00AM::50",
#     "Titanic::11:00AM::30",
#     "Avatar::2:00PM::100",
#     "StarWars::1:00PM::80",
#     "Titanic::4:00PM::40",
#     "StarWars::5:00PM::120"
# ]
# Expected Output:

# Avatar: 150 tickets sold
# Titanic: 70 tickets sold
# StarWars: 200 tickets sold
def organize_sales(ticket_log):
    movies = {}
    for ticket in ticket_log:
        ticket = ticket.split("::")
        key = ticket[0]
        value = ticket[1],ticket[2]
        if key not in movies:
            movies[key] = [value]
        else:
            movies[key].append((value))
    return movies
def calculate_box_office(cinema_dict):
    for cinema, tickets in cinema_dict.items():
        total = 0
        for time,num_ticket in tickets:
            total += int(num_ticket)
        print(f'{cinema}: {total} tickets sold')
ticket_log = [
    "Avatar::10:00AM::50",
    "Titanic::11:00AM::30",
    "Avatar::2:00PM::100",
    "StarWars::1:00PM::80",
    "Titanic::4:00PM::40",
    "StarWars::5:00PM::120"
]
cinema_dict = organize_sales(ticket_log)
calculate_box_office(cinema_dict)