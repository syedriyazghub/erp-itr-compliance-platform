def map_odoo_to_erpnext(record: dict) -> dict:
    """Map Odoo record format to ERPNext schema"""
    return {
        "name": record.get("customer_name"),
        "email": record.get("customer_email"),
    }
