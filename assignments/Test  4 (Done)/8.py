books = {
    "Ernest Hemingway": "The Old Man and the Sea",
    "Mark Twain": "The Adventures of Tom Sawyer",
    "F. Scott Fitzgerald": "The Great Gatsby",
    "Harper Lee": "To Kill a Mockingbird",
    "Stephen King": "The Shining",
    "Jack London": "White Fang"
}

correct_answers = 0

print("Guess the author of the book (enter first and last name in English):")

for author, title in books.items():
    user_answer = input(f'\nWho wrote "{title}"? ')

    if user_answer.strip().lower() == author.lower():
        print("Correct!")
        correct_answers += 1
    else:
        print(f"Wrong. The correct answer is: {author}")

print(f"\nTotal correct answers: {correct_answers} out of {len(books)}")