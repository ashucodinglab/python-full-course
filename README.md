# Python Full Course

Learn Python from zero, then build an Expense Tracker: a web app with a dashboard, charts, reports and a SQLite database.

1. **Watch the course here:** [Python Full Course for Beginners](https://youtu.be/kDcGni_7LQ4)
2. **Get the project files here:**
   - [Project starter (ZIP)](https://github.com/ashucodinglab/python-full-course/raw/main/expense-tracker-starter.zip): the folder you need at the start of chapter 16
   - [Finished project (ZIP)](https://github.com/ashucodinglab/python-full-course/raw/main/expense-tracker-complete.zip): the complete Expense Tracker, to compare with your own
3. **Get the free guide here:** [Free Guide to Python](https://ashucodinglab.com/free-resources/free-guide-to-python/)
4. **Get the exercises and solutions here:** [Python Exercises and Solutions](https://ashucodinglab.com/free-resources/python-exercises-and-solutions/)

## Which folder do I need?

| Part of the course | Open this folder | What is inside |
|---|---|---|
| Chapters 2 to 15 | `chapters` | one file per chapter, with the code as we type it in the video, plus the three mini apps |
| Start of chapter 16 | `expense-tracker-starter` | the ready-made files of the project: colours, charts and sample data |
| End of chapter 16 | `expense-tracker-complete` | the finished Expense Tracker |

In the chapter files, finished sections are switched off with three double quotes, as in the video. To run a section, delete the three quotes above and below it.

## Install

| Tool | Link |
|---|---|
| Python | [python.org/downloads](https://www.python.org/downloads/) |
| VS Code | [code.visualstudio.com/download](https://code.visualstudio.com/download) |

## Create the virtual environment (chapter 2)

Open your course folder in VS Code, then open the terminal.

| Step | Mac | Windows |
|---|---|---|
| Create it | `python3 -m venv .venv` | `python -m venv .venv` |
| Switch it on | `source .venv/bin/activate` | `.venv\Scripts\activate` |
| Package for chapter 11 | `pip install requests` | `pip install requests` |
| Package for chapter 15 | `pip install streamlit` | `pip install streamlit` |

Run chapter 15 from inside the `chapters` folder with `streamlit run 15_web_pages.py`, because a web page needs a server that keeps running.

## The API addresses (chapter 11)

All of them are free, with no account and no key.

| Used for | Address |
|---|---|
| Exchange rate, dollars to euros | `https://api.frankfurter.dev/v1/latest?base=USD&symbols=EUR` |
| Weather app: find the city | `https://geocoding-api.open-meteo.com/v1/search?count=1&name=` |
| Weather app: current temperature | `https://api.open-meteo.com/v1/forecast?current=temperature_2m` |

## Run the finished Expense Tracker

Unzip the finished project, switch your virtual environment on, and step into the folder `expense-tracker` in the terminal:

```
pip install -r requirements.txt
python sample_data.py
streamlit run app.py
```

`sample_data.py` adds 28 example entries, but only while the tracker is empty. To start over, delete the file `expenses.db`.

Stuck? Compare your code with the file of the same chapter.
