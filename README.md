# Python Data Extraction with Dictionaries

## Project overview

This project is a beginner-friendly Python program that demonstrates how to organise and retrieve information using lists and dictionaries.

Imagine storing several jokes in a collection. Each joke has its own category, question, answer and ID. Instead of searching through the collection manually, the program selects a specific record and retrieves the information stored under its keys.

The project demonstrates how Python can select records, access individual values and display structured information.

## Try the interactive demo

Want to see how it works? Try the browser-based demonstration:

[Open the Interactive Demo](https://kylemqinisilenoon.github.io/python-data-extraction-demo.html)

Note: The interactive demo recreates the program's behaviour in JavaScript. It does not execute the original Python file.
## What the program demonstrates

- Creating and working with a list of dictionaries
- Selecting a record by its list index
- Accessing values using dictionary keys
- Printing a complete record and selected fields

## Technologies

- Python 3

## Run the project

Make sure Python 3 is installed, then run:

```bash
python app.py
```

The program selects the third record in the list (`data[2]`) and prints the full record, followed by its `type`, `setup`, `punchline`, and `id` values.

## Example output

```text
{'type': 'general', 'setup': 'What time did the man go to the dentist?', 'punchline': 'Tooth hurt-y.', 'id': 265}
Type: general
Setup: What time did the man go to the dentist?
Punchline: Tooth hurt-y.
ID: 265
```

## Skills demonstrated

- Python fundamentals
- Lists and dictionaries
- Index-based data selection
- Key-based value extraction
- Structured data handling

## Scope

This repository contains a standalone demonstration of Python data handling. It does not include classroom instructions, grading files, institutional workflows, private test infrastructure, or credentials.
