frappe.ui.form.on("BOM Designer", {
    refresh: function(frm) {

        console.log("BOM Designer JS Loaded");

        if (!frm.is_new()) {

            frm.add_custom_button("Create BOM", function() {

                frappe.call({
                    method: "bagster_custom.api.create_bom_from_designer",
                    args: {
                        docname: frm.doc.name
                    },
                    freeze: true,
                    freeze_message: "Creating BOM...",
                    callback: function(r) {
                        if (r.message) {
                            frappe.set_route("Form", "BOM", r.message);
                        }
                    }
                });

            });
        }
    }
});