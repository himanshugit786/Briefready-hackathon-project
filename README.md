# BriefReady

Turn a vague client request into a clear project brief.

**Team Clarity Crew**

## Problem

Freelancers and small teams often get project requests by chat or email that leave out pages, features, content, deadline or the definition of done. Guessing these details leads to mismatched expectations.

## What the prototype does

- Takes a pasted client request
- Sorts the review into **Confirmed**, **Unclear** and **Missing**
- Suggests questions to send to the client

## Planned improvements

- Show the original request beside the review, with quotes as evidence
- Editable brief and deliverables checklist
- One-click copy
- Check that every quoted phrase exists in the original request

## Tech stack

- Python
- Streamlit

## How to run

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## Example input

> Hi, I need a modern website for my cafe ASAP. Make sure it has a contact form.

## Limitations

This is an early prototype and its results can be incomplete or wrong. Review them before sending anything to a client, and do not paste sensitive information.

## Team

| Name | Role |
|---|---|
| Himanshu Sharnagat | Backend and AI |
| Samir Sharnagat | Frontend and UI/UX |

Both members share research, testing and documentation.
