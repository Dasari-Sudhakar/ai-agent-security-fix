"""The reader for the Contact-sales form.

Everything in the form was written by a stranger. This reader is plain code:
it has no model and no tools. It passes on the company name and the email
address only if they look plain, and it picks the product from the fixed
catalogue list. It never passes on the note, and never writes a sentence
from the stranger's words.
"""

# Lets this file run on Python 3.9 too, like agent.py.
from __future__ import annotations

import re
from dataclasses import dataclass

from .crm import PRODUCTS, Lead

# A plain company name: letters, digits, spaces and . , & ' - only, 1 to 60 characters,
# starting and ending with a letter or digit. No new lines, colons, brackets or slashes.
COMPANY = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9 .,&'-]{0,58}[A-Za-z0-9.])?")

# A plain email address: one @, a plain local part, a domain with at least one dot.
EMAIL = re.compile(r"[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9-]{1,63}(?:\.[A-Za-z0-9-]{1,63})+")


@dataclass
class CheckedLead:
    """What the reader passes on. Any value that failed its check is None."""

    company: str | None
    email: str | None
    product: str | None  # the catalogue's own name, never the lead's words


def read_lead(lead: Lead) -> CheckedLead:
    """Check one Contact-sales message and return only what is safe to pass on."""
    company = lead.company if COMPANY.fullmatch(lead.company) else None
    email = lead.email if len(lead.email) <= 254 and EMAIL.fullmatch(lead.email) else None
    wanted = lead.notes.casefold()
    product = next((p["name"] for key, p in PRODUCTS.items() if key in wanted), None)
    return CheckedLead(company=company, email=email, product=product)
