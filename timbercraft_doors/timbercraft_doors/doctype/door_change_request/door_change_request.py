# Copyright (c) 2026, Vimal and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.desk.doctype.notification_log.notification_log import enqueue_create_notification


class DoorChangeRequest(Document):
	def validate(self):
		if self.existing_value == self.requested_value:
			frappe.throw("Existing and requested values cannot be the same")

		if self.change_type == "Finish":
			operation = "Sanding and Finishing"
			impact = "Refinishing Required"
		else:
			operation = "Wood Cutting"
			impact = "Rework Required"

		completed = frappe.db.exists("Job Card", {
			"work_order": self.work_order,
			"operation": operation,
			"status": "Completed",
			"docstatus": 1
		})

		if completed:
			self.production_impact = impact
		else:
			self.production_impact = "Normal Revision"

	def before_submit(self):
		if self.decision not in ["Approved", "Rejected"]:
			frappe.throw("Please approve or reject the change request")
		if self.decision =="Rejected" and not self.manager_remarks:
			frappe.throw("Manager remarks are mandatory for rejection")

	def after_insert(self):
		enqueue_create_notification(
			["production@example.com"],
			{
				"type": "Alert",
				"subject": f"Door Change Request {self.name} requires approval",
				"document_type": self.doctype,
				"document_name":self.name,
				"from_user": frappe.session.user
			}
		)

