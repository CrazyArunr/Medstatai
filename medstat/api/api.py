import frappe

@frappe.whitelist(allow_guest=True)
def get_patient_by_mobile(mobile_number):
    try:
        mobile_int = int(mobile_number)
    except (ValueError, TypeError):
        return {}

    result = frappe.db.get_value(
        "Sleep Apnea",
        {"mobile_number": mobile_int},
        ["patient_id", "patient_name", "age", "gender", "weight_kg", 
         "height_cm", "bmi", "sleep_indicators", "witnessed_apnea", 
         "daytime_sleepiness", "status"],
        as_dict=True
    )

    if result and result.get("patient_id"):
        return result

    rows = frappe.db.sql("""
        SELECT patient_id, patient_name, age, gender, weight_kg,
               height_cm, bmi, sleep_indicators, witnessed_apnea,
               daytime_sleepiness, status
        FROM `tabSleep Apnea` 
        WHERE mobile_number = %s 
          AND patient_id IS NOT NULL 
          AND patient_id != ''
        ORDER BY creation ASC
        LIMIT 1
    """, (mobile_int,), as_dict=True)

    if rows and rows[0].get("patient_id"):
        return rows[0]

    return {}