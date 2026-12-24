# FlashCards Organizer
#### Video Demo:  [video](https://youtu.be/iO_MUo4WA7Q)
Note: the video shows the version I submitted to CS50. I've since added a delete button to each card.
#### Description:

FlashCards Organizer is a web application developed as my final project for CS50. The purpose of this project is to help users organize study materials using flashcards. Each flashcard contains a term and its definition, allowing users to keep important information organized in one place and review it while studying.
The application is built using Python and Flask for the backend, SQLite for database management, and HTML, CSS, and Bootstrap for the frontend. Jinja templates are used to connect the HTML pages with the data handled by the Flask application.

## Features

### User Accounts

Users can create an account by choosing a username and password. The application checks that the required fields are provided and that the password confirmation matches the password. Passwords are stored as hashes rather than plain text. Registered users can log in and log out of their accounts. There is also a page that allows users to change their password by providing their current password and confirming the new one.

### Flashcards Management

The main purpose of the application is to manage flashcards. Each card has an ID, a term, and a definition. The application uses a database to store these values so that the information can be retrieved and displayed.

Users can add a new flashcard by entering a term and its definition. The application checks that the required information is provided before inserting the card into the database. Users can also delete a flashcard with the Delete button on the card or by entering its ID on the Delete Card page. If the specified card does not exist, the application displays an error message.

The home page displays flashcards in a responsive grid. Each card shows its term and ID, and clicking the card reveals or hides the definition, so users can test themselves while studying. Users only see their own cards.

### Error Handling

The application includes helper functions for displaying error messages and checking whether a user is logged in. These functions help handle invalid input and other situations where an operation cannot be completed.

## Technologies Used

- Python: Implements the application logic.
- Flask: Handles HTTP requests and application routes.
- SQLite: Stores user accounts and flashcards.
- CS50 SQL Library: Executes SQL queries and interacts with the database.
- HTML and Jinja: Create dynamic web pages.
- CSS and Bootstrap: Style the interface and organize the page layout.
- Flask-Session: Manages user session information.
- Werkzeug Security: Hashes passwords and verifies password hashes.

## Database

The application uses an SQLite database with two main tables. The users table stores user IDs, usernames, and password hashes. The cards table stores flashcard IDs, terms, definitions, and user IDs associated with the cards.

Using a relational database makes it possible to store information in a structured way and retrieve it using SQL queries.

## Project Structure

1. app.py contains the Flask routes, application configuration, database queries, and account management logic.

2. helpers.py contains helper functions used by the application.

3. templates/ contains the HTML templates for the pages.

4. static/ contains the stylesheet and other static files.

5. requirements.txt lists the Python packages needed to run the application.

6. schema.sql contains the SQL statements that create the database tables.

7. final.db is the database filename configured in the application code. It is created locally and is not included in this repository because it stores user accounts.

## How to Run

1. Install the required packages:

   ```
   pip install -r requirements.txt
   ```

2. Create the database (only needed once):

   ```
   python -c "import sqlite3; sqlite3.connect('final.db').executescript(open('schema.sql').read())"
   ```

3. Start the application:

   ```
   flask run
   ```

4. Open http://127.0.0.1:5000 in a browser and register an account.

## Purpose

This project allowed me to practice building a web application with Python, Flask, SQL, and HTML. It also helped me understand how to connect a frontend to a backend, work with databases, handle user input, and implement basic account management features.

## Acknowledgments

This is my final project for [CS50x](https://cs50.harvard.edu/x/), Harvard University's online Introduction to Computer Science. The login code, the helper functions in helpers.py, and the base page layout are adapted from CS50's Finance problem set. Error images are generated with [memegen.link](https://memegen.link/).
