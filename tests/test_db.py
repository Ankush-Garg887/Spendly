import pytest
from app import app
from database.db import get_db, init_db
import os

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['DATABASE'] = 'database/test_spendly.db'

    with app.app_context():
        init_db()

    with app.test_client() as client:
        yield client

    if os.path.exists('database/test_spendly.db'):
        os.remove('database/test_spendly.db')

def test_landing_page(client):
    response = client.get('/')
    assert response.status_code == 200

def test_terms_page(client):
    response = client.get('/terms')
    assert response.status_code == 200

def test_privacy_page(client):
    response = client.get('/privacy')
    assert response.status_code == 200

def test_database_init(client):
    with app.app_context():
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        # Just check that tables exist or query them directly
        cursor.execute("SELECT * FROM users;")
        users = cursor.fetchall()
        assert users == []
