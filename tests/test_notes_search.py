"""Acceptance tests for the /notes search feature.

Search is case-insensitive, matches title OR body, and treats an empty
or whitespace-only `q` as "no filter".
"""


def _seed(app):
    app.notes.clear()
    app.notes.extend([
        {"title": "Grocery list", "body": "milk, eggs, bread", "tags": []},
        {"title": "Reading", "body": "Finish the React docs", "tags": []},
        {"title": "Workout", "body": "5k run on Saturday", "tags": []},
    ])


def test_no_query_returns_all_notes(client, app):
    _seed(app)
    r = client.get("/notes")
    assert r.status_code == 200
    assert b"Grocery list" in r.data
    assert b"Reading" in r.data
    assert b"Workout" in r.data


def test_query_filters_by_title(client, app):
    _seed(app)
    r = client.get("/notes?q=workout")
    assert r.status_code == 200
    assert b"Workout" in r.data
    assert b"Grocery list" not in r.data
    assert b"Reading" not in r.data


def test_query_filters_by_body(client, app):
    _seed(app)
    r = client.get("/notes?q=eggs")
    assert r.status_code == 200
    assert b"Grocery list" in r.data
    assert b"Workout" not in r.data


def test_query_is_case_insensitive(client, app):
    _seed(app)
    r = client.get("/notes?q=REACT")
    assert r.status_code == 200
    assert b"Reading" in r.data
    assert b"Workout" not in r.data


def test_whitespace_only_query_returns_all(client, app):
    _seed(app)
    r = client.get("/notes?q=%20%20%20")
    assert r.status_code == 200
    assert b"Grocery list" in r.data
    assert b"Reading" in r.data
    assert b"Workout" in r.data


def test_no_matches_shows_empty_state(client, app):
    _seed(app)
    r = client.get("/notes?q=zzznopezzz")
    assert r.status_code == 200
    assert b"Grocery list" not in r.data
    assert b'No notes match "zzznopezzz"' in r.data


def test_search_input_is_rendered(client, app):
    _seed(app)
    r = client.get("/notes")
    assert b'name="q"' in r.data
