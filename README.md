Kotak Neo CLI Trading Tool (Python)
📌 Overview

This project is a Python-based Command Line Interface (CLI) trading tool built to interact with the Kotak Neo API. It demonstrates real-time market tracking, non-blocking trade execution, and automated OCO (One-Cancels-Other) exit management using concurrency.

The project was developed as part of a technical evaluation task to showcase asynchronous system design, clean CLI handling, and production-style trade logic.

✨ Features

Live LTP Tracking

Displays the latest Last Traded Price (LTP)

Updates continuously on a single terminal line

No scrolling or price history clutter

Interactive Trade Entry

Buy / Sell selection

Quantity, Stop-Loss points, and Target points

Robust input validation to prevent crashes

Market Order Execution

Executes a market order immediately after input

Calculates SL and Target prices dynamically from entry price

OCO (One-Cancels-Other) Exit Logic

Stop-Loss and Target orders placed simultaneously

When one exit is hit, the other is cancelled automatically

Non-Blocking & Concurrent Execution

Multiple trades can run simultaneously

Trade monitoring happens in background threads

CLI remains responsive for new trade entries

Smooth Terminal Experience

Live LTP updates are paused while the user is typing inputs

Prevents stdout/stdin collision in the terminal
🧵 Concurrency Design

Concurrency Model: Python threading

Live LTP updates, trade execution, and exit monitoring run independently

Uses threading.Event() to safely coordinate terminal output and user input

Designed for I/O-bound operations, similar to real trading systems

🧠 Assumptions

Authentication with Kotak Neo API is already completed

API client object is available and authenticated

API calls are synchronous

Mock API functions are used for demonstration and can be replaced with actual Kotak Neo SDK calls

▶️ How to Run
python kotak_cli_trader.py

Usage Flow

Enter a trading symbol

View live LTP updates

Enter trade parameters (B/S, Quantity, SL, Target)

Execute the trade

Immediately place new trades while previous ones are still active

🛠️ Tech Stack

Python 3

threading

Standard CLI I/O (input, stdout)

📈 Why This Project

This project demonstrates:

Real-time system handling in Python

Safe and clean concurrency
Non-blocking CLI design

Practical trading logic used in live environments

Attention to real-world edge cases (terminal I/O behavior)

🚀 Possible Enhancements

Integrate actual Kotak Neo SDK

Use WebSockets for LTP streaming

Maintain a trade registry with status tracking

Add persistent trade logs

Improve terminal UI using rich or curses

Add unit tests for trade logic

⚠️ Disclaimer

This project is for educational and evaluation purposes only.
It does not constitute financial advice and should not be used for live trading without proper risk management and compliance checks.

