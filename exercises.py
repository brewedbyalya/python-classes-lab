class Game:
    def __init__(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }
    
    def print_board(self):
        b = self.board
        print(f"""
        A   B   C
    1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
    2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
    3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)
    
    def print_message(self):
        if self.tie:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")
    
    def render(self):
        self.print_board()
        self.print_message()
    
    def get_move(self):
        while True:
            move = input("Enter a valid move (example: A1): ").lower()
            
            if len(move) != 2 or move[0] not in ['a', 'b', 'c'] or move[1] not in ['1', '2', '3']:
                print("Invalid format! Please use format like A1, B2, C3, etc.")
                continue
            
            if self.board[move] is not None:
                print("That space is already taken! Please choose an empty space.")
                continue
            
            return move
    
    def check_for_winner(self):
        b = self.board
        
        for row in ['1', '2', '3']:
            if b[f'a{row}'] and b[f'a{row}'] == b[f'b{row}'] == b[f'c{row}']:
                self.winner = self.turn
                return
        
        for col in ['a', 'b', 'c']:
            if b[f'{col}1'] and b[f'{col}1'] == b[f'{col}2'] == b[f'{col}3']:
                self.winner = self.turn
                return
        
        if b['a1'] and b['a1'] == b['b2'] == b['c3']:
            self.winner = self.turn
            return
        
        if b['a3'] and b['a3'] == b['b2'] == b['c1']:
            self.winner = self.turn
            return
    
    def check_for_tie(self):
        if all(value is not None for value in self.board.values()) and not self.winner:
            self.tie = True
    
    def switch_turn(self):
        self.turn = 'O' if self.turn == 'X' else 'X'
    
    def play_game(self):
        print("Welcome to Tic-Tac-Toe!")
        print("Players will take turns placing X and O on the board.")
        
        while not self.winner and not self.tie:
            self.render()
            move = self.get_move()
            self.board[move] = self.turn
            self.check_for_winner()
            self.check_for_tie()
            self.switch_turn()
        
        self.render()

if __name__ == "__main__":
    game = Game()
    game.play_game()