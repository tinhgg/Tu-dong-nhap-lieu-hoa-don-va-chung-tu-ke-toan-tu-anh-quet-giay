from app import db
from datetime import datetime

class Invoice(db.Model):
    __tablename__ = 'Invoices'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    so_hoa_don = db.Column(db.String(50), nullable=True)
    ngay_hoa_don = db.Column(db.String(50), nullable=True)
    ten_khach_hang = db.Column(db.String(255), nullable=True)
    dia_chi = db.Column(db.String(500), nullable=True)
    tong_tien = db.Column(db.Integer, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __init__(self, so_hoa_don, ngay_hoa_don, ten_khach_hang, dia_chi, tong_tien):
        self.so_hoa_don = so_hoa_don
        self.ngay_hoa_don = ngay_hoa_don
        self.ten_khach_hang = ten_khach_hang
        self.dia_chi = dia_chi
        self.tong_tien = tong_tien

    def to_dict(self):
        return {
            'id': self.id,
            'so_hoa_don': self.so_hoa_don,
            'ngay_hoa_don': self.ngay_hoa_don,
            'ten_khach_hang': self.ten_khach_hang,
            'dia_chi': self.dia_chi,
            'tong_tien': self.tong_tien,
            'created_at': self.created_at.strftime("%Y-%m-%d %H:%M:%S")
        }
