CICADA 3301 — STARTER WEBSITE

This is a small Flask website starter. The home page displays the first 2012 puzzle image
from the Wikimedia Commons file page. The image is loaded from Wikimedia, so an internet
connection is needed to display it.

RUN ON WINDOWS
1. Install Python.
2. Extract this ZIP.
3. Open Command Prompt in the CICADA-3301 folder.
4. Run:
   py -m venv .venv
   .venv\\Scripts\\activate
   py -m pip install -r requirements.txt
   py app.py
5. Open http://127.0.0.1:5000 in your browser.

IMPORTANT
The local address above works only on the computer running Flask. It is NOT a public
website address and should not be used for the printed QR code.
To make a QR code that works at school, the site must first be published to a public
hosting service and tested from a phone using mobile data.

The historical puzzle is linked to its Wikimedia Commons file page. This starter does not
claim to be affiliated with Cicada 3301.
