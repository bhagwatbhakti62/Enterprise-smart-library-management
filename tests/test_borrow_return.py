import pytest
from database.db import db
from app.services.library_service import LibraryService

@pytest.fixture(autouse=True)
def run_around_tests():
    db.reset()
    yield
    db.reset()

def test_borrow_and_return_book_lifecycle():
    initial_avail = db.books["B001"]["available_copies"]
    loan = LibraryService.borrow_book("U101", "B001")
    assert loan["status"] == "ACTIVE"
    assert db.books["B001"]["available_copies"] == initial_avail - 1
    return_record = LibraryService.return_book("U101", "B001")
    assert return_record["status"] == "RETURNED"
    assert db.books["B001"]["available_copies"] == initial_avail

def test_student_quota_enforcement():
    for i in range(1, 5):
        LibraryService.add_book(f"B{i}0", f"Book {i}", "Auth", f"{i}{i}{i}", 5)
    LibraryService.borrow_book("U101", "B10")
    LibraryService.borrow_book("U101", "B20")
    LibraryService.borrow_book("U101", "B30")
    with pytest.raises(ValueError, match="quota exceeded"):
        LibraryService.borrow_book("U101", "B40")
