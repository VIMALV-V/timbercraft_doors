frappe.ui.form.on("Job Card", {
    refresh(frm) {

        if (
            frm.is_new() ||
            frm.doc.docstatus !== 0 ||
            frm.doc.operation !== "Wood Cutting"
        ) {
            return;
        }

        frm.add_custom_button("Find Reusable Material", () => {

            let dialog = new frappe.ui.Dialog({
                title: "Find Reusable Material",

                fields: [
                    {
                        label: "Material",
                        fieldname: "material",
                        fieldtype: "Link",
                        options: "Item",
                        reqd: 1
                    },
                    {
                        label: "Length (mm)",
                        fieldname: "length",
                        fieldtype: "Float",
                        reqd: 1
                    },
                    {
                        label: "Width (mm)",
                        fieldname: "width",
                        fieldtype: "Float",
                        reqd: 1
                    },
                    {
                        label: "Thickness (mm)",
                        fieldname: "thickness",
                        fieldtype: "Float",
                        reqd: 1
                    }
                ],

                primary_action_label: "Search",

                primary_action(values) {

                    frappe.call({
                        method: "timbercraft_doors.timbercraft_doors.doctype.wood_offcut.wood_offcut.find_offcuts",
                        args: values,
                        freeze: true,

                        callback(r) {

                            dialog.hide();

                            if (!r.message || !r.message.length) {
                                frappe.msgprint("No suitable offcuts available");
                                return;
                            }

                            let best = r.message[0];

                            frappe.msgprint({
                                title: "Recommended Offcut",
                                indicator: "green",
                                message: `Offcut ID: ${frappe.utils.escape_html(best.name)},
                                    Dimensions: ${best.length} × ${best.width} mm,
                                    Thickness: ${best.thickness} mm,
                                    Warehouse: ${frappe.utils.escape_html(best.warehouse || "")},
                                    Excess Area: ${best.excess_area} mm²`
                            });
                        }
                    });
                }
            });

            dialog.show();
        });
    }
});