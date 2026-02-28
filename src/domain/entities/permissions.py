from dataclasses import dataclass


@dataclass
class Permissions:
    can_edit_product: bool
    can_give_discount: bool
    can_do_receipt: bool
    can_do_inventory: bool
    can_view_reports: bool
    can_view_others_ops: bool
    can_manage_team: bool
