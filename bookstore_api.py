import requests

# mockapi.io books resource URL (no trailing slash)
API_URL = "https://6b093bcc6a4ecd58b0071cca.mockapi.io/books"


def get_books():
    """GET all books."""
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        print("GET all books")
        print("Status code:", response.status_code)
        print("Response:", response.json())
        return response.json()
    except requests.exceptions.HTTPError as err:
        print("HTTP error during GET:", err)


def get_book(book_id):
    """GET a single book by id."""
    try:
        response = requests.get(f"{API_URL}/{book_id}")
        response.raise_for_status()
        print(f"GET book {book_id}")
        print("Status code:", response.status_code)
        print("Response:", response.json())
        return response.json()
    except requests.exceptions.HTTPError as err:
        print(f"HTTP error during GET for id {book_id}: {err}")
        print("Status code:", err.response.status_code)


def add_book(book):
    """POST a new book (expects 201)."""
    try:
        response = requests.post(API_URL, json=book)
        response.raise_for_status()
        print("POST new book")
        print("Status code:", response.status_code)
        print("Response:", response.json())
        return response.json()
    except requests.exceptions.HTTPError as err:
        print("HTTP error during POST:", err)


def update_book(book_id, book):
    """PUT: replace an existing book. The id goes in the URL path."""
    try:
        response = requests.put(f"{API_URL}/{book_id}", json=book)
        response.raise_for_status()
        print(f"PUT book {book_id}")
        print("Status code:", response.status_code)
        print("Response:", response.json())
        return response.json()
    except requests.exceptions.HTTPError as err:
        print(f"HTTP error during PUT for id {book_id}: {err}")


def delete_book(book_id):
    """DELETE a book by id."""
    try:
        response = requests.delete(f"{API_URL}/{book_id}")
        response.raise_for_status()
        print(f"DELETE book {book_id}")
        print("Status code:", response.status_code)
        return response.status_code
    except requests.exceptions.HTTPError as err:
        print(f"HTTP error during DELETE for id {book_id}: {err}")


if __name__ == "__main__":
    # a. GET all books
    print("--- a. GET all books ---")
    get_books()

    # b. POST a 6th book
    print("\n--- b. POST a new book ---")
    new_book = {
        "title": "Deep Work",
        "author": "Cal Newport",
        "rating": "8",
    }
    add_book(new_book)

    # c. PUT: replace book with id 2
    print("\n--- c. PUT (update) book 2 ---")
    updated_book = {
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "rating": "9",
    }
    update_book("2", updated_book)

    # d. DELETE book 3, then confirm it is gone (expect 404)
    print("\n--- d. DELETE book 3 and confirm ---")
    delete_book("3")
    print("Confirming deletion with GET on id 3:")
    get_book("3")

    # Final state
    print("\n--- Final list of books ---")
    get_books()
