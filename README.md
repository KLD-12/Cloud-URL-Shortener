# Cloud URL Shortener

**Live demo:** https://kld12.pythonanywhere.com

This is a small web app that turns a long link into a short one. It also counts how many times each short link is opened.

I used Python (Flask) for the backend, SQLite to store the links, and HTML/CSS for the page.

## What it can do

- Make a short link from a long one
- Send you to the original page when you open the short link
- Count the clicks
- Show the last 20 links

## Files

- `app.py` - the main program
- `index.html` - the web page
- `requirements.txt` - what needs to be installed
- `run.bat` - starts the app on Windows

The database file `links.db` is created automatically on the first run.

## How to run it

You need Python installed.

Windows: double-click run.bat. If Windows blocks it, open cmd in this folder and type 'py -m pip install -r requirements.txt', then 'py app.py'.

**Mac or Linux:** open a terminal in this folder and type:

    pip3 install -r requirements.txt
    python3 app.py

Then open the address shown in the terminal, for example `http://127.0.0.1:5000`. Keep the terminal open while using the app.

## How it works

When you enter a link, the app first checks that it starts with `http://` or `https://`. Then it makes a random 6-character code and saves it with the link. When someone opens that code, the app finds the link, adds one click and redirects.

## Putting it online (PythonAnywhere)

1. Make a free account and open a Bash console.
2. Run `git clone` with this repository's link, and name the folder `url-shortener`:

       git clone https://github.com/KLD-12/Cloud-URL-Shortener.git url-shortener

3. Create a virtualenv and install Flask:

       mkvirtualenv venv --python=python3.13
       pip install -r url-shortener/requirements.txt

4. In the Web tab, add a new web app and pick "Manual configuration" with the same Python version.
5. Set the virtualenv to `venv`.
6. Open the WSGI file, replace its contents with this, using your username:

       import sys
       sys.path.insert(0, "/home/YOURNAME/url-shortener")
       from app import app as application

7. Click Reload and open your site.

## Limitations

There is no login, so anyone using the site can see the recent links.

## What I want to add next

- Custom short names
- A delete button
