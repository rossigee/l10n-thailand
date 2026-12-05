# Copyright 2020 Ecosoft Co., Ltd (http://ecosoft.co.th/)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html)

from odoo.exceptions import ValidationError
from odoo.tests import Form, TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestL10nThPartner(TransactionCase):
    def setUp(self):
        super().setUp()
        self.main_company = self.env.ref("base.main_company")
        self.company_type = self.env.ref("l10n_th_partner.company_type_3")

    def test_res_partner_company(self):
        """Company name is computed from legal form prefix/suffix."""
        with Form(
            self.env["res.partner"], view="partner_firstname.view_partner_form"
        ) as f:
            f.company_type = "company"
            f.name_company = "Test Company"
            f.partner_company_type_id = self.company_type
        partner = f.save()
        self.assertTrue(partner.name_company)
        self.assertIn("Test Company", partner.name)
        self.assertTrue(partner.name.startswith("บริษัท"))
        self.assertTrue(partner.name.endswith("จำกัด"))

    def test_child_contact_same_vat_branch_allowed(self):
        """Child contacts may share the parent's VAT and Branch."""
        parent = self.env["res.partner"].create(
            {
                "name": "Parent Company",
                "is_company": True,
                "vat": "9876543210987",
                "company_registry": "00001",
                "company_id": self.main_company.id,
            }
        )
        child = self.env["res.partner"].create(
            {
                "name": "Delivery Address",
                "parent_id": parent.id,
                "type": "delivery",
                "vat": "9876543210987",
                "company_registry": "00001",
                "company_id": self.main_company.id,
            }
        )
        self.assertEqual(child.parent_id, parent)

    def test_duplicate_partner_vat_branch(self):
        self.env["res.partner"].create(
            {
                "firstname": "Firstname",
                "lastname": "Lastname",
                "vat": "0123456789012",
                "company_registry": "00000",
                "company_id": self.main_company.id,
            }
        )
        with self.assertRaises(ValidationError):
            self.env["res.partner"].create(
                {
                    "firstname": "Second",
                    "lastname": "Partner",
                    "vat": "0123456789012",
                    "company_registry": "00000",
                    "company_id": self.main_company.id,
                }
            )

    def test_name_th(self):
        """A contact can hold its Thai-language name."""
        partner = self.env["res.partner"].create(
            {
                "firstname": "Somchai",
                "lastname": "Jaidee",
                "name_th": "สมชาย ใจดี",
            }
        )
        self.assertEqual(partner.name_th, "สมชาย ใจดี")
        partner.name_th = "สมชาย ใจดี (ใหม่)"
        self.assertEqual(partner.name_th, "สมชาย ใจดี (ใหม่)")
