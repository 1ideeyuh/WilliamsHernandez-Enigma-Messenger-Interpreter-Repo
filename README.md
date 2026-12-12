# WilliamsHernandez-Enigma-Messenger-Interpreter-Repo
 Enigma Messenger

A Python command-line messaging application that encrypts and decrypts conversations using a custom shift cipher.

## Project Structure

* `src/main.py` — Entry point that manages user input, conversation history, and file loading/saving.
* `src/cipher.py` — Handles message encryption using a generated shift key.
* `src/decipher.py` — Decrypts incoming or saved messages back into plain text.
* `src/message.py` — Defines message formatting 
* `src/user.py` — Manages sender and recipient user actions.
* `src/validator.py` — Validates user input and file/message formatting.
* `src/File.py` & `src/Git.py` — Handles file operations and repository integration.
* `tests/` — Unit test suite (`pytest` / `unittest`) covering all core modules.

## Results
best k: 6
At k = 6 the estimated average break time is about
2,600 seconds.
 
The k = 6 time is an ESTIMATE

## How It Works

* Conversations are stored with a shift header followed by the encrypted message body.
* When loading a conversation, `main.py` parses the header to initialize the `Cipher` shift and decrypts the body for display.
* Each new message generates a fresh shift key before saving the updated conversation history.

## Breaking messages
file attempted: Juan.Steve.txt

Result: Solved. 
Time: A few seconds.
K =  takes about 43 minutes to break on average by brute force, twice this is about 87 minutes. This attempt was fur under that limit. 
