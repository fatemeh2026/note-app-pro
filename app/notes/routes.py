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
from app.auth.decorators import permission_required

@notes_bp.route("/", methods=['POST'])
@jwt_required()
@permission_required("create_note")

def create_note():
     user_id=int(get_jwt_identity())

     title=request.form.get("title")
     content=request.form.get("content")

     error=validater_note(title, content)
     if error:
          return jsonify({"error": error})


     file= request.files.get("image")
     if not file:
          return jsonify({"error":"file id required"}), 400
     

     print("FILE:", file)
     print("FILENAME:", file.filename if file else None)
     print("ALLOW:", allow_file(file.filename) if file else None)
     

     
     filename= secure_filename(file.filename)
     print("FILENAME:", filename)
     print("ALLOW:", allow_file(filename))

     if not allow_file(filename):
          return jsonify({"error":"Invalid file extension"}), 400
     
     file.save(os.path.join(current_app.config["UPLOAD_FOLDER"], filename))
     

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
@permission_required("read_note")

def get_notes():

     user_id=int(get_jwt_identity())

     title=request.args.get("title")

     query= Note.query.filter_by(user_id=user_id)

     if title:
          query=query.filter(Note.title.ilike(f"%{title}%"))

          

     sort= request.args.get("sort", "created_at")

     if sort == "created_at":
          query= query.order_by(Note.created_at.asc())
     elif sort == "-created_at":
          query=query.order_by(Note.created_at.desc())

     if sort == "title":
          query= query.order_by(Note.title.asc())
     elif sort == "-title":
          query= query.order_by(Note.title.desc())

     if sort == "updated_at":
          query= query.order_by(Note.updated_at.asc())
     elif sort == "-updated_at":
          query= query.order_by(Note.updated_at.desc())


     page= request.args.get("page", 1, type=int)
     per_page=request.args.get("per_page", 10 , type=int)

     notes=query.paginate(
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
@permission_required("create_note")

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
@permission_required("update_note")
@note_owner_required

def update_note(note):

     user_id=int(get_jwt_identity())

     title=request.form.get("title")
     content=request.form.get("content")

     error=validater_note(title, content)
     if error:
          return jsonify({"error": error})
     
     note.title= title
     note.content=content
     db.session.commit()

     current_app.logger.info(
          f"Note updated. note id {note.id}, user id {user_id}"
     )

     return jsonify({"message": "Note updated "}), 200

@notes_bp.route("/<int:note_id>", methods=['DELETE'])
@jwt_required()
@permission_required("delete_note")
@note_owner_required
def delete_note(note):

     user_id= int(get_jwt_identity())

     
     db.session.delete(note)
     db.session.commit()

     current_app.logger.info(
          f"Note deleted. note id{note.id}, user id{note.user_id}"
     )

     return jsonify({"message": "Note deleted "}), 200




