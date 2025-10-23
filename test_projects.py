import pytest
from DAL import init_db, get_all_projects, add_project
import os
import sqlite3

TEST_DB = 'test_projects.db'

@pytest.fixture(autouse=True)
def setup_and_teardown(monkeypatch):
    # Patch DB_PATH to use a test database
    from DAL import DB_PATH as DAL_DB_PATH
    monkeypatch.setattr('DAL.DB_PATH', TEST_DB)
    # Initialize test DB
    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)
    init_db()
    yield
    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)

def test_database_connection():
    # Test if the test DB can be connected
    conn = sqlite3.connect(TEST_DB)
    try:
        cur = conn.cursor()
        cur.execute('SELECT name FROM sqlite_master WHERE type="table" AND name="projects";')
        assert cur.fetchone() is not None
    finally:
        conn.close()

def test_add_and_get_project():
    # Add a project and check retrieval
    add_project('Test Title', 'Test Description', 'test.png')
    projects = get_all_projects()
    assert len(projects) == 1
    assert projects[0][1] == 'Test Title'
    assert projects[0][2] == 'Test Description'
    assert projects[0][3] == 'test.png'
