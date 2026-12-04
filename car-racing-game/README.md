# Car Racing Game

A simple 2D car racing game built with **Python** and **Pygame**. Move your car left and right to avoid incoming obstacles. Each obstacle you successfully pass increases your score.

## Features

- Player-controlled car movement
- Randomly generated falling obstacles
- Rectangle-based collision detection
- Score tracking
- Simple keyboard controls

## Demo

Run the game locally to see the gameplay. You can add screenshots or a short GIF to this section later.

## Requirements

- Python 3.8 or newer
- pip
- Pygame

## Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/car-racing-game.git
   cd car-racing-game
   ```

2. (Recommended) Create and activate a virtual environment.

   **Windows PowerShell:**

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **Windows Command Prompt:**

   ```bat
   py -m venv .venv
   .venv\Scripts\activate.bat
   ```

   **macOS / Linux:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Run the game

```bash
python main.py
```

On Windows, you can also use:

```powershell
py main.py
```

## Controls

| Key | Action |
|---|---|
| Left Arrow | Move the car left |
| Right Arrow | Move the car right |
| Close Window | Quit the game |

## Project structure

```text
car-racing-game/
├── assets/              # Optional images, sounds, and other game assets
├── .gitignore           # Files Git should ignore
├── main.py              # Main game code
├── README.md            # Project overview and instructions
└── requirements.txt     # Python dependencies
```

## How to upload this project to GitHub

### 1. Create a repository on GitHub

1. Sign in at [GitHub](https://github.com/).
2. Click **New repository**.
3. Enter the repository name `car-racing-game`.
4. Add a description if you want.
5. Choose Public or Private.
6. Do **not** initialize it with a README, `.gitignore`, or license, because this project already contains its own files.
7. Click **Create repository**.

### 2. Open a terminal in the project folder

Change directory to the folder containing `main.py`:

```bash
cd path/to/car-racing-game
```

### 3. Initialize Git and make the first commit

Run these commands one at a time:

```bash
git init
git add .
git status
git commit -m "Initial commit: add Pygame car racing game"
```

### 4. Connect the local project to GitHub

Replace `YOUR-USERNAME` with your GitHub username:

```bash
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/car-racing-game.git
git push -u origin main
```

GitHub may ask you to authenticate. Follow the browser sign-in prompt or use a configured Git credential manager / SSH key. Your GitHub password is not used directly for HTTPS Git pushes.

### 5. Verify the upload

Refresh your GitHub repository page. You should see `main.py`, `README.md`, `requirements.txt`, `.gitignore`, and the `assets` folder.

## Updating the project later

After changing your code, run:

```bash
git add .
git commit -m "Describe your changes"
git push
```

## Troubleshooting

- **`git` is not recognized:** Install Git from [git-scm.com](https://git-scm.com/downloads), then reopen your terminal.
- **`No module named pygame`:** Activate your virtual environment and run `python -m pip install -r requirements.txt`.
- **Push rejected because the remote contains commits:** If you initialized the GitHub repository with a README or other files, run `git pull --rebase origin main` and then `git push`.

## Future improvements

- Add car and road images
- Add sound effects and background music
- Add a start screen and game-over screen
- Add a restart option
- Increase obstacle speed as the score grows
- Save a high score

## License

This project is provided under the MIT License. See [LICENSE](LICENSE).
