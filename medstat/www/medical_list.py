import frappe
from frappe import _
import json

no_cache = 1

def get_context(context):
    if frappe.session.user == "Guest":
        frappe.throw(_("You need to be logged in to access this page"), frappe.PermissionError)

    page_name = frappe.local.request.path.strip("/").split("/")[-1] or "default"
    doctype = frappe.form_dict.doctype
    if not doctype:
        frappe.local.response["type"] = "redirect"
        frappe.local.response["location"] = "/select-doctype"
        return

    context.current_user = frappe.get_doc("User", frappe.session.user)
    context.show_sidebar = False
    context.page_name = page_name
    context.doctype = doctype
    context.fields = frappe.get_meta(doctype).fields
    context.sidebar_items = [
        {"label": "Home", "route": "/"},
        {"label": "Dashboard", "route": "/dashboard"},
        {"label": "Settings", "route": "/settings"},
        {"label": f"{doctype} List", "route": f"/{doctype.lower()}_list"}
    ]

    draft = frappe.get_all(
        doctype,
        filters={"owner": frappe.session.user, "docstatus": 0},
        fields=["name"],
        order_by="modified desc",
        limit=1
    )

    if draft:
        context.doc = frappe.get_doc(doctype, draft[0]["name"])
    else:
        doc = frappe.new_doc(doctype)
        doc.user_name = frappe.session.user
        doc.email = frappe.get_value("User", frappe.session.user, "email")
        doc.flags.ignore_mandatory = True
        doc.save(ignore_permissions=True)
        context.doc = doc

@frappe.whitelist()
def get_medical_data(doctype):
    # Validate that a Doctype is provided and exists
    if not doctype or not frappe.db.exists("DocType", doctype):
        return {"error": f"Doctype '{doctype}' does not exist. Please provide a valid Doctype."}

    # Fetch records from the specified Doctype
    return frappe.get_all(
        doctype,
        fields=[
            "owner",
            "name",
            "user_name",
            "email",
            "phone_number",
            "affiliation",
            "address",
            "person",
            "data",
            "project_name",
            "project_des",
            "sample_type",
            "samples_fiels",
            "reference",
            "preferred",
            "information",
            "application_system",
            "specify_other",
            "sequencing_type",
            "sequencing_depth",
            "data_format",
            "specify_others",
            "quality"
        ]
    )
