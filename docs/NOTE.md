02/12
Init the repo first to get a feel while trying to understand Change Data Management Service (CDMS) because apparently, it's not event sourcing or anything anyway. What the heck...

# Database
Notable API:
- Product
    - Get list and detail by partnerSKU?
    - Create product(s).
    - Get detail, still need partnerSKU.
    - Update, need unit so assume that it also means in and out of inventory. The others are just properties update.
    - Activate/deactivate.
    - Get from inventory.
    - Swap partnerSKU? Update partnerSKU?
    - Categories.

- Unit processing is probably skippable:
    - Units is probably wrong, since it says all of existing unit but only return a json, not an array. Still, unit has code and name.
    - Create unit, or to be specific, UOM (unit of measurement?) requires the sku, a code for the unit (assuming) and the number: base qty, length, widtth, height, weight...
    - Update.

- Inventory processing is maybe also skippable. Also for channel shop.