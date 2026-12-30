frappe.ui.form.on("Quality Inspection",{
    refresh(frm){
        if(
            frm.doc.docstatus === 1 &&
            frm.doc.status === "Rejected" && 
            frm.doc.reference_type === "Job Card" &&
            frm.doc.quality_inspection_template === "In Process Door Inspection" &&
            frappe.model.can_read("Task")
        ){
            frm.add_custom_button("View Rework Tasks",() =>{
                frappe.set_route("List","Task",{
                    custom_quality_inspection: frm.doc.name
                });
            });
        }
    }
});