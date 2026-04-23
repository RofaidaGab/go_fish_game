from tkinter import *
from tkinter import messagebox, ttk
import random


class Game:
    def __init__(self, root):
        self.root = root
        self.root.title("Go Fish - First to Empty Hand Wins")
        self.root.geometry("400x440+400+100")

        # Game state
        self.turn = 1
        self.player1cards = []
        self.player2cards = []
        self.player1pairs = 0
        self.player2pairs = 0

        self.selectedchoice = StringVar()
        self.deck = []
        self.fullset = ["A", "2", "3", "4", "5", "6", "7",
                        "8", "9", "10", "J", "Q", "K"]

        # Build deck
        for rank in self.fullset:
            for suit in ["♥", "♣", "♦", "♠"]:
                self.deck.append(rank + suit)

        random.shuffle(self.deck)

        # Frames
        self.mainframe = Frame(root)
        self.topframe = Frame(self.mainframe)
        self.middleframe = Frame(self.mainframe)
        self.bottomframe = Frame(self.mainframe)

        self.cards1frame = Frame(self.topframe)
        self.cards2frame = Frame(self.middleframe)
        self.askframe = Frame(self.bottomframe)

        # Labels
        self.player1label = Label(self.topframe, text="Player 1's Hand:",
                                 font=("Arial", 15, "bold"))
        self.player1pairslabel = Label(self.topframe, text="Player 1's pairs: 0")

        self.player2label = Label(self.middleframe, text="Player 2's Hand:",
                                 font=("Arial", 15, "bold"))
        self.player2pairslabel = Label(self.middleframe, text="Player 2's pairs: 0")

        self.turnlabel = Label(
            self.bottomframe,
            text="Player 1's turn - select a rank to ask for",
            fg="blue",
            font=("Arial", 12)
        )

        # Controls
        self.choices = ttk.Combobox(
            self.askframe,
            textvariable=self.selectedchoice,
            state="readonly",
            width=4
        )
        self.askbutton = Button(self.askframe, text="Ask", command=self.ask)
        self.showcards = Button(
            self.bottomframe,
            text="Show Opponent's Cards",
            command=self.showOpponentCards
        )

        # Layout
        self.mainframe.place(relx=0.5, rely=0.5, anchor="center")

        self.topframe.grid(row=0, column=0, padx=5, pady=10)
        self.middleframe.grid(row=1, column=0, padx=5, pady=10)
        self.bottomframe.grid(row=2, column=0, padx=5, pady=10)

        self.player1label.grid(row=0, column=0, pady=(0, 10))
        self.cards1frame.grid(row=1, column=0, pady=(0, 10))
        self.player1pairslabel.grid(row=2, column=0)

        self.player2label.grid(row=0, column=0, pady=(0, 10))
        self.cards2frame.grid(row=1, column=0, pady=(0, 10))
        self.player2pairslabel.grid(row=2, column=0)

        self.turnlabel.grid(row=0, column=0, pady=(0, 10))
        self.askframe.grid(row=1, column=0)

        Label(self.askframe, text="Ask for:").grid(row=0, column=0, padx=(0, 10))
        self.choices.grid(row=0, column=1, padx=10)
        self.askbutton.grid(row=0, column=2)

        self.showcards.grid(row=2, column=0, pady=10)

        self.startGame()
        self.displaycards()

    def startGame(self):
        for _ in range(7):
            self.player1cards.append(self.deck.pop())
            self.player2cards.append(self.deck.pop())

        self.player1cards, p1 = self.checkForPairs(self.player1cards)
        self.player2cards, p2 = self.checkForPairs(self.player2cards)

        self.player1pairs += p1
        self.player2pairs += p2

        self.updatePairLabels()

    def updatePairLabels(self):
        self.player1pairslabel.config(text=f"Player 1's pairs: {self.player1pairs}")
        self.player2pairslabel.config(text=f"Player 2's pairs: {self.player2pairs}")

    def displaycards(self):
        self.updateCombobox(self.player1cards)
        self.makeButtons(self.player1cards, self.cards1frame,
                         self.player1label, self.player2label)
        self.makeLabels(self.player2cards, self.cards2frame)

    def updateCombobox(self, playercards):
        values = [card[:-1] for card in playercards]
        self.choices["values"] = values
        if values:
            self.choices.current(0)

    def ask(self):
        if self.turn == 1:
            self.handleTurn(self.player1cards, self.player2cards, 1)
        else:
            self.handleTurn(self.player2cards, self.player1cards, 2)

        if not self.deck or not self.player1cards or not self.player2cards:
            self.determineWinner()

    def handleTurn(self, playercards, opponentcards, playernum):
        switch, pairs, new_player, new_opponent = self.checkAfterAsked(
            playercards, opponentcards)

        if playernum == 1:
            self.player1cards, self.player2cards = new_player, new_opponent
            self.player1pairs += pairs
        else:
            self.player2cards, self.player1cards = new_player, new_opponent
            self.player2pairs += pairs

        if switch:
            self.turn = 2 if self.turn == 1 else 1

        self.refreshUI()

    def refreshUI(self):
        self.updatePairLabels()
        self.updateTurnLabel()

        self.cards1frame = self.rebuildFrame(self.cards1frame, self.topframe)
        self.cards2frame = self.rebuildFrame(self.cards2frame, self.middleframe)

        if self.turn == 1:
            self.makeButtons(self.player1cards, self.cards1frame,
                             self.player1label, self.player2label)
            self.makeLabels(self.player2cards, self.cards2frame)
            self.updateCombobox(self.player1cards)
        else:
            self.makeButtons(self.player2cards, self.cards2frame,
                             self.player2label, self.player1label)
            self.makeLabels(self.player1cards, self.cards1frame)
            self.updateCombobox(self.player2cards)

    def updateTurnLabel(self):
        self.turnlabel.config(
            text=f"Player {self.turn}'s turn - select a rank to ask for")

    def checkAfterAsked(self, playercards, opponentcards):
        selected = self.selectedchoice.get()
        matches = [c for c in opponentcards if c[:-1] == selected]

        if matches:
            for c in matches:
                playercards.append(c)
                opponentcards.remove(c)

            playercards, pairs = self.checkForPairs(playercards)
            return False, pairs, playercards, opponentcards

        if self.deck:
            drawn = self.deck.pop()
            playercards.append(drawn)

            newmatches = [c for c in opponentcards if c[:-1] == drawn[:-1]]
            for c in newmatches:
                playercards.append(c)
                opponentcards.remove(c)

            playercards, pairs = self.checkForPairs(playercards)
            return not newmatches and pairs == 0, pairs, playercards, opponentcards

        messagebox.showerror("Deck Ran Out!", "No more cards!")
        return True, 0, playercards, opponentcards

    def checkForPairs(self, cards):
        seen, pairs = [], []

        for card in cards:
            rank = card[:-1]
            if rank in seen:
                pairs.append(rank)
                seen.remove(rank)
            else:
                seen.append(rank)

        for rank in pairs:
            count = 0
            new = []
            for c in cards:
                if c[:-1] == rank and count < 2:
                    count += 1
                    continue
                new.append(c)
            cards = new

        return cards, len(pairs)

    def makeButtons(self, cards, frame, active_label, inactive_label):
        active_label.config(fg="blue")
        inactive_label.config(fg="black")

        for i, card in enumerate(cards):
            Button(frame, text=card, width=4,
                   command=lambda c=card: self.onCardClick(c)
                   ).grid(row=0, column=i, padx=5)

    def makeLabels(self, cards, frame):
        for i in range(len(cards)):
            Label(frame, text="🂠", font=("Arial", 17)
                  ).grid(row=0, column=i, padx=5)

    def onCardClick(self, card):
        self.selectedchoice.set(card[:-1])

    def showOpponentCards(self):
        if self.turn == 1:
            self.cards2frame = self.rebuildFrame(self.cards2frame, self.middleframe)
            self.makeButtons(self.player2cards, self.cards2frame,
                             self.player1label, self.player2label)
            self.root.after(3000, lambda: self.hideAgain(2))
        else:
            self.cards1frame = self.rebuildFrame(self.cards1frame, self.topframe)
            self.makeButtons(self.player1cards, self.cards1frame,
                             self.player2label, self.player1label)
            self.root.after(3000, lambda: self.hideAgain(1))

    def hideAgain(self, playernum):
        if playernum == 1:
            self.cards1frame = self.rebuildFrame(self.cards1frame, self.topframe)
            self.makeLabels(self.player1cards, self.cards1frame)
        else:
            self.cards2frame = self.rebuildFrame(self.cards2frame, self.middleframe)
            self.makeLabels(self.player2cards, self.cards2frame)

    def rebuildFrame(self, old, parent):
        old.destroy()
        new = Frame(parent)
        new.grid(row=1, column=0, pady=(0, 10))
        return new

    def determineWinner(self):
        if self.player1pairs > self.player2pairs:
            winner = "Player 1"
        elif self.player2pairs > self.player1pairs:
            winner = "Player 2"
        else:
            winner = "No one"

        ranout = "1" if not self.player1cards else "2"

        messagebox.showinfo(
            "Game Over",
            f"Player {ranout} has no cards left!\n\n"
            f"Player 1 pairs: {self.player1pairs}\n"
            f"Player 2 pairs: {self.player2pairs}\n\n"
            f"{winner} wins!"
        )


if __name__ == "__main__":
    root = Tk()
    Game(root)
    root.mainloop()