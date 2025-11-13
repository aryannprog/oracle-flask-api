from flask import Flask, request, jsonify
from sqlalchemy import create_engine, text
import cx_Oracle
 
app = Flask(__name__)
 
# Oracle DB credentials
DIALECT = 'oracle'
SQL_DRIVER = 'cx_oracle'
USERNAME = 'UREVAMP_ADMIN'  # enter your username
PASSWORD = 'urevamp321'  # enter your password
HOST = '10.62.210.116'  # enter the oracle db host url
PORT = 32116  # enter the oracle port number
SERVICE = 'UQREVAMP'  # enter the oracle db service name
 
# Connection string for SQLAlchemy
# Example: oracle+cx_oracle://user:pass@host:port/?service_name=UQREVAMP
CONN_STR = f"{DIALECT}+{SQL_DRIVER}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/?service_name={SERVICE}"
 
# Create DB engine
engine = create_engine(CONN_STR)
 
 
@app.route('/')
def home():
    return jsonify({"message": "Oracle Flask API is running"})
 
 
@app.route('/table1', methods=['GET'])
def get_table1_data():
    """
    Example endpoint to fetch rows from TABLE_1 based on an ID.
    Usage: GET /table1?id=123
    """
    record_id = request.args.get('id')
    if not record_id:
        return jsonify({"error": "Missing required parameter: id"}), 400
 
    query = text("SELECT * FROM ( select * from COQ_MAIN order by timestamp desc) where quote_id = :id")
 
    with engine.connect() as conn:
        result = conn.execute(query, {"id": record_id})
        rows = [dict(row._mapping) for row in result]
 
    return jsonify(rows)
 
 
@app.route('/table2', methods=['GET'])
def get_table2_data():
    """
    Example endpoint to fetch rows from TABLE_2 based on an ID.
    Usage: GET /table2?id=123
    """
    record_id = request.args.get('id')
    if not record_id:
        return jsonify({"error": "Missing required parameter: id"}), 400
 
    query = text("SELECT * FROM ( select * from COQ_PAYMENT_MASTER order by timestamp desc) where quote_id = :id")
 
    with engine.connect() as conn:
        result = conn.execute(query, {"id": record_id})
        rows = [dict(row._mapping) for row in result]
 
    return jsonify(rows)
 
 
if __name__ == '__main__':
    # Run on all interfaces so Unqork or API gateway can reach it
    app.run(host='0.0.0.0', port=5000, debug=True)
 