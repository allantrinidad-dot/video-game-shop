import csv
from video_game import VideoGame


class GameShop:
    # Constructor
    def __init__(self, shop_name):
        self.shop_name = shop_name
        self.inventory = []

    # Add a game
    def add_game(self, game):
        for item in self.inventory:
            if item.game_id == game.game_id:
                raise ValueError("Game ID already exists.")

        self.inventory.append(game)

    # Search for a game by ID
    def search_game(self, game_id):
        for game in self.inventory:
            if game.game_id == game_id:
                return game

        return None

    # Remove a game
    def remove_game(self, game_id):
        game = self.search_game(game_id)

        if game is None:
            raise ValueError("Game not found.")

        self.inventory.remove(game)

    # Display all games
    def display_games(self):
        print("\nWelcome to", self.shop_name)

        if len(self.inventory) == 0:
            print("No games available.")
        else:
            for game in self.inventory:
                game.display_info()

    # Sell a game
    def sell_game(self, game_id, quantity):
        game = self.search_game(game_id)

        if game is None:
            raise ValueError("Game not found.")

        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        if quantity > game.get_stock():
            raise ValueError("Not enough stock.")

        total = game.get_price() * quantity
        game.update_stock(-quantity)

        return total

    # Magic method
    def __len__(self):
        return len(self.inventory)

    # Load inventory from CSV
    def load_inventory(self, filename):
        with open(filename, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)
            self.inventory = []
            for row in reader:
                if len(row) != 5:
                    raise ValueError("Invalid inventory row.")
                game = VideoGame(int(row[0]), row[1], row[2],
                                 float(row[3]), int(row[4]))
                self.add_game(game)

    # Save inventory to CSV
    def save_inventory(self, filename):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["game_id", "title", "platform", "price", "stock"])
            for game in self.inventory:
                writer.writerow([game.game_id, game.title, game.platform,
                                 game.get_price(), game.get_stock()])
