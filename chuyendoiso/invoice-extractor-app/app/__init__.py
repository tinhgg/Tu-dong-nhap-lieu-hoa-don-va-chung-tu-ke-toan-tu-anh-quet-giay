from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Cấu hình SQL Server với Windows Authentication
app.config['SQLALCHEMY_DATABASE_URI'] = (
    "mssql+pyodbc://BONGIU\\tinh@BONGIU/InvoiceDB"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

from app import routes, models  # Import models sau khi tạo db
