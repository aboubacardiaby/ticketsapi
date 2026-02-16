from flask import Flask, jsonify, request
from config import Config   
import os
import pyodbc
from  waitress import serve
from models.ticket import db, Ticket


app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)    

@app.route('/tickets', methods=['POST'])
def create_ticket():
    data = request.get_json()
    if not data or 'title' not in data or 'description' not in data:
        return jsonify({'error': 'Title and description are required'}), 400
    new_ticket = Ticket(title=data['title'], description=data['description'])
    db.session.add(new_ticket)  
    db.session.commit()
    return jsonify({'message': 'Ticket created successfully', 'ticket': {
        'id': new_ticket.id,
        'title': new_ticket.title,
        'description': new_ticket.description,
        'status': new_ticket.status,
        'created_at': new_ticket.created_at,
        'updated_at': new_ticket.updated_at
    }}), 201 





if __name__ == '__main__':
    with app.app_context():
        db.create_all()  
    port = int(os.environ.get('PORT', 9000))
    serve(app, host='0.0.0.0', port=port)