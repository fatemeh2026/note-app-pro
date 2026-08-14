import pytest
from app.models import Note
from unittest.mock import patch

def test_create_note_success(client, token):
    response=client.post(
        "/notes/",
        json={
            "title": "test nore",
            "content": "this is a test content"
        },
        headers={"Authorization":f"Bearer {token}"}
    )
    assert response.status_code==200

def test_get_notes(client, token):
    response=client.get(
        "/notes/",
        headers={"Authorization":f"Bearer {token}"}
    )
    assert response.status_code == 200

def test_get_note_by_id(client, token, user_note):
    response=client.get(
        f"/notes/{user_note.id}",
        headers={"Authorization":f"Bearer {token}"}
    )
    print("NOTE ID:", user_note.id)
    print("STATUS:", response.status_code )
    print("BODY:", response.get_json())
    assert response.status_code == 200


def test_get_note_not_found(client, token):
    response=client.get(
        "/notes/9999999",
        headers={"Authorization":f"Bearer {token}"}
    )
   
    
    assert response.status_code == 404




def test_update_note_succrss(client, token, user_note):
    response=client.put(
        f"/notes/{user_note.id}",
        json={
            "title":"updated title",
            "content": " this is updated content  "
        },
        headers={"Authorization":f"Bearer {token}"}
    )
    
    assert response.status_code == 200

def test_update_note_not_found(client, token):
    response=client.put(
        "/notes/99999",
        json={
            "title":"updated title",
            "content": "updated content "
        },
        headers={"Authorization":f"Bearer {token}"}
    )
    
    assert response.status_code == 404



def test_delete_note_succrss(client, token, user_note):
    response=client.delete(
        f"/notes/{user_note.id}",
        headers={"Authorization":f"Bearer {token}"}
    )
    
    assert response.status_code == 200


def test_delete_note_not_found(client, token):
    response=client.delete(
        "/notes/999999",
        headers={"Authorization":f"Bearer {token}"}
    )
    
    assert response.status_code == 404





def test_uplosd_file_success(client, token, user_note): #UPLOD
    with open("tests/test_image.jpg", "rb") as image:
         with patch("app.notes.routes.secure_filename",
                    return_value="test_image.jpg") as mock_secure_filename:
            response= client.post(
             "/notes/",
             data={
                 "title":"Test note",
                 "content":"test content",
                 "image": (image,"test_image.jpg"),
                 
             },
             headers={"Authorization":f"Bearer {token}"},
             content_type="multipart/form-data"
         )

    assert response.status_code == 200
    mock_secure_filename.assert_called_once()


def test_uplosd_file_missing(client, token, user_note):

    response= client.post(
             "/notes/",
             data={
                 "title":"Test note",
                 "content":"test content"
                 
             },
             headers={"Authorization":f"Bearer {token}"},
             content_type="multipart/form-data"
         )

    assert response.status_code == 400


def test_uplosd_file_invalid_extension(client, token, user_note):
    with open("tests/test_image.jpg", "rb") as file:
         with patch("app.notes.routes.allow_file",
                    return_value= False) as mock_allow_file:
            response= client.post(
             "/notes/",
             data={
                 "title":"Test note",
                 "content":"test content",
                 "image": (file,"test_image.txt"),
                 
             },
             headers={"Authorization":f"Bearer {token}"},
             content_type="multipart/form-data"
         )

         print(mock_allow_file.call_count)
         print(mock_allow_file.call_args_list)

    assert response.status_code == 400
    mock_allow_file.assert_called_once == 3



def test_uplosd_file_too_large(client, token): #limited 1 MB
        large_file= b"x" * (2 * 1024 * 1024)
        response= client.post(
             "/notes/",
             data={
                 "title":"Test note",
                 "content":"test content",
                 "image": (large_file,"test_image.txt"),
                 
             },
             headers={"Authorization":f"Bearer {token}"},
             content_type="multipart/form-data"
         )

        assert response.status_code == 400

def test_uplosd_file_without_token(client):
    with open("tests/test_image.jpg", "rb") as file:
         response= client.post(
             "/notes/",
             data={
                 "title":"Test note",
                 "content":"test content",
                 "image": (file,"test_image.txt"),
                 
             },
             content_type="multipart/form-data"
         )

    assert response.status_code == 401




def test_get_notes_pgination(client, token, database, user): #PGINATION

    for i in range(5):
        note= Note(
            title=f"Note {i}",
            content=f"content{i}",
            user_id=user.id
        )

        database.session.add(note)
        database.session.commit()

    response=client.get(
        "/notes/?page=1&per_page=2",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200




def test_get_notes_page(client, token, database, user): 

    for i in range(5):
        note= Note(
            title=f"Note {i}",
            content=f"content{i}",
            user_id=user.id
        )

        database.session.add(note)
        database.session.commit()

    response=client.get(
        "/notes/?page=2&per_page=2",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200


def test_get_notes_per_page(client, token, database, user): 

    for i in range(5):
        note= Note(
            title=f"Note {i}",
            content=f"content{i}",
            user_id=user.id
        )

        database.session.add(note)
    database.session.commit()

    response=client.get(
        "/notes/?page=1&per_page=3",
        headers={"Authorization": f"Bearer {token}"}
    )
    data= response.get_json()


    assert response.status_code == 200
    assert data["page"] == 1
    assert data["total"] == 5
    assert len(data["notes"]) == 3


def test_filter_note(client, token, user, database): #FILTERING

    notes=[
        Note(title="python", content="Backend", user_id=user.id),
        Note(title="flask", content="API", user_id=user.id),
        Note(title="python", content="Tsting", user_id=user.id)
    ]

    database.session.add_all(notes)
    database.session.commit()

    response= client.get(
        "/notes/?title=python",
        headers={"Authorization": f"Bearer {token}"}
    )

    data=response.get_json()

    assert response.status_code== 200
    assert len(data["notes"]) == 2

    for note in data["notes"]:
        assert note["title"] == "python"




def test_sort_note_ascending(client, token, user, database): #SORTING

    notes=[
        Note(title="python", content="A", user_id=user.id),
        Note(title="flask", content="B", user_id=user.id),
        Note(title="API", content="C", user_id=user.id)
    ]

    database.session.add_all(notes)
    database.session.commit()

    response= client.get(
        "/notes/?sort_by=title&order=asc",
        headers={"Authorization": f"Bearer {token}"}
    )

    data=response.get_json()

    assert response.status_code== 200


def test_sort_note_descending(client, token, user, database): #SORTING

    notes=[
        Note(title="python", content="A", user_id=user.id),
        Note(title="flask", content="B", user_id=user.id),
        Note(title="API", content="C", user_id=user.id)
    ]

    database.session.add_all(notes)
    database.session.commit()

    response= client.get(
        "/notes/?sort_by=title&order=desc",
        headers={"Authorization": f"Bearer {token}"}
    )

    data=response.get_json()

    assert response.status_code== 200