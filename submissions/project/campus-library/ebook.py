from book import Book


class EBook(Book):
    def __init__(self, title, author, file_size_mb):
        super().__init__(title, author)
        self.file_size_mb = file_size_mb

    def describe(self):
        return f"{self.title} by {self.author} (e-book, {self.file_size_mb} MB)"

    def loan_days(self):
        return 7
