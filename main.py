from video_game import VideoGame
from game_shop import GameShop

shop = GameShop("Video Game Shop")
filename = "games.csv"

# Load inventory
try:
    shop.load_inventory(filename)
except (OSError, ValueError) as error:
    print("Unable to load inventory:", error)
    raise SystemExit

# Main menu
while True:
    print("\n==============================")
    print("       VIDEO GAME SHOP")
    print("==============================")
    print("1. View all games")
    print("2. Search for a game")
    print("3. Purchase a game")
    print("4. Add a game")
    print("5. Remove a game")
    print("6. Update inventory")
    print("7. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            shop.display_games()
            print("Total game listings:", len(shop))

        elif choice == "2":
            game_id = int(input("Enter game ID: "))
            game = shop.search_game(game_id)

            if game is None:
                print("Game not found.")
            else:
                game.display_info()

        elif choice == "3":
            game_id = int(input("Enter game ID: "))
            quantity = int(input("Enter quantity: "))

            total = shop.sell_game(game_id, quantity)
            shop.save_inventory(filename)

            print(f"Purchase total: ${total:.2f}")
            print("Purchase successful!")

        elif choice == "4":
            game_id = int(input("Enter game ID: "))
            title = input("Enter game title: ")
            platform = input("Enter platform: ")
            price = float(input("Enter price: "))
            stock = int(input("Enter stock: "))

            game = VideoGame(
                game_id, title, platform, price, stock
            )

            shop.add_game(game)
            shop.save_inventory(filename)
            print("Game added successfully!")

        elif choice == "5":
            game_id = int(input("Enter game ID: "))

            shop.remove_game(game_id)
            shop.save_inventory(filename)
            print("Game removed successfully!")

        elif choice == "6":
            game_id = int(input("Enter game ID: "))
            game = shop.search_game(game_id)

            if game is None:
                raise ValueError("Game not found.")

            stock = int(input("Enter new stock: "))
            game.set_stock(stock)

            shop.save_inventory(filename)
            print("Inventory updated successfully!")

        elif choice == "7":
            shop.save_inventory(filename)
            print("Thank you for visiting!")
            break

        else:
            print("Invalid choice. Please try again.")

    except ValueError as error:
        print("Error:", error)

    except OSError:
        print("Error: Unable to save inventory.")
