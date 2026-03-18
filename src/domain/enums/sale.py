import enum


class PaymentMethod(str, enum.Enum):
    CASH = "CASH"
    CARD = "CARD"
    BANK = "BANK"
    QR = "KASPI_QR"
    MIXED = "MIXED"


class SaleStatus(str, enum.Enum):
    COMPLETED = "COMPLETED"
    RETURNED = "RETURNED"
    PARTIALLY_RETURNED = "PARTIALLY_RETURNED"


class SaleType(str, enum.Enum):
    PIECE = "PIECE"
    WEIGHT = "WEIGHT"


class RefundMethod(str, enum.Enum):
    CASH = "CASH"
    CARD = "CARD"
    KASPI_QR = "KASPI_QR"
