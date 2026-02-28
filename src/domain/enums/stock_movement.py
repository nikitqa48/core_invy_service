import enum


class StockMovementType(str, enum.Enum):
    SALE = "SALE"
    RETURN = "RETURN"
    RECEIPT = "RECEIPT"
    INVENTORY_SURPLUS = "INVENTORY_SURPLUS"
    INVENTORY_SHORTAGE = "INVENTORY_SHORTAGE"
