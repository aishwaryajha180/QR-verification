import pytest
from backend.database.database_handler import DatabaseHandler

def test_db_insert_retrieve(tmp_path):
    db_file = tmp_path / "test.db"
    db = DatabaseHandler(str(db_file))
    db.create_table()

    db.save_certificate("CERT1", "User1", b"sampledata")
    record = db.get_certificate("CERT1")

    assert record is not None
    assert record[0] == "CERT1"
    assert record[1] == "User1"
    assert record[2] == b"sampledata"
