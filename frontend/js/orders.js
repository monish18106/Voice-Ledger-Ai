let orders = [];

function getStatusBadge(status) {

    switch (status.toLowerCase()) {

        case "pending":
            return `<span class="badge bg-warning text-dark">Pending</span>`;

        case "confirmed":
            return `<span class="badge bg-primary">Confirmed</span>`;

        case "completed":
        case "delivered":
            return `<span class="badge bg-success">${status}</span>`;

        case "cancelled":
            return `<span class="badge bg-danger">Cancelled</span>`;

        default:
            return `<span class="badge bg-secondary">${status}</span>`;

    }

}

function renderOrders(data) {

    const table = document.getElementById("orderTable");

    table.innerHTML = "";

    data.forEach(order => {

        table.innerHTML += `

        <tr>

            <td>${order.order_number}</td>

            <td>${order.customer_name}</td>

            <td>${order.product_name}</td>

            <td>${order.quantity}</td>

            <td>₹ ${Number(order.unit_price).toFixed(2)}</td>

            <td>₹ ${Number(order.total_amount).toFixed(2)}</td>

            <td>

                <select
                id="status-${order.order_id}"
                class="form-select form-select-sm">

                    <option
                    value="pending"
                    ${order.status === "pending" ? "selected" : ""}>

                        Pending

                    </option>

                    <option
                    value="confirmed"
                    ${order.status === "confirmed" ? "selected" : ""}>

                        Confirmed

                    </option>

                    <option
                    value="completed"
                    ${order.status === "completed" ? "selected" : ""}>

                        Completed

                    </option>

                    <option
                    value="cancelled"
                    ${order.status === "cancelled" ? "selected" : ""}>

                        Cancelled

                    </option>

                    </select>

                </td>

            <td>

            <button
            class="btn btn-primary btn-sm"
            onclick="updateOrderStatus('${order.order_id}')">

                Update

            </button>

            </td>

            <td>${new Date(order.order_date).toLocaleDateString()}</td>

        </tr>

        `;

    });

}

async function loadOrders() {

    try {

        orders = await get("/orders");

        renderOrders(orders);

    }

    catch (error) {

        console.error(error);

    }

}

function filterOrders() {

    const keyword = document
        .getElementById("orderSearch")
        .value
        .toLowerCase();

    const filtered = orders.filter(order =>

        order.order_number.toLowerCase().includes(keyword) ||

        order.customer_name.toLowerCase().includes(keyword)

    );

    renderOrders(filtered);

}

async function updateOrderStatus(orderId) {

    const status = document.getElementById(
        `status-${orderId}`
    ).value;

    try {

        await put(

            `/orders/${orderId}/status`,

            {
                status: status
            }

        );

        alert(
            "Order status updated successfully."
        );

        await loadOrders();

    }

    catch (error) {

        console.error(error);

        alert(error.message);

    }

}

loadOrders();