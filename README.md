# TimberCraft Doors

I customized ERPNext to help our door manufacturing team handle customer changes, assign rework and make better use of leftover wood.

## Customizations

### C01 – Customer change requests

#### The problem

A customer may ask for a wider door after the wood has already been cut. The production team needs to know what work must be repeated before the door goes to packing.

#### How I implemented it

- I added Request Specification Change to the Sales Order. The user selects a linked Work Order and enters the current and requested specifications.

- The Door Change Request’s validate() method uses frappe.db.exists() to check completed Job Cards. A width change after cutting flags Rework Required. A finish change after sanding and finishing flags Refinishing Required.

- The Job Card’s before_submit hook calls check_change_request() to block submission while a request is pending for that Work Order.

### C02 – Automatic rework assignment

#### The problem

A door can fail several quality checks at once. A weak joint needs attention from Assembly, while a rough surface needs Finishing. Each team needs a clear record of what to fix.

#### How I implemented it

- I connected the Quality Inspection on_submit hook to create_rework_task(). For a rejected in-process door inspection linked to a Job Card, the function maps each failed check to its responsible department.

- It uses frappe.db.get_value() to find an active employee’s linked user account, checks for an existing Task, then creates and assigns the new Task using assign_to.add(). The View Rework Tasks button opens the Tasks linked to that inspection.


### C03 – Reusable wood offcut finder

#### The problem

Before cutting a fresh sheet, an operator needs to know whether a leftover piece is large enough and where to find it.

#### How I implemented it

- I added Find Reusable Material to saved draft Wood Cutting Job Cards. A frappe.ui.Dialog collects the material, length, width and thickness.

- frappe.call() sends these values to the whitelisted find_offcuts() function. It uses frappe.get_list() to find available pieces that match the material and thickness and meet both size requirements. The result shows the piece with the least excess area and its warehouse.

