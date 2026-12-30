import frappe

def check_change_request(doc, method=None):

    pending = frappe.db.exists("Door Change Request", {
        "work_order": doc.work_order,
        "docstatus": 0
    })

    if pending:
        frappe.throw(
            f"Production is on hold due to pending change request {pending}"
        )