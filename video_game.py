class VideoGame:
    # Constructor
    def __init__(self, game_id, title, platform, price, stock):
        self.game_id = game_id
        self.title = title
        self.platform = platform
        self.set_price(price)
        self.set_stock(stock)

    # Price getter
    def get_price(self):
        return self._price

    # Price setter
    def set_price(self, price):
        if price < 0:
            raise ValueError("Price cannot be negative.")
        self._price = price

    # Stock getter
    def get_stock(self):
        return self._stock

    # Stock setter
    def set_stock(self, stock):
        if stock < 0:
            raise ValueError("Stock cannot be negative.")
        self._stock = stock

    # Update stock quantity
    def update_stock(self, quantity):
        self.set_stock(self._stock + quantity)

    # Display game information
    def display_info(self):
        print(self)

    # Magic method
    def __str__(self):
        return (f"ID: {self.game_id} | "
                f"Title: {self.title} | "
                f"Platform: {self.platform} | "
                f"Price: ${self._price:.2f} | "
                f"Stock: {self._stock}")
