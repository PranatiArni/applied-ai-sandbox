"""M5 Task 3 — the new-note form accepts and saves tags.

The form has a `tags` text input; on POST, the comma-separated value is
parsed (via parse_tags) and stored on the note dict.
"""


def test_post_with_tags_saves_them_on_the_note(client, app):
    app.notes.clear()
    r = client.post(
        "/notes/new",
        data={"title": "Lunch", "body": "Burrito", "tags": "personal, food"},
    )
    assert r.status_code in (302, 303)
    assert app.notes[0]["tags"] == ["personal", "food"]


def test_post_without_tags_field_defaults_to_empty_list(client, app):
    app.notes.clear()
    r = client.post(
        "/notes/new", data={"title": "T", "body": "B"},
    )
    assert r.status_code in (302, 303)
    assert app.notes[0]["tags"] == []


def test_post_with_empty_tags_field_defaults_to_empty_list(client, app):
    app.notes.clear()
    r = client.post(
        "/notes/new", data={"title": "T", "body": "B", "tags": "   "},
    )
    assert r.status_code in (302, 303)
    assert app.notes[0]["tags"] == []


def test_tags_are_normalized_via_parse_tags(client, app):
    app.notes.clear()
    client.post(
        "/notes/new",
        data={"title": "T", "body": "B", "tags": "Work, work, PERSONAL"},
    )
    assert app.notes[0]["tags"] == ["work", "personal"]


def test_new_note_form_has_tags_input(client):
    r = client.get("/notes/new")
    assert r.status_code == 200
    body = r.data.decode()
    assert 'name="tags"' in body
