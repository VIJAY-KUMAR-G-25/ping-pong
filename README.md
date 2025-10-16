Ping Pong - Pygame Version

A real-time Ping Pong game built with Python and Pygame.
This game features smooth paddle collisions, AI opponent, scoring system, replay options, and sound effects.

🎮 Features

Accurate Ball Collision: Stepwise collision detection prevents the ball from passing through paddles at high speeds.

Player vs AI: Control the left paddle with W (up) and S (down). The AI controls the right paddle.

Score Tracking: Scores are displayed at the top of the screen.

Game Over Screen: Displays the winner when a player reaches the target score.

Replay Options: After a game ends, choose “Best of 3”, “Best of 5”, or “Best of 7”, or press ESC to exit.

Sound Effects:

Paddle hit

Wall bounce

Score

🕹️ Controls
Action	Key
Move paddle up	W
Move paddle down	S
Reset scores (during game)	R
Select Best of 3	3
Select Best of 5	5
Select Best of 7	7
Exit game	ESC
Quit game	Close window
📁 Project Structure
ping-pong/
│
├── main.py                 # Game entry point
├── README.md
├── requirements.txt
│
└── game/
    ├── ball.py             # Ball class and movement
    ├── game_engine.py      # Game loop, scoring, AI, rendering
    └── paddle.py           # Paddle class (player and AI)
└── assets/
    ├── paddle_hit.wav      # Sound effect for paddle hits
    ├── wall_bounce.wav     # Sound effect for wall bounces
    └── score.wav           # Sound effect for scoring

⚡ Installation

Clone the repository:

git clone <repository_url>
cd ping-pong


Create a virtual environment (optional but recommended):

python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows


Install dependencies:

pip install -r requirements.txt


Run the game:

python main.py

🛠️ Requirements

Python 3.8+

Pygame

pip install pygame

🎵 Assets

Ensure the following .wav files are present in assets/:

paddle_hit.wav → Played when the ball hits a paddle

wall_bounce.wav → Played when the ball hits top/bottom walls

score.wav → Played when a player scores

💡 Notes

The AI follows the ball with a fixed speed. You can adjust difficulty by modifying the paddle speed in paddle.py.

Ball collision is handled in small sub-steps for high-speed accuracy.

Press R at any time to reset scores mid-game.

After Game Over, the replay menu allows you to select a new match length.

🖼️ Screenshot (optional)
[Insert screenshot of game here]

✅ License

This project is MIT licensed. Feel free to modify and use it for learning or personal projects.