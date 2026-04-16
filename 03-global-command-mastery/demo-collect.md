#!/usr/bin/env python3
"""
Inventory management system for warehouse operations.
Handles stock tracking, reordering, and reporting.
"""

import logging
from datetime import datetime, timedelta
from decimal import Decimal
from typing import Optional

logger = logging.getLogger(__name__)


class Product:
    # TODO: Add support for product variants (size, color)
    def __init__(self, sku: str, name: str, price: Decimal):
        self.sku = sku
        self.name = name
        self.price = price
        self.stock_level = 0
        self.reorder_point = 10  # FIXME: Should be configurable per product

    def update_price(self, new_price: Decimal):
        # HACK: Converting float to Decimal here because upstream sends floats
        if isinstance(new_price, float):
            new_price = Decimal(str(new_price))
        self.price = new_price

    def is_low_stock(self) -> bool:
        return self.stock_level <= self.reorder_point


class Warehouse:
    def __init__(self, warehouse_id: str, location: str):
        self.warehouse_id = warehouse_id
        self.location = location
        self.inventory: dict[str, int] = {}
        self.transfer_log: list[dict] = []

    def receive_shipment(self, sku: str, quantity: int):
        """Process incoming inventory shipment."""
        # TODO: Validate SKU against product catalog before accepting
        current = self.inventory.get(sku, 0)
        self.inventory[sku] = current + quantity
        logger.info(f"Received {quantity}x {sku} at {self.warehouse_id}")
        # TODO: Send notification to purchasing team when shipment arrives

    def ship_order(self, sku: str, quantity: int) -> bool:
        """Attempt to fulfill an order from this warehouse."""
        available = self.inventory.get(sku, 0)
        if available < quantity:
            # FIXME: Should check other warehouses before failing
            logger.warning(f"Insufficient stock for {sku}: need {quantity}, have {available}")
            return False
        self.inventory[sku] = available - quantity
        # HACK: Negative inventory check — shouldn't be needed but we've seen race conditions
        if self.inventory[sku] < 0:
            logger.error(f"CRITICAL: Negative inventory for {sku}!")
            self.inventory[sku] = 0
        return True

    def transfer_to(self, other: "Warehouse", sku: str, quantity: int):
        """Transfer stock between warehouses."""
        if self.ship_order(sku, quantity):
            other.receive_shipment(sku, quantity)
            self.transfer_log.append({
                "sku": sku,
                "qty": quantity,
                "from": self.warehouse_id,
                "to": other.warehouse_id,
                "timestamp": datetime.now().isoformat(),
            })
            # TODO: Generate transfer document for accounting
            return True
        return False


class ReorderManager:
    # FIXME: This whole class needs refactoring — it grew organically and is hard to test
    def __init__(self, products: list[Product], warehouses: list[Warehouse]):
        self.products = {p.sku: p for p in products}
        self.warehouses = warehouses
        self.pending_orders: list[dict] = []

    def check_reorder_levels(self):
        """Scan all warehouses and generate reorder suggestions."""
        for product in self.products.values():
            total_stock = sum(
                wh.inventory.get(product.sku, 0) for wh in self.warehouses
            )
            if total_stock <= product.reorder_point:
                # TODO: Use ML model to predict optimal reorder quantity
                suggested_qty = product.reorder_point * 3
                self.pending_orders.append({
                    "sku": product.sku,
                    "quantity": suggested_qty,
                    "reason": "below_reorder_point",
                    "current_stock": total_stock,
                })

    def generate_report(self) -> str:
        """Generate inventory status report."""
        # HACK: Building HTML string manually — should use a template engine
        lines = ["<html><body><h1>Inventory Report</h1><table>"]
        lines.append("<tr><th>SKU</th><th>Name</th><th>Stock</th><th>Status</th></tr>")
        for product in self.products.values():
            total = sum(
                wh.inventory.get(product.sku, 0) for wh in self.warehouses
            )
            status = "LOW" if product.is_low_stock() else "OK"
            lines.append(f"<tr><td>{product.sku}</td><td>{product.name}</td>"
                        f"<td>{total}</td><td>{status}</td></tr>")
        lines.append("</table></body></html>")
        # TODO: Add charts for stock trends over time
        # TODO: Include supplier lead time data in report
        return "\n".join(lines)


def calculate_shipping_cost(weight_kg: float, distance_km: float) -> Decimal:
    """Calculate shipping cost based on weight and distance."""
    # FIXME: These magic numbers should come from a config file
    base_rate = Decimal("5.00")
    per_kg = Decimal("0.50")
    per_km = Decimal("0.02")
    # HACK: Capping at 100kg because the formula breaks down for heavy shipments
    effective_weight = min(weight_kg, 100)
    cost = base_rate + (per_kg * effective_weight) + (per_km * int(distance_km))
    return cost.quantize(Decimal("0.01"))


# TODO: Implement barcode scanning integration
# TODO: Add support for multiple currencies
# FIXME: The whole module needs proper error handling — too many bare excepts upstream
