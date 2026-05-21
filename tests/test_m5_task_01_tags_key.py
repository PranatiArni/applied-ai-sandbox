"""M5 Task 1 — every persisted note carries a `tags` key (list of strings).

For Task 1, the form has no tag input yet (Task 3 adds that). So a brand-new
note should land in app.notes with tags == [].
"""


def test_new_note_has_tags_key_defaulting_to_empty_list(client, app):
    app.notes.clear()
    r = client.post(
        "/notes/new", data={"title": "First", "body": "Hello world"},
    )
    assert r.status_code in (302, 303)
    assert len(app.notes) == 1
    note = app.notes[0]
    assert "tags" in note, "note dict should have a 'tags' key"
    assert note["tags"] == [], "default tags should be an empty list"


def test_tags_is_a_list_type(client, app):
    app.notes.clear()
    client.post("/notes/new", data={"title": "T", "body": "B"})
    assert isinstance(app.notes[0]["tags"], list)
