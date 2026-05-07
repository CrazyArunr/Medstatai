import frappe

@frappe.whitelist(allow_guest=True)
def get_genome_list(search_term=None):
    filters = {}
    if search_term:
        filters["name"] = ["like", f"%{search_term}%"]
    genome_list = frappe.get_list(
        "Genome Data",
        fields=["*"],  # Fetch all fields to allow dynamic handling
        filters=filters,
        order_by="modified desc",
        limit=100
    )
    # Dynamically filter required fields
    required_fields = {'name', 'modified', 'taxonomy_description', 'sra_accession'}
    return [{k: v for k, v in item.items() if k in required_fields or k == 'name'} for item in genome_list]

@frappe.whitelist(allow_guest=True)
def get_latest_updated():
    latest_list = frappe.get_list(
        "Genome Data",
        fields=["*"],  # Fetch all fields to allow dynamic handling
        order_by="modified desc",
        limit=10
    )
    # Dynamically filter required fields
    required_fields = {'name', 'modified', 'taxonomy_description', 'sra_accession'}
    return [{k: v for k, v in item.items() if k in required_fields or k == 'name'} for item in latest_list]

def get_context(context):
    examples = frappe.get_list(
        "Genome Data",
        fields=["name"],
        order_by="creation desc",
        limit=5
    )
    context.examples = [item["name"] for item in examples]
