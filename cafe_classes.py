import csv


class Station:
    """This manages the stations."""

    def __init__(self, number, price_per_hour):
        """This creates a station with an id number and the price per hour"""
        self.number = number
        self.price_per_hour = price_per_hour
        self.player = None

    def status(self):
        """This prints the status of the station"""
        if self.player is None:
            return f"Station {self.number} is empty"
        else:
            return f"Station {self.number} is occupied"

    def is_free(self):
        """This prints true when a pc is not occupied."""
        return self.player is None

    def start(self, player):
        """Start a session unless occupied."""
        if not self.is_free():
            raise ValueError("Station busy")
        self.player = player

    def stop(self):
        """Left the station."""
        self.player = None


class Session:
    """One full session."""

    def __init__(self, player, station, hours):
        """Start a session."""
        self.player = player
        self.station = station
        self.hours = hours

    def price(self):
        """Price for this session."""
        return self.hours * self.station.price_per_hour

    def is_affordable(self):
        """This prints whether the user can afford the session or not"""
        return self.player.balance >= self.price()

    def end(self):
        """Marks session ending."""
        self.player.pay(self.price())
        self.player.add_hours(self.hours)
        self.station.stop()

    def receipt(self):
        """This prints a receipt for the session."""
        return f"Station {self.station.number}: {self.hours}h= {self.price()}€"


class Player:
    """The Player class represents a customer."""

    def __init__(self, name, balance):
        """Creates a new player object along with their balance."""
        self.name = name
        self.balance = balance
        self.hours = 0

    def s_player(self): # Saved player
        """This prints the users name, balance, and hours"""
        return self.name, self.balance, self.hours

    def add_credit(self, amount):
        """This allows the user to top-up their balance."""
        self.balance += amount

    def pay(self, amount):
        """This is the amount the player pays, if they have enough."""
        if amount > self.balance:
            raise ValueError("Not enough money")
        self.balance -= amount

    def add_hours(self, hours):
        """This adds played hours to the total."""
        self.hours += hours


class Cafe:
    """The gaming cafe which includes players and stations."""

    def __init__(self):
        """This makes the cafe with 5 unoccupied stations."""
        self.players = {}
        self.stations = [
            Station(1, 10),
            Station(2, 10),
            Station(3, 10),
            Station(4, 10),
            Station(5, 10)
        ]
        self.sessions = {}

    def find_station(self, number):
        """This prints the station with this number"""
        for station in self.stations:
            if station.number == number:
                return station
        raise ValueError("Station not found")

    def add_player(self, name, balance):
        """Adds a new player"""
        if name in self.players:
            raise ValueError("Player already exists")
        self.players[name] = Player(name, balance)

    def find_player(self, name):
        """This prints the player with the given name."""
        if name not in self.players:
            raise ValueError("Player does not exist")
        return self.players[name]

    def save(self, filename):
        """Saves the players to a file."""

        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['name', 'balance', 'hours'])

            for player in self.players.values():
                writer.writerow(player.s_player())

    def load(self, filename):
        """Loads the players from a file."""

        try:
            with open(filename, 'r') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    player = Player(row['name'], int(row['balance']))
                    player.hours = int(row['hours'])
                    self.players[player.name] = player
        except FileNotFoundError:
            print("No save file yet")