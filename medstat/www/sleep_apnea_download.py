import frappe

def get_context(context):
    patient_id = frappe.form_dict.get("patient_id")
    date       = frappe.form_dict.get("date")
    time_param = frappe.form_dict.get("time")

    context.doc        = None
    context.patient_id = patient_id or ""
    context.date       = date or ""
    context.time       = time_param or ""

    if not patient_id:
        return

    try:
        frappe.flags.ignore_permissions = True

        # Search across ALL docstatus values (draft, submitted, cancelled)
        records = frappe.db.get_list(
            "Sleep Apnea",
            filters={"patient_id": patient_id},
            fields=["name", "docstatus"],
            order_by="creation desc",
            limit=1,
            ignore_permissions=True
        )

        if records:
            doc = frappe.get_doc("Sleep Apnea", records[0].name)
            doc.flags.ignore_permissions = True
            context.doc = doc
        else:
            context.doc = None

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "sleep_apnea_download get_context")
        context.doc = None
    finally:
        frappe.flags.ignore_permissions = False