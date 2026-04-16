# JavaScript Module — Needs Bulk Edits
#
# TASK 1: :%norm A;            — add missing semicolons to every line
# TASK 2: :g/console\./norm I// — comment out all console.log lines
# TASK 3: :g/^\/\//norm 0xx    — uncomment all commented lines
# TASK 4: :'<,'>norm 0f(a/** @deprecated */  — mark selected functions

const API_BASE = "https://api.warehouse.io/v3"
const MAX_RETRIES = 3
const TIMEOUT_MS = 5000

async function fetchInventory(warehouseId) {
    const url = `${API_BASE}/warehouses/${warehouseId}/inventory`
    console.log("Fetching inventory for", warehouseId)
    const response = await fetch(url, { timeout: TIMEOUT_MS })
    const data = await response.json()
    console.log("Got", data.items.length, "items")
    return data
}

async function updateStock(itemId, quantity) {
    const url = `${API_BASE}/items/${itemId}/stock`
    console.log("Updating stock", itemId, "->", quantity)
    const payload = { quantity, updated_at: new Date().toISOString() }
    const response = await fetch(url, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
    })
    return response.ok
}

function calculateReorderPoint(avgDailySales, leadTimeDays, safetyStock) {
    const reorderPoint = (avgDailySales * leadTimeDays) + safetyStock
    console.log("Reorder point:", reorderPoint)
    return reorderPoint
}

function formatCurrency(amount, locale = "en-US", currency = "USD") {
    return new Intl.NumberFormat(locale, { style: "currency", currency }).format(amount)
}

function validateSKU(sku) {
    const pattern = /^[A-Z]{2,4}-\d{4,8}$/
    console.log("Validating SKU:", sku)
    return pattern.test(sku)
}

async function syncAllWarehouses(warehouseIds) {
    const results = []
    for (const id of warehouseIds) {
        const inventory = await fetchInventory(id)
        const lowStock = inventory.items.filter(i => i.quantity < i.reorderPoint)
        console.log("Warehouse", id, "has", lowStock.length, "low-stock items")
        results.push({ warehouseId: id, lowStock })
    }
    return results
}

function buildReport(syncResults) {
    const lines = []
    lines.push("=== Inventory Sync Report ===")
    lines.push(`Date: ${new Date().toISOString()}`)
    lines.push("")
    for (const result of syncResults) {
        lines.push(`Warehouse ${result.warehouseId}: ${result.lowStock.length} items need reorder`)
        for (const item of result.lowStock) {
            lines.push(`  - ${item.sku}: ${item.quantity} remaining (reorder at ${item.reorderPoint})`)
        }
    }
    console.log("Report generated,", lines.length, "lines")
    return lines.join("\n")
}

module.exports = {
    fetchInventory,
    updateStock,
    calculateReorderPoint,
    formatCurrency,
    validateSKU,
    syncAllWarehouses,
    buildReport
}
