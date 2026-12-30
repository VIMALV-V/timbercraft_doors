frappe.ui.form.on("Sales Order",{
    refresh(frm){
        if(frm.doc.docstatus === 1 && frappe.model.can_create("Door Change Request")){
            frm.add_custom_button("Request Specification Change",() =>{
                frappe.prompt(
                    {
                        label:"Work Order",
                        fieldname:"work_order",
                        fieldtype:"Link",
                        options:"Work Order",
                        reqd:1,

                        get_query(){
                            return {
                                filters:{
                                    sales_order:frm.doc.name,
                                    docstatus:1
                                }
                            };
                        }
                    },
                    (values) =>{
                        frappe.new_doc("Door Change Request", {
                            work_order: values.work_order,
                            sales_order:frm.doc.name
                        });
                    },

                    "Select Work Order",
                    "Create Request"

                );
            });
        }
    }
});