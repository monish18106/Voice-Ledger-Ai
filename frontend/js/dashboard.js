function getOrderBadge(status) {

    switch (status.toLowerCase()) {

        case "pending":
            return `<span class="badge bg-warning text-dark">${status}</span>`;

        case "confirmed":
            return `<span class="badge bg-primary">${status}</span>`;

        case "completed":
        case "delivered":
            return `<span class="badge bg-success">${status}</span>`;

        case "cancelled":
            return `<span class="badge bg-danger">${status}</span>`;

        default:
            return `<span class="badge bg-secondary">${status}</span>`;
    }

}


function getTransactionBadge(type) {

    switch (type.toLowerCase()) {

        case "in":
            return `<span class="badge bg-success">IN</span>`;

        case "out":
            return `<span class="badge bg-danger">OUT</span>`;

        default:
            return `<span class="badge bg-secondary">${type}</span>`;
    }

}


async function loadDashboard() {

    try {

        const summary = await get("/dashboard");

        document.getElementById("todayOrders").innerText =
            summary.today_orders;

        document.getElementById("customers").innerText =
            summary.customers;

        document.getElementById("suppliers").innerText =
            summary.suppliers;

        document.getElementById("products").innerText =
            summary.products;

        document.getElementById("inventory").innerText =
            summary.inventory_items;

        document.getElementById("transactions").innerText =
            summary.transactions;

    }

    catch (error) {

        console.error(error);

    }

}
async function loadAnalytics() {

    try {

        const analytics = await get(
            "/dashboard/analytics"
        );

        const labels =
            Object.keys(
                analytics.order_status
            );

        const values =
            Object.values(
                analytics.order_status
            );

        new Chart(

            document.getElementById(
                "orderStatusChart"
            ),

            {

                type: "doughnut",

                data: {

                    labels,

                    datasets: [

                        {

                            data: values,

                        }

                    ]

                }

            }

        );

    }

    catch (error) {

        console.error(error);

    }

}

async function loadRecentOrders() {

    try {

        const orders = await get(
            "/dashboard/recent-orders"
        );

        const table =
            document.getElementById(
                "recentOrdersTable"
            );

        table.innerHTML = "";

        if (orders.length === 0) {

            table.innerHTML = `
                <tr>
                    <td colspan="3" class="text-center text-muted py-4">
                        No recent orders.
                    </td>
                </tr>
            `;

            return;

        }

        orders.forEach(order => {

            table.innerHTML += `
                <tr>
                    <td>${order.order_number}</td>
                    <td>${getOrderBadge(order.status)}</td>
                    <td>₹ ${Number(order.total_amount).toFixed(2)}</td>
                </tr>
            `;

        });

    }

    catch (error) {

        console.error(error);

    }

}


async function loadRecentTransactions() {

    try {

        const transactions = await get(
            "/dashboard/recent-transactions"
        );

        const table =
            document.getElementById(
                "recentTransactionsTable"
            );

        table.innerHTML = "";

        if (transactions.length === 0) {

            table.innerHTML = `
                <tr>
                    <td colspan="3" class="text-center text-muted py-4">
                        No recent transactions.
                    </td>
                </tr>
            `;

            return;

        }

        transactions.forEach(transaction => {

            table.innerHTML += `
                <tr>
                    <td>${getTransactionBadge(transaction.transaction_type)}</td>
                    <td>${transaction.quantity}</td>
                    <td>${new Date(
                        transaction.created_at
                    ).toLocaleDateString()}</td>
                </tr>
            `;

        });

    }

    catch (error) {

        console.error(error);

    }

}


async function loadLowStock() {

    try {

        const products = await get(
            "/dashboard/low-stock"
        );

        const table =
            document.getElementById(
                "lowStockTable"
            );

        table.innerHTML = "";

        if (products.length === 0) {

            table.innerHTML = `
                <tr>
                    <td colspan="4" class="text-center text-success py-4">
                        No low stock products.
                    </td>
                </tr>
            `;

            return;

        }

        products.forEach(product => {

            table.innerHTML += `
                <tr>
                    <td>${product.product_id}</td>
                    <td>
                        <span class="badge bg-danger">
                            ${product.quantity_available}
                        </span>
                    </td>
                    <td>${product.minimum_stock}</td>
                    <td>${product.reorder_level}</td>
                </tr>
            `;

        });

    }

    catch (error) {

        console.error(error);

    }

}


loadDashboard();
loadAnalytics();
loadRecentOrders();

loadRecentTransactions();

loadLowStock();