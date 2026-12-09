# Automated Web Scraper with Scheduler

## Installation

1. Install Python.
2. Install required libraries:

   pip install requests beautifulsoup4

3. Run the project:

   python main.py

## Introduction

This project is developed using Python.
It automatically collects book names and prices
from a demo website and saves the data
in CSV and SQLite database.

## Features

- Automatically scrapes 1000 books.
- Collects book names and prices.
- Supports 50 website pages.
- Saves data in CSV file.
- Stores data in SQLite database.
- Runs automatically using Scheduler.
- Handles website errors.
- Maintains logs using Logging module.

## Technologies Used

- Python
- Requests
- BeautifulSoup
- CSV
- SQLite
- Logging
- Time Module

## Usage

1. Open the project folder in VS Code.
2. Run main.py.
3. The scraper collects book data automatically.
4. Data is saved in books.csv and books.db.
5. Logs are stored in scraper.log.
6. The scheduler repeats scraping after every 1 minute.