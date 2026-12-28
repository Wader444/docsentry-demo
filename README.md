# DocSentry Demo Repository

Test repository for demonstrating DocSentry live.

- Branch `before`: original code with correct docstrings.
- Branch `main`: code after changes (new `tax_rate` parameter, renamed
  `apply_discount` -> `apply_coupon` with a new `code` parameter and a
  `ValueError`, new `quantity` parameter on `Cart.add_item`) but the
  docstrings were NOT updated - documentation drift.

In the DocSentry workbench choose GitHub mode:
- Repository: Wader444/docsentry-demo
- Base revision: before
- Head revision: main
