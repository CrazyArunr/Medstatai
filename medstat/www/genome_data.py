import frappe
from frappe import _
import json

no_cache = 1

def get_context(context):
    doc_name = frappe.form_dict.name
    if not doc_name:
        frappe.local.response["type"] = "redirect"
        frappe.local.response["location"] = "/select-doctype"
        return

    context.current_user = frappe.get_doc("User", frappe.session.user)
    context.show_sidebar = False
    context.doc = frappe.get_doc("Genome Data", doc_name)
