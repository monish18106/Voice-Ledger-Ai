let allTransactions = [];


async function loadTransactions() {

    try {

        allTransactions = await get("/transactions");

        renderTransactions(allTransactions);

    }

    catch (error) {

        console.error(error);

    }

}


function getTransactionBadge(type) {

    switch (type.toUpperCase()) {

        case "IN":

            return `
                <span class="badge bg-success">
                    IN
                </span>
            `;

        case "OUT":

            return `
                <span class="badge bg-danger">
                    OUT
                </span>
            `;

        default:

            return `
                <span class="badge bg-secondary">
                    ${type}
                </span>
            `;

    }

}


function renderTransactions(transactions) {

    const table = document.getElementById(
        "transactionTable"
    );

    table.innerHTML = "";

    if (transactions.length === 0) {

        table.innerHTML = `

            <tr>

                <td
                    colspan="6"
                    class="text-center text-muted py-4">

                    No transactions found.

                </td>

            </tr>

        `;

        return;

    }

    transactions.forEach(transaction => {

        table.innerHTML += `

            <tr>

                <td>${transaction.product_name}</td>

                <td>${getTransactionBadge(transaction.transaction_type)}</td>

                <td>${transaction.quantity}</td>

                <td>${transaction.reference ?? "-"}</td>

                <td>${transaction.remarks ?? "-"}</td>

                <td>${new Date(
                    transaction.created_at
                ).toLocaleString()}</td>

            </tr>

        `;

    });

}


function filterTransactions() {

    const keyword = document
        .getElementById("transactionSearch")
        .value
        .trim()
        .toLowerCase();

    if (keyword === "") {

        renderTransactions(allTransactions);

        return;

    }

    const filtered = allTransactions.filter(transaction =>

        (transaction.product_name ?? "")
            .toLowerCase()
            .includes(keyword)

        ||

        (transaction.reference ?? "")
            .toLowerCase()
            .includes(keyword)

        ||

        (transaction.remarks ?? "")
            .toLowerCase()
            .includes(keyword)

    );

    renderTransactions(filtered);

}


loadTransactions();