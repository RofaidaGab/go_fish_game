# 🃏 Go Fish — Two Player Card Game

A fully functional two-player **Go Fish** card game built with Python and Tkinter. Players take turns asking each other for card ranks, drawing from the deck when unsuccessful, and collecting pairs. The first player to empty their hand wins.

---

## 🎬 Demo

> _Add a screen recording or GIF of a game in action here_
>
> ![Gameplay Demo](demo/gameplay.gif)
>
> _(You can record your screen and convert to GIF using [ScreenToGif](https://www.screentogif.com/) or [LICEcap](https://www.cockos.com/licecap/))_

---

## 📸 Screenshots

> _Add a screenshot of the game start here_
>
> ![Game Start](screenshots/game_start.png)

> _Add a screenshot mid-game showing pairs collected_
>
> ![Mid Game](screenshots/mid_game.png)

---

## 🎮 How to Play

1. Each player is dealt **7 cards** at the start
2. **Player 1** goes first — their cards are shown as clickable buttons, Player 2's are hidden (🂠)
3. On your turn:
   - Click a card or use the dropdown to select a rank to ask for
   - Press **Ask** to ask your opponent for that rank
   - If the opponent has it → you take their matching cards and **go again**
   - If they don't → you **Go Fish** (draw from the deck). If the drawn card forms a new pair with the opponent's cards, you keep going; otherwise the turn switches
4. **Pairs are removed automatically** from your hand and counted
5. Press **Show Opponent's Cards** to peek at their hand for 3 seconds 👀
6. The game ends when the deck runs out or a player empties their hand
7. The player with the **most pairs** wins!

---

## ✨ Features

- 🃏 Full standard 52-card deck with suits (♥ ♣ ♦ ♠)
- 🔄 Automatic pair detection and removal on every draw or card transfer
- 👁️ Peek at opponent's cards (auto-hides after 3 seconds)
- 🔵 Active player highlighted in blue
- 🏆 Winner announcement with final pair counts
- Handles edge cases: deck exhaustion, empty hands, duplicate pair checks

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python 3 | Core language |
| Tkinter | GUI framework |
| random | Deck shuffling |

---

## 🚀 How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/YourUsername/go-fish-game.git
   cd go-fish-game
   ```

2. **No external dependencies needed** — only Python's standard library is used

3. **Run the game**
   ```bash
   python go_fish_game.py
   ```

> ⚠️ **Note:** This is a local two-player game — both players share the same screen and take turns. Don't press **Ask** while the opponent's cards are still visible, as the reveal timer may interfere.

---

## 🗂️ Project Structure

```
go-fish-game/
│
├── go_fish_game.py       # Main application — Game class with all logic and UI
├── screenshots/
│   ├── game_start.png
│   └── mid_game.png
└── demo/
    └── gameplay.gif
```
