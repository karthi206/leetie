# ──────────────────────────────────────────────────
# Problem  : 1357. Apply Discount Every n Orders
# Difficulty: Medium
# Tags     : Array, Hash Table, Design
# Link     : https://leetcode.com/problems/apply-discount-every-n-orders/
# Runtime  : 33 ms (beats 23%)
# Memory   : 30876000 (beats 24%)
# Language : python3
# Copyright: (c) 2026 karthi206. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n, self.discount = n, discount
        self.price = dict(zip(products, prices))
        self.customers = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers += 1
        bill = sum(self.price[p] * a for p, a in zip(product, amount))
        if self.customers % self.n == 0:
            bill = bill * (100 - self.discount) / 100
        return bill