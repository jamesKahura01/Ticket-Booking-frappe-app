# Copyright (c) 2026, JK and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class AirplaneTicket(Document):
	
 
    def before_save(self):
        """
        Calculate Total Amount before saving the ticket.
        Total Amount = Flight Price + Sum of add-on amounts
        """
        flight_price = self.flight_price 

        # Sum all add-on amounts if there is a child table 'addons'
        ad_ons_total = sum([ad_on.amount for ad_on in self.ad_ons]) if hasattr(self, "ad_ons") else 0
        self.total_amount = flight_price + ad_ons_total
