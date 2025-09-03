
#-----Statement of Authorship----------------------------------------#
#
#  This is an individual assessment item for QUT's teaching unit
#  IFB104, "Building IT Systems", Semester 1, 2024.  By submitting
#  this code I agree that it represents my own work.  I am aware of
#  the University rule that a student must not act in a manner
#  which constitutes academic dishonesty as stated and explained
#  in QUT's Manual of Policies and Procedures, Section C/5.3
#  "Academic Integrity" and Section E/2.1 "Student Code of Conduct".
#
#  Put your student number here as an integer and your name as a
#  character string:
#
student_number = 11974737
student_name   = "Callum Nardone"
#
#  NB: Files submitted without a completed copy of this statement
#  will not be marked.  All files submitted will be subjected to
#  software plagiarism analysis using the MoSS system
#  (http://theory.stanford.edu/~aiken/moss/).
#
#--------------------------------------------------------------------#



#-----Assessment Task 2 Description----------------------------------#
#
#  In this assessment task you will combine your knowledge of Python
#  programming, HTML-style mark-up languages, pattern matching,
#  database management, and Graphical User Interface design to produce
#  a robust, interactive "app" that allows its user to view and save
#  data from multiple online sources.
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
#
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

# A function for opening a web document given its URL.
# [You WILL need to use this function in your solution,
# either directly or via the "download" function below.]
from urllib.request import urlopen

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

# A function for displaying a web document in the host
# operating system's default web browser (renamed to
# distinguish it from the built-in "open" function for
# opening local files).  [You WILL need to use this function
# in your solution.]
from webbrowser import open as urldisplay

# All the standard SQLite database functions.  [You WILL need
# to use some of these in your solution.]
from sqlite3 import *

#
#--------------------------------------------------------------------#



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

#
#--------------------------------------------------------------------#



#-----Supplied Function----------------------------------------------#
#
# Below is a function you can use in your solution if you find it
# helpful.  You are not required to use this function, but it may
# save you some effort.  Feel free to modify the function or copy
# parts of it into your own code.
#

# A function to download and save a web document.  The function
# returns the downloaded document as a character string and
# optionally saves it as a local file.  If the attempted download
# fails, an error message is written to the shell window and the
# special value None is returned.  However, the root cause of the
# problem is not always easy to diagnose, depending on the quality
# of the response returned by the web server, so the error
# messages generated by the function below are indicative only.
#
# Parameters:
# * url - The address of the web page you want to download.
# * target_filename - Name of the file to be saved (if any).
# * filename_extension - Extension for the target file, usually
#      "html" for an HTML document or "xhtml" for an XML
#      document.
# * save_file - A file is saved only if this is True. WARNING:
#      The function will silently overwrite the target file
#      if it already exists!
# * char_set - The character set used by the web page, which is
#      usually Unicode UTF-8, although some web pages use other
#      character sets.
# * incognito - If this parameter is True the Python program will
#      try to hide its identity from the web server. This can
#      sometimes be used to prevent the server from blocking access
#      to Python programs. However we discourage using this
#      option as it is both unreliable and unethical to
#      override the wishes of the web document provider!
#
def download(url = 'http://www.wikipedia.org/',
             target_filename = 'downloaded_document',
             filename_extension = 'html',
             save_file = True,
             char_set = 'UTF-8',
             incognito = False):

    # Import the function for opening online documents and
    # the class for creating requests
    from urllib.request import urlopen, Request

    # Import an exception sometimes raised when a web server
    # denies access to a document
    from urllib.error import HTTPError

    # Import an exception raised when a web document cannot
    # be downloaded due to some communication error
    from urllib.error import URLError

    # Open the web document for reading (and make a "best
    # guess" about why if the attempt fails, which may or
    # may not be the correct explanation depending on how
    # well behaved the web server is!)
    try:
        if incognito:
            # Pretend to be a web browser instead of
            # a Python script (not recommended!)
            request = Request(url)
            request.add_header('User-Agent',
                               'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; ' + \
                               'rv:91.0; ADSSO) Gecko/20100101 Firefox/91.0')
            print("Warning - Request to server does not reveal client's true identity.")
            print("          Use this option only if absolutely necessary!\n")
        else:
            # Behave ethically
            request = url
        web_page = urlopen(request)
    except ValueError as message: # probably a syntax error
        print(f"\nCannot find requested document '{url}'")
        print(f"Error message was: {message}\n")
        return None
    except HTTPError as message: # possibly an authorisation problem
        print(f"\nAccess denied to document at URL '{url}'")
        print(f"Error message was: {message}\n")
        return None
    except URLError as message: # probably the wrong server address
        print(f"\nCannot access web server at URL '{url}'")
        print(f"Error message was: {message}\n")
        return None
    except Exception as message: # something entirely unexpected
        print("\nSomething went wrong when trying to download " + \
              f"the document at URL '{str(url)}'")
        print(f"Error message was: {message}\n")
        return None

    # Read the contents as a character string
    try:
        web_page_contents = web_page.read().decode(char_set)
    except UnicodeDecodeError as message:
        print("\nUnable to decode document from URL " + \
              f"'{url}' as '{char_set}' characters")
        print(f"Error message was: {message}\n")
        return None
    except Exception as message:
        print("\nSomething went wrong when trying to decode " + \
              f"the document from URL '{url}'")
        print(f"Error message was: {message}\n")
        return None

    # Optionally write the contents to a local text file
    # (silently overwriting the file if it already exists!)
    if save_file:
        try:
            text_file = open(f'{target_filename}.{filename_extension}',
                             'w', encoding = char_set)
            text_file.write(web_page_contents)
            text_file.close()
        except Exception as message:
            print(f"\nUnable to write to file '{target_filename}'")
            print(f"Error message was: {message}\n")

    # Return the downloaded document to the caller
    return web_page_contents

#
#--------------------------------------------------------------------#



#-----Student's Solution---------------------------------------------#
#
# Put your solution below.
#

# Setup the sqlite database
connection = connect('reliability_ratings.db')
cursor = connection.cursor()

# Create the table if it doesn't exist
cursor.execute('CREATE TABLE IF NOT EXISTS ratings (news_source TEXT, headline TEXT, dateline TEXT, rating TEXT)')

# Create the main window
main_window = Tk()

# Your code goes here
# Allows an image to be uploaded
#from PIL import Image, ImageTk
# Gives the window a title
main_window.title("Elton's Fact's and Information (Callum Nardone)")
# Designates the variable to light blue
lb = 'light blue'
# Sets the window's background to the variable lb
main_window['bg'] = lb
# Sets the radio reciever to be an integer variable
channel = IntVar()

# Creates a label to show the title of GUI
GUI_title = Label(main_window,text="Elton's Facts and Information", font=('Arial',34), width=30, borderwidth=2, background=lb)

# Creates a frame for the system info to be placed in
system_info_frame = LabelFrame(main_window, relief= 'groove', text="System Info", font=('Arial', 20), width=100, borderwidth=2, background=lb)
# Creates a text box that will be changed to show text for testing purposes
system_info       = Label(system_info_frame, text="Nothing tested yet.", font=('Arial', 12), width=30, background= lb, anchor='nw')
system_info.bind('<Configure>', lambda e: system_info.config(wraplength=system_info.winfo_width()))

# Creates another frame for the selection of source
data_source    = LabelFrame(main_window, relief='groove', text="Source", font=('Arial', 20),width=30,background=lb, borderwidth=2)
# Radio button for channel 9
channel_9_news = Radiobutton(data_source, text="9 News", variable=channel, value=0, font=('Arial',12),width=30, background=lb)
# Radio button for channel 7
news_com_au = Radiobutton(data_source, text="News.com.au", variable=channel, value=1, font=('Arial',12),width=30, background=lb)
# Radio button for daily mail
daily_mail     = Radiobutton(data_source, text="Daily Mail", variable=channel, value=2, font=('Arial',12),width=30, background=lb)

# Creates a frame within the source frame for the buttons to be stored
frame_within   = LabelFrame(data_source,borderwidth=0,background=lb,relief='flat', width=30)

# Creates another frame for the scale and save score buttons to be held
reliability_frame = LabelFrame(main_window,relief='groove', text="Reliability", font=('Arial', 20),width=30,background=lb, borderwidth=2)
# Creates a scale that goes from 0-3
reliability_score = Scale(reliability_frame, from_=0, to=3, orient=HORIZONTAL, background = lb, borderwidth = 0, relief = 'flat')

# Creates an image of Elton John (because it's funny)
image_frame = Frame(main_window)
#elton_image = Image.open('./Elton_John.jpg')
#elton_image = elton_image.resize((300, 500), Image.LANCZOS)
elton_image_obj = PhotoImage(file='./Elton_John.png')
elton_image_label = Label(image_frame, image=elton_image_obj)
elton_image_label.pack()

HTML_DECODE = {
    '&nbsp;': ' ',
    '&lt;': '<',
    '&gt;': '>',
    '&amp;': '&',
    '&quot;': '"',
    '&apos;': "'",
    '&#x27;': "'"
}
def decode_html(html):
    for key, value in HTML_DECODE.items():
        html = html.replace(key, value)
    return html

def get_info(url, pattern):
    html = download(url, save_file=False)
    html = decode_html(html)
    matches = pattern.findall(html)
    return matches[0]

# Creates a command for the latest button that is determined by the selected radio button
def show_latest():
    if channel.get()   == 0:
        # pattern = compile(r'<h3 class="story__headline">.*?<span class="story__headline__text">(.*?)</span>.*?</h3>.*?<time class="story__time">(.*?)</time>', DOTALL)
        # html = download('https://www.9news.com.au/just-in')
        # html = decode_html(html)
        # matches = pattern.findall(html)
        headline, date = get_info('https://www.9news.com.au/just-in', compile(r'<h3 class="story__headline">.*?<span class="story__headline__text">(.*?)</span>.*?</h3>.*?<time class="story__time">(.*?)</time>', DOTALL))
        # system_info.config(text=f'Headline: {matches[0][0]}\n Time: {matches[0][1]}')
        system_info.config(text=f'Headline: {headline}\n Time: {date}')
    elif channel.get() == 1:
        # pattern = compile(r'<h4 class="storyblock_title"><a class="storyblock_title_link" href="[^"]+".*?>(?P<title>[^<]+)</a></h4>.*?<time class="storyblock_datetime g_font-base-s" datetime="(?P<time>[^<]+)"></time>', DOTALL)
        # html = download('https://www.news.com.au/national/breaking-news')
        # html = decode_html(html)
        # matches = pattern.findall(html)
        headline, date = get_info('https://www.news.com.au/national/breaking-news', compile(r'<h4 class="storyblock_title"><a class="storyblock_title_link" href="[^"]+".*?>(?P<title>[^<]+)</a></h4>.*?<time class="storyblock_datetime g_font-base-s" datetime="(?P<time>[^<]+)"></time>', DOTALL))
        # system_info.config(text=f'Headline: {matches[0][0]}\n Time: {matches[0][1]}')
        system_info.config(text=f'Headline: {headline}\n Time: {date}')
    elif channel.get() == 2:
        # pattern = compile(r'<h2 class="linkro-darkred"><a href="[^"]+">(?P<title>[^<]+)</a></h2>.*?<div class="firstPubDate--.*?">(?P<time>[^<]+)</div>', DOTALL)
        # html = download('https://www.dailymail.co.uk/news/breaking_news/index.html')
        # html = decode_html(html)
        # matches = pattern.findall(html)
        headline, date = get_info('https://www.dailymail.co.uk/news/breaking_news/index.html', compile(r'<h2 class="linkro-darkred"><a href="[^"]+">(?P<title>[^<]+)</a></h2>.*?<div class="firstPubDate--.*?">(?P<time>[^<]+)</div>', DOTALL))
        # system_info.config(text=f'Headline: {matches[0][0]}\n Time: {matches[0][1]}')
        system_info.config(text=f'Headline: {headline}\n Time: {date}')

# Creates a command for the details button that is determined by the selected radio button
def show_details():
    # open the respective website and display the details
    if channel.get()   == 0:
        urldisplay('https://www.9news.com.au/just-in')
        system_info.config(text="Details from 9 News")
    elif channel.get() == 1:
        urldisplay('https://www.news.com.au/national/breaking-news')
        system_info.config(text="Details from News.com.au")
    elif channel.get() == 2:
        urldisplay('https://www.dailymail.co.uk/news/breaking_news/index.html')
        system_info.config(text="Details from Daily Mail")

# Creates a command that saves a score determined by the scale for the selected source
def save_score_fn():
    channel_text = ''
    headline, date = None, None
    if channel.get()   == 0:
        # pattern = compile(r'<h3 class="story__headline">.*?<span class="story__headline__text">(.*?)</span>.*?</h3>.*?<time class="story__time">(.*?)</time>', DOTALL)
        # html = download('https://www.9news.com.au/just-in')
        # html = decode_html(html)
        # matches = pattern.findall(html)
        # headline, date = matches[0]
        headline, date = get_info('https://www.9news.com.au/just-in', compile(r'<h3 class="story__headline">.*?<span class="story__headline__text">(.*?)</span>.*?</h3>.*?<time class="story__time">(.*?)</time', DOTALL))
        channel_text = '9 News'
    elif channel.get() == 1:
        # pattern = compile(r'<h4 class="storyblock_title"><a class="storyblock_title_link" href="[^"]+".*?>(?P<title>[^<]+)</a></h4>.*?<time class="storyblock_datetime g_font-base-s" datetime="(?P<time>[^<]+)"></time>', DOTALL)
        # html = download('https://www.news.com.au/national/breaking-news')
        # html = decode_html(html)
        # matches = pattern.findall(html)
        # headline, date = matches[0]
        headline, date = get_info('https://www.news.com.au/national/breaking-news', compile(r'<h4 class="storyblock_title"><a class="storyblock_title_link" href="[^"]+".*?>(?P<title>[^<]+)</a></h4>.*?<time class="storyblock_datetime g_font-base-s" datetime="(?P<time>[^<]+)"></time', DOTALL))
        channel_text = 'News.com.au'
    elif channel.get() == 2:
        # pattern = compile(r'<h2 class="linkro-darkred"><a href="[^"]+">(?P<title>[^<]+)</a></h2>.*?<div class="firstPubDate--.*?">(?P<time>[^<]+)</div>', DOTALL)
        # html = download('https://www.dailymail.co.uk/news/breaking_news/index.html')
        # html = decode_html(html)
        # matches = pattern.findall(html)
        # headline, date = matches[0]
        headline, date = get_info('https://www.dailymail.co.uk/news/breaking_news/index.html', compile(r'<h2 class="linkro-darkred"><a href="[^"]+">(?P<title>[^<]+)</a></h2>.*?<div class="firstPubDate--.*?">(?P<time>[^<]+)</div', DOTALL))
        channel_text = 'Daily Mail'
    
    reliability = reliability_score.get()

    # Save the rating to the database
    cursor.execute('INSERT INTO ratings VALUES (?, ?, ?, ?)', (channel_text, headline, date, reliability))
    connection.commit()

    system_info.config(text=f"You have rated the {channel_text} story as {reliability}.")

# Buttons for the source frame
latest     = Button(frame_within, text="Show Latest", font=('Arial', 12), command=show_latest)
details    = Button(frame_within, text="Show Details", font=('Arial', 12), command=show_details)
latest.pack(side=LEFT)
details.pack(side=RIGHT)
# Button for saving source score 
save_score = Button(reliability_frame, text='Save Score', font=('Arial',12), command=save_score_fn)


# set row and column weights so that the grid expands with the window
for i in range(5):
    main_window.grid_rowconfigure(i, weight=1)

for i in range(5):
    main_window.grid_columnconfigure(i, weight=1)

# Positioning of each grid except frame_within
GUI_title.grid(row         = 0, column = 0, rowspan = 2, columnspan = 5)
system_info_frame.grid(row = 2, column = 0, rowspan = 2, columnspan = 2)
data_source.grid(row       = 4, column = 1, rowspan = 2, columnspan = 2)
reliability_frame.grid(row = 6, column = 0, rowspan = 2, columnspan = 1)
image_frame.grid(row       = 2, column = 3, rowspan = 6, columnspan = 3)

# Packing of every non positioned object
channel_9_news.pack()
news_com_au.pack()
daily_mail.pack()
system_info.pack()
frame_within.pack()
latest.pack()
details.pack()
reliability_score.pack()
save_score.pack()

# Start the event loop to detect user inputs
main_window.mainloop()
