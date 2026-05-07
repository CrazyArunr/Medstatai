# medstat/api/proxy_download.py

import requests
import frappe
from frappe import _

@frappe.whitelist()
def proxy_download(url):
    response = requests.get(url, stream=True)
    
    if not response.ok:
        frappe.throw(_("Download failed"))
    
    frappe.local.response.filename = url.split('/')[-1].split('?')[0]
    frappe.local.response.filecontent = response.content
    frappe.local.response.type = "download"