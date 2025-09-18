Inventory Management Application
This is a desktop application for managing a product inventory, built with Python and PyQt6 as part of the selection task for the Navaacharan Labs internship.

Features Implemented
The application successfully meets all the core requirements:

    CRUD Operations: Add, Update, Delete, and View inventory items.

Database Persistence: Data is saved and retrieved from an SQLite database (inventory.db).

    Input Validation: Ensures that item names are not empty and that quantity/price are the correct data types.

Bonus Features Implemented
To demonstrate further initiative and skill, the following bonus features have also been included:

    Live Search: A search bar to filter items by name in real-time.

    Column Sorting: The ability to sort the inventory by clicking on any column header (ID, Name, Quantity, or Price), with proper numeric sorting for numeric columns.

    Export to CSV: A feature to export the entire inventory list to a .csv file.

    GUI Styling: The application has a clean, modern user interface 

Code Structure: The code has been refactored to separate database logic (databaseManager.py) from the UI logic (inventory_app.py) for better maintainability and organization.

How to Run
Prerequisites
Python 3.10 or higher

1. Installation
Open a terminal or command prompt in the project directory and install the required packages:

    pip install -r requirements.txt

2. Running the Application
Once the dependencies are installed, run the main application file:

    python inventory_app.py

Sharad Mahadev Shinde