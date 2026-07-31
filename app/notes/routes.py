from flask import request, jsonify
from flask_jwt_extended import get_jwt_identity,jwt_required
from app.models import Note
from app.extensions import db
from app.notes import notes_bp
from app.notes.validators import validater_note, allow_file
from app.notes.decorators import note_owner_required
from flask import current_app
from werkzeug.utils import secure_filename
import os

@notes_bp.route("/", methods=['POST'])
@jwt_required()
def create_note():
     user_id=int(get_jwt_identity())

     title=request.form.get("title")
     content=request.form.get("content")

     error=validater_note(title, content)
     if error:
          return jsonify({"error": error})


     file= request.files.get("image")
     filename=None

     if file and allow_file(filename):
          filename= secure_filename(file.filename)
     
     file.save(os.path.join(current_app.config["UPLOAD_FOLDER", filename]))
     

     note=Note(
          title=title,
          content=content, 
          image=filename,
          user_id=user_id
     )
     db.session.add(note)
     db.session.commit()

     current_app.logger.info(
          f"Note created. note id {note.id}, user id {user_id}"
     )

     return jsonify({"message": " Note created"}), 200

@notes_bp.route("/", methods=['GET'])
@jwt_required()
def get_notes():

     user_id=int(get_jwt_identity())

     title=request.args.get("title")

     query= Note.query.filter_by(user_id=user_id)

     if title:
          query=query.filter(Note.title.ilike(f"%{title}%"))


     query= query.order_by(Note.created_at.desc())




     page= request.args.get("page", 1, type=int)
     per_page=request.args.get("per_page", 10 , type=int)

     notes=Note.query.filter_by(user_id=user_id).paginate(
          page=page,
          per_page=per_page
     )
     result=[]

     for note in notes.items:
          result.append({
               "id": note.id,
               "title": note.title,
               "content": note.content,
               "created_at": note.created_at,
               "updated_at":note.updated_at
          })
          

     return jsonify({
          "page": notes.page,
          "pages": notes.pages,
          "total": notes.total,
          "notes":result}), 200


@notes_bp.route("/<int:note_id>", methods=['GET'])
@jwt_required()
@note_owner_required
def get_note(id):

     user_id=int(get_jwt_identity())

     note=Note.query.filter_by(user_id=user_id).first()

     return jsonify({
          "id": note.id,
          "title": note.title,
          "content": note.content,
          "created_at": note.created_at,
          "updated_at":note.updated_at
     }), 200


@notes_bp.route("/<int:note_id>", methods=['PUT'])
@jwt_required()
@note_owner_required
def update_note(note):

     user_id=int(get_jwt_identity())

     data=request.get_json()

     error=validater_note(data)
     if error:
          return jsonify({"error": error})
     
     note.title=data.get("title", note.title)
     note.content=data.get("content", note.content)

     db.session.commit()

     current_app.logger.info(
          f"Note updated. note id {note.id}, user id {user_id}"
     )

     return jsonify({"message": "Note updated "}), 200

@notes_bp.route("/<int:note_id>", methods=['DELETE'])
@jwt_required()
@note_owner_required
def delete_note(note):

     
     db.session.delete(note)
     db.session.commit()

     current_app.logger.info(
          f"Note deleted. note id{note.id}, user id{note.user_id}"
     )

     return jsonify({"message": "Note deleted "}), 200




