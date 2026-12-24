# Snake Water Gun Game 🐍💧🔫

A fun, command-line implementation of the classic **Snake, Water, Gun** game (a variation of Rock, Paper, Scissors) written in Python. Play against the computer and test your luck!

## 🎮 Rules of the Game

Just like Rock, Paper, Scissors, each choice defeats one other choice and loses to the remaining one:

* **Snake** drinks **Water** (Snake wins)
* **Water** douses **Gun** (Water wins)
* **Gun** shoots **Snake** (Gun wins)
* Choosing the same item results in a **Draw**

### Outcome Matrix (Player's POV)

| Player \ Computer | Snake (0) | Water (1) | Gun (2) |
| :--- | :---: | :---: | :---: |
| **Snake (0)** | Draw | Win | Lose |
| **Water (1)** | Lose | Draw | Win |
| **Gun (2)** | Win | Lose | Draw |

## 🚀 Features

* **Interactive CLI:** Friendly welcome and farewell messages powered by a custom Python decorator (`@greet`).
* **Input Validation:** Ensures you only enter a valid choice (`snake`, `water`, or `gun`), ignoring extra spaces and capitalization.
* **Matrix-based Logic:** Clean and efficient 2D list lookup to determine the winner.
* **Zero Dependencies:** Uses only Python's built-in `random` module.

## 📋 Prerequisites

* **Python 3.x** installed on your system.

## 💻 How to Run

1. Clone or download this repository to your local machine.
2. Open your terminal or command prompt and navigate to the project directory.
3. Run the script using Python:

```bash
python main.py
```

4. When prompted, type `snake`, `water`, or `gun` and press **Enter**.

## 📝 Example Output

```text
Welcome to our Snake Water Gun Game 🙏🙌
What would you like to choose?: snake
Computer Chose Water and You Chose Snake and as a result
You Won The Game! 🎉🎉
Hope You Enjoyed The Game.. We'll be looking back for you to come and enjoy again 😊
```

## 📂 Project Structure

```text
.
├── main.py      # Main game script containing the logic and decorator
└── README.md    # Project documentation
```