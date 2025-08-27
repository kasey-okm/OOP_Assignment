class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self._pages = pages  # Encapsulated attribute

    def description(self):
        return f"'{self.title}' by {self.author}, {self._pages} pages"

    def read(self):
        print(f"You start reading '{self.title}'.")

    def get_pages(self):
        return self._pages

    def set_pages(self, pages):
        if pages > 0:
            self._pages = pages
        else:
            print("Page count must be positive.")

class EBook(Book):
    def __init__(self, title, author, pages, file_size_mb):
        super().__init__(title, author, pages)
        self.file_size_mb = file_size_mb

    def description(self):
        return f"'{self.title}' (eBook) by {self.author}, {self._pages} pages, {self.file_size_mb}MB"

    def download(self):
        print(f"Downloading '{self.title}' ({self.file_size_mb}MB)...")