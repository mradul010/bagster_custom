import frappe
from frappe import _


@frappe.whitelist()
def create_bom_from_designer(docname):

    doc = frappe.get_doc("BOM Designer", docname)

    if not doc.item:
        frappe.throw(_("Please select Finished Item before creating BOM"))

    if not doc.material_summary:
        frappe.throw(_("No Materials found to create BOM"))

    # Check existing active default BOM
    existing_bom = frappe.db.exists("BOM", {
        "item": doc.item,
        "is_active": 1,
        "is_default": 1
    })

    if existing_bom:
        frappe.throw(_("Active Default BOM already exists for this Item"))

    # Get default company safely
    company = frappe.defaults.get_user_default("Company") or \
              frappe.db.get_single_value("Global Defaults", "default_company")

    if not company:
        frappe.throw(_("No default Company found. Please set one."))

    # Create BOM
    bom = frappe.new_doc("BOM")
    bom.item = doc.item
    bom.quantity = 1
    bom.is_active = 1
    bom.is_default = 1
    bom.company = company

    for row in doc.material_summary:
        uom = frappe.db.get_value("Item", row.item_code, "stock_uom")

        bom.append("items", {
            "item_code": row.item_code,
            "qty": row.total_final_consumption,
            "rate": row.rate,
            "uom": uom
        })

    bom.insert(ignore_permissions=True)

    return bom.name