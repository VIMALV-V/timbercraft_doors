import frappe
from frappe.desk.form import assign_to

def create_rework_task(doc, method=None):
    if doc.status != "Rejected" or doc.reference_type != "Job Card":
        return
    if doc.quality_inspection_template != "In Process Door Inspection":
        return
    departments = {
        "Cutting Accuracy Verified": "Cutting",
        "Assembly Strength": "Assembly",
        "Surface Smoothness": "Finishing",
        "Free from Visible Cracks": "Machining",
        "Design Matches Specification": "Assembly"
    }

    company = frappe.db.get_value("Job Card", doc.reference_name, "company")

    for row in doc.readings:
        if not row.reading_value:
            frappe.throw(f"Enter a reading value for {row.specification}")
        if row.status != "Rejected":
            continue
        department_name = departments.get(row.specification)

        if not department_name:
            frappe.throw(f"No department mapped for {row.specification}")
        
        department = frappe.db.get_value("Department", {
            "department_name": department_name,
            "company": company
        
        },"name")

        if not department:
            frappe.throw(f"Department {department_name} not found")

        employee = frappe.db.get_value("Employee", {
            "department": department,
            "company": company,
            "status": "Active",
            "user_id": ["is","set"]
        },"user_id")

        if not employee:
            frappe.throw(f"No employee available in {department}")

        if frappe.db.exists("Task",{
            "custom_quality_inspection": doc.name,
            "custom_defect_parameter": row.specification
        }):
            continue

        task =frappe.get_doc({
            "doctype": "Task",
            "subject":f"Rework - {row.specification}",
            "priority":"High",
            "description":f"Quality inspection failed for {doc.item_code}",
            "custom_quality_inspection": doc.name,
            "custom_job_card": doc.reference_name,
            "custom_defect_parameter": row.specification,
            "custom_responsible_department": department,
        })

        task.insert()

        assign_to.add({
            "assign_to": [employee],
            "doctype": "Task",
            "name": task.name,
            "description": task.subject
        })

        frappe.msgprint(
            f"Rework task {task.name} assigned to {employee}"
        )

