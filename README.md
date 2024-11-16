# PantherHub

A brief description of what this project does and its purpose.

## Table of Contents

1. [Installation](#installation)
2. [Usage](#usage)
3. [Contributing](#contributing)
4. [License](#license)
5. [Acknowledgements](#acknowledgements)

## Installation

1. **Clone the repository:**
```bash
git clone https://dev.azure.com/UWM-Capstone/PantherHub/_git/PantherHub
cd C:\repos

Install Python 3.12:
https://www.python.org/downloads/

Install Node.js:
https://nodejs.org/en

Install Poetry:

Follow the official Poetry installation guide or use the following command:

(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -

Install project dependencies:
poetry install
npm install
pip install -r requirements.txt

Activate the virtual environment:
poetry shell

Set up the database:
python manage.py makemigrations
python manage.py migrate

Create a superuser:
python manage.py createsuperuser

Run the development server:
python manage.py runserver

Run Tests:
poetry run pytest

Usage

Access the application:

Open your web browser and go to http://127.0.0.1:8000/.

Admin Interface:

To access the admin interface, go to http://127.0.0.1:8000/admin/ and log in with the superuser credentials.


Troubleshooting:
If your IDE is not recognizing poetry commands, attempt the first command from the root directory:
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -

Example Usage:

Provide specific examples of how to use the main features of your application.