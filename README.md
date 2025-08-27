# OOP Assignment

This project demonstrates key Object-Oriented Programming (OOP) concepts in Python, including class creation, inheritance, encapsulation, and polymorphism.

---

## 1. Vehicle Polymorphism (`vehicles.py`)

- **Vehicle**: A base class with a generic `move()` method.
- **Car** and **Plane**: Subclasses that override the `move()` method to provide specific behaviors.
    - `Car.move()` prints `"Driving 🚗"`
    - `Plane.move()` prints `"Flying ✈️"`

**Polymorphism Example:**
```python
vehicles = [Car(), Plane()]
for v in vehicles:
    v.move()
# Output:
# Driving 🚗
# Flying ✈️
```
This shows how different subclasses can implement the same method in their own way.

---

## 2. Book & EBook Classes (`book.py`)

- **Book**: Represents a book with attributes for title, author, and pages.
    - Demonstrates encapsulation by using a protected `_pages` attribute.
    - Methods include `description()`, `read()`, `get_pages()`, and `set_pages()`.

- **EBook**: Inherits from `Book` and adds a `file_size_mb` attribute.
    - Overrides `description()` to include file size.
    - Adds a `download()` method.

**Example:**
```python
book = Book("1984", "George Orwell", 328)
ebook = EBook("Digital Fortress", "Dan Brown", 356, 2.5)
print(book.description())
print(ebook.description())
ebook.download()
```

---

## How to Run

1. Open the desired Python file (`vehicles.py` or `book.py`).
2. Run the file in your terminal:
   ```sh
   python3 vehicles.py
   ```
   or
   ```sh
   python3 book.py
   ```

---

## Concepts Demonstrated

- Class Design & Constructors
- Inheritance
- Encapsulation
- Polymorphism
