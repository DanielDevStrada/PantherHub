# MyDjangoProject
# test change for PRs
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
https://dev.azure.com/UWM-Capstone/PantherHub/_git/PantherHub
cd C:\repos
Install Poetry:

Follow the official Poetry installation guide or use the following command:

bash
Copy code
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -

Install project dependencies:
bash
Copy code
poetry install

Activate the virtual environment:
bash
Copy code
poetry shell

Set up the database:
bash
Copy code
python manage.py migrate

Create a superuser:
bash
Copy code
python manage.py createsuperuser

Run the development server:
bash
Copy code
python manage.py runserver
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