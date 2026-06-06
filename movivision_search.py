#-----Statement of Authorship----------------------------------------#
#
# This is an individual assessment task for QUT's teaching unit
# IFB104, "Building IT Systems". By submitting
# this code I agree that it represents my own work. I am aware of
# the University rule that a student must not act in a manner
# which constitutes academic dishonesty as stated and explained
# in QUT's Manual of Policies and Procedures, Section C/5.3
# "Academic Integrity" and Section E/2.1 "Student Code of Conduct".
#
# Put your student number here as an integer and your name as a
# character string:
#
student_number = 12368181
student_name = "Aryan Vijay Anand"
#
# NB: All files submitted for this assessable task will be subjected
# to automated plagiarism analysis using a tool such as the Measure
# of Software Similarity (http://theory.stanford.edu/~aiken/moss/).
#
#--------------------------------------------------------------------#


#-----Assessment Task 2 Description----------------------------------#
#
#  In this assessment you will combine your knowledge of Python
#  programming, and Graphical User Interface design to produce
#  a robust, interactive "app" that allows user to view 
#  data from a data source.
#
#  See the client's briefings accompanying this file for full
#  details.
#
#  Note that this assessable assignment is in multiple parts,
#  simulating incremental release of instructions by a paying
#  "client".  This single template file will be used for all parts,
#  together with some non-Python support files.
#
#--------------------------------------------------------------------#

#-----Set up---------------------------------------------------------#

# This section imports standard Python 3 modules sufficient to
# complete this assignment.  Don't change any of the code in this
# section, but you are free to import other Python 3 modules
# to support your solution, provided they are standard ones that
# are already supplied by default as part of a normal Python/IDLE
# installation.
#
# However, you may NOT use any Python modules that need to be
# downloaded and installed separately, such as "Beautiful Soup" or
# "Pillow", because the markers will not have access to such modules
# and will not be able to run your code.  Only modules that are part
# of a standard Python 3 installation may be used.

# A function for exiting the program immediately (renamed
# because "exit" is already a standard Python function).
from sys import exit as abort

# Some standard Tkinter functions.  [You WILL need to use
# SOME of these functions in your solution.]  You may also
# import other widgets from the "tkinter" module, provided they
# are standard ones and don't need to be downloaded and installed
# separately.  (NB: Although you can import individual widgets
# from the "tkinter.tkk" module, DON'T import ALL of them
# using a "*" wildcard because the "tkinter.tkk" module
# includes alternative versions of standard widgets
# like "Label" which leads to confusion.  If you want to use
# a widget from the tkinter.ttk module name it explicitly,
# as is done below for the progress bar widget.)
from tkinter import *
from tkinter.scrolledtext import ScrolledText
from tkinter.ttk import Progressbar

# Functions for finding occurrences of a pattern defined
# via a regular expression.  [You do not necessarily need to
# use these functions in your solution, because the problem
# may be solvable with the string "find" function, but it will
# be difficult to produce a concise and robust solution
# without using regular expressions.]
from re import *

# All the standard SQLite database functions.  [You WILL need
# to use some of these in your solution.]
from sqlite3 import *


#-----Validity Check-------------------------------------------------#
#
# This section confirms that the student has declared their
# authorship.  You must NOT change any of the code below.
#

if not isinstance(student_number, int):
    print('\nUnable to run: No student number supplied',
          '(must be an integer)\n')
    abort()
if not isinstance(student_name, str):
    print('\nUnable to run: No student name supplied',
          '(must be a character string)\n')
    abort()
#--------------------------------------------------------------------#

main_window = Tk()
main_window.title("MoviVision Media Movie Search")
main_window.geometry("600x600")   
main_window.resizable(True,True)

#-----Student's Solution---------------------------------------------#
# Put your solution below.
# As a starting point, you should consider defining functions for:
# - Cleaning Text
# - Searching Movies
# - Displaying Movie Details
# - Interface Setup for Application Branding
# - Interface Setup for Search Input
# - Interface Setup for Status Label(s)
# - Interface Setup for the Search Results area
# - Interface Setup for the Movie Details area

#Background
main_window.configure(bg="lightblue")

def search(search_term):
    
    #Connects movie database to the python file
    connection = connect('movies.db')
    cursor = connection.cursor()
    
    #Gets movie titles, actor names, director names, and descriptions by joining related tables
    if not search_term or not search_term.strip():
        query = '''
            SELECT movies.title, actors.full_name, directors.full_name, movies.description
            FROM movies
            LEFT JOIN castings ON movies.movie_id = castings.movie_id
            LEFT JOIN actors ON castings.actor_id = actors.actor_id
            LEFT JOIN direction ON movies.movie_id = direction.movie_id
            LEFT JOIN directors ON direction.director_id = directors.director_id
            GROUP BY movies.movie_id
        '''
        cursor.execute(query)
        
    else:
        
        #Searches for movies by matching a keyword in the title, actor name, director name, or description
        search_pattern = ('%' + search_term.lower() + '%')
        query = '''
            SELECT movies.title, actors.full_name, directors.full_name, movies.description
            FROM movies
            LEFT JOIN castings ON movies.movie_id = castings.movie_id
            LEFT JOIN actors ON castings.actor_id = actors.actor_id
            LEFT JOIN direction ON movies.movie_id = direction.movie_id
            LEFT JOIN directors ON direction.director_id = directors.director_id
            WHERE lower(movies.title) LIKE ?
               OR lower(actors.full_name) LIKE ?
               OR lower(directors.full_name) LIKE ?
               OR lower(movies.description) LIKE ?
            GROUP BY movies.movie_id
        '''
        
        #Executes SQL query
        cursor.execute(query, (search_pattern, search_pattern, search_pattern, search_pattern))
    
    #Gets the data from the executed query
    rows = cursor.fetchall()
    
    #Stops database connection
    connection.close()
    results = []

    for row in rows:
        #Sorts the database into categories
        title, actor, director, description = row

        #Adds the new cleaned data to the results
        results.append({'title': clean(title) if title else '','lead_actor': clean(actor) if actor else '','director': clean(director) if director else '','synopsis': clean(description) if description else ''})
    return results

def clean(data):
    #Replaces HTML tags with correct symbol/character  
    clean_data = data.replace('&amp;', '&')
    clean_data = clean_data.replace('&lt;', '<')
    clean_data = clean_data.replace('&gt;', '>')
    clean_data = clean_data.replace('&quot;', '"')
    clean_data = clean_data.replace('&#39;', "'")
    clean_data = clean_data.replace('&nbsp;', ' ')
    
    #uses regex to remove HTML tags
    clean_data = sub(r'<[^>]+>', '', clean_data)
    clean_data = sub(r'\s+', ' ', clean_data)
    
    return clean_data.strip()

def run_search():
    #Retrieve the user's search input, find matching movies, clear the listbox, and display the results.
    search_term = search_box.get()
    results = search(search_term)
    search_results.delete(0, END)
    
    for movie in results:
            
        search_results.insert(END, movie["title"])

    #Changes the search status showing the amount of movies found
    if len(results) == 0:
        search_status.config(text = "Number of results: No movies found.")
            
    elif len(results) == 1:
         search_status.config(text = "Number of results: 1 movie found.")
            
    else:
        search_status.config(text = "Number of results: " + str(len(results)) + " movies found.")

    #Clears the Detail Box
    detail_text.config(state = "normal")
    detail_text.delete("1.0", END)
    detail_text.config(state = "disabled")
    search_box.results = results

def movie_details(movie):

    #Cleans out Details Box and allows it to be edited
    detail_text.config(state="normal")
    detail_text.delete("1.0", END)

    #Formats the Details Box
    movie_info = ("Title: " + movie['title'] + "\nLead Actor: " + movie['lead_actor'] + "\nDirector: " + movie['director'] + "\nSynopsis: " + movie['synopsis'] + "\n")

    #inserts text into Details Box
    detail_text.insert(END, movie_info)

    #Stops details from being edited
    detail_text.config(state = "disabled")
            
def movie_selected(event):

    #Gets the index of the currently selected movie in the listbox
    selected_indices = search_results.curselection()

    if selected_indices:
        selected_index = selected_indices[0]
        
        #Gets the movie title at the selected index in the listbox
        selected_title = search_results.get(selected_index)
        results = search_box.results
        
        #Finds the movie matching the title
        for movie in results:
            
            if movie["title"] == selected_title:
                movie_details(movie)

                break            
#Heading
heading = Frame(main_window)
heading.pack(pady = 0)
heading.pack()

#Movision Media Title
title = Label(heading, text = "MoviVision Media", font = ('Arial', 34), bg = "lightblue")
title.pack(side = 'right')

#Logo Image
logo_image = PhotoImage(file = "movie.png")
logo_label = Label(heading, image = logo_image, bg = "lightblue")
logo_label.pack(side = 'left')

#Search Bar Frame
search_bar = Frame(main_window, bg = "lightblue")
search_bar.pack()

#Search Button
search_button = Button (search_bar, text = 'Search', font = ('Arial', 12), height = 1, width = 10, bg = 'white', fg = 'black', command = run_search) #runs function
search_button.pack(side = 'right')

#Search Bar
search_box = Entry(search_bar, font = ('Arial', 16), justify = 'center', width = 35)
search_box.pack(padx = 0)

#Search status
search_status = Label(main_window, text="Enter a search term to find movies.", font=("Arial", 12), bg = "lightblue")
search_status.pack(pady=10)

#Search Results Frame
results_frame = Frame(main_window)
results_frame.pack(pady = 10)
results_frame.pack()

#Search Results Box
search_results = Listbox(results_frame, font=("Arial", 11), height=10, width = 55, selectbackground="blue", selectforeground="white",activestyle="none")
search_results.pack(side = 'left')
search_results.bind("<<ListboxSelect>>", (movie_selected))
search_box.focus()

#Results Scrollbar
search_scrollbar = Scrollbar(results_frame, orient="vertical", command=search_results.yview)
search_scrollbar.pack(side = 'right', fill= 'y')
search_results.config(yscrollcommand=search_scrollbar.set)

#Movie Details Frame
details_frame = Frame(main_window)
details_frame.pack(pady = 15)
details_frame.pack()

#Detail_Text
detail_text = Text(details_frame, wrap = "word", font = ("Arial", 11), bg = "white", relief = "flat", height = 10, width = 55, padx = 3, pady = 2)
detail_text.pack(side = "left")

#Details Scrollbar
detail_scrollbar = Scrollbar(details_frame, orient="vertical", command = detail_text.yview)
detail_scrollbar.pack(side = 'right', fill= 'y')
detail_text.config(yscrollcommand=detail_scrollbar.set)



main_window.mainloop()
