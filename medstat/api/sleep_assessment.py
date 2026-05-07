import frappe
import json

@frappe.whitelist(allow_guest=False)
def get_sleep_assessment(patient_id, date, time):
    """Get sleep assessment data - Using GET to avoid CSRF"""
    try:
        data = frappe.get_all(
            'Sleep',
            filters={
                'patient_id': patient_id,
                'date': date,
                'time': time
            },
            fields=['name', 'manual_marking', 'event_count', 'ahi'],
            limit=1
        )
        
        if data:
            return {
                'success': True,
                'data': data[0]
            }
        return {
            'success': False,
            'message': 'No record found'
        }
    except Exception as e:
        frappe.log_error(f"Error getting sleep assessment: {str(e)}")
        return {
            'success': False,
            'message': str(e)
        }

@frappe.whitelist(allow_guest=False)
def save_sleep_assessment(patient_id, date, time, event_count, ahi, manual_marking):
    """Save or update sleep assessment data"""
    try:
        # Check if record exists
        existing = frappe.get_all(
            'Sleep',
            filters={
                'patient_id': patient_id,
                'date': date,
                'time': time
            },
            fields=['name'],
            limit=1
        )
        
        if existing:
            # Update existing
            doc = frappe.get_doc('Sleep', existing[0].name)
            doc.event_count = int(event_count)
            doc.ahi = float(ahi)
            doc.manual_marking = manual_marking
            doc.save(ignore_permissions=True)
            frappe.db.commit()
            
            return {
                'success': True,
                'name': doc.name,
                'action': 'updated'
            }
        else:
            # Create new
            doc = frappe.get_doc({
                'doctype': 'Sleep',
                'patient_id': patient_id,
                'date': date,
                'time': time,
                'event_count': int(event_count),
                'ahi': float(ahi),
                'manual_marking': manual_marking
            })
            doc.insert(ignore_permissions=True)
            frappe.db.commit()
            
            return {
                'success': True,
                'name': doc.name,
                'action': 'created'
            }
    except Exception as e:
        frappe.log_error(f"Error saving sleep assessment: {str(e)}")
        frappe.db.rollback()
        return {
            'success': False,
            'message': str(e)
        }