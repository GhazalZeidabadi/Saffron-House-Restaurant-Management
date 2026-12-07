
# Saffron House - Restaurant Management System

## Project Overview

Saffron House is a Python-based restaurant management system designed to manage menu items and customer orders.

The system allows restaurant staff to display the menu, create new orders, view existing orders, and update order statuses.

## Features

- Display restaurant menu items.
- Add and manage menu items.
- Create customer orders.
- Calculate the total price of orders.
- View all customer orders.
- Update order statuses.
- Save and load menu items using CSV files.
- Save and load customer orders using CSV files.
- Handle invalid user input and file errors.

## Project Structure

```text
SaffronHouse/
│
├── main.py
├── menu_item.py
├── menu.py
├── order.py
├── restaurant.py
├── file_manager.py
├── README.md
│
└── data/
    ├── menu.csv
    └── orders.csv
```

## Technologies Used

- Python
- CSV files
- Object-Oriented Programming (OOP)
- Python standard library

## Requirements

- Python 3 installed
- Visual Studio Code (recommended)

## How to Run

1. Download or clone the project repository.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

## Main Menu

The application provides the following options:

1. Display Menu
2. View Orders
3. Create New Order
4. Update Order Status
5. Exit

## Order Statuses

Orders can have three statuses:

- Pending
- Preparing
- Completed

## Data Storage

The system uses CSV files to store information.

- `menu.csv` stores restaurant menu items.
- `orders.csv` stores customer orders and their details.

Previously saved orders are loaded when the application starts.

## Testing

The system was tested by:

- Displaying menu items.
- Creating multiple customer orders.
- Calculating order totals.
- Updating order statuses.
- Closing and restarting the application.
- Checking that saved orders were loaded correctly.

Four test orders were successfully created, and their information remained available after restarting the application.

## Author

Student Project - Introduction to Computer Programming with Python
