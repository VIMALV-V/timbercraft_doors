# Copyright (c) 2026, Vimal and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import flt


class WoodOffcut(Document):
    pass


@frappe.whitelist()
def find_offcuts(material, length, width, thickness):

    length = flt(length)
    width = flt(width)
    thickness = flt(thickness)

    if not material or min(length, width, thickness) <= 0:
        frappe.throw("Enter valid material and dimensions")

    offcuts = frappe.get_list(
        "Wood Offcut",
        filters={
            "material": material,
            "status": "Available",
            "length": [">=", length],
            "width": [">=", width],
            "thickness": thickness
        },
        fields=[
            "name",
            "length",
            "width",
            "thickness",
            "warehouse"
        ],
        page_length=0
    )

    for row in offcuts:
        row.excess_area = (
            row.length * row.width
        ) - (length * width)

    offcuts.sort(key=lambda row: row.excess_area)

    return offcuts