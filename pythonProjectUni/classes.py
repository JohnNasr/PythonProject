class Books:
    """
    A class to represent a collection of books.
    """

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"{self.title} by {self.author} in {self.year}"