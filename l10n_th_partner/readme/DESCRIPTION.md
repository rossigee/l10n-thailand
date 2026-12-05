This module adds branch management to `res.company` and `res.partner`.

It also enhances name computation for `res.partner` based on the entity type:

- Individual: Computes the name using First Name and Last Name.
- Company: Computes the name based on the Legal Form.

It also adds a `name_th` field on contacts for their name in Thai.

Odoo 19 removed the partner `title` field and the `res.partner.title` model,
so the title-based name features present in 18.0 are not part of this version.
