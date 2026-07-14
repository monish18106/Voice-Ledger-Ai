let allCustomers = [];

let editingCustomerId = null;


async function loadCustomers() {

    try {

        allCustomers = await get("/customers");

        renderCustomers(allCustomers);

    }

    catch (error) {

        console.error(error);

    }

}


function openAddCustomer() {

    editingCustomerId = null;

    document.getElementById(
        "customerModalTitle"
    ).innerText = "Add Customer";

    document.getElementById(
        "customerSaveButton"
    ).innerText = "Save Customer";

    document.getElementById(
        "customerName"
    ).value = "";

    document.getElementById(
        "customerPhone"
    ).value = "";

    document.getElementById(
        "customerEmail"
    ).value = "";

    document.getElementById(
        "customerAddress"
    ).value = "";

    document.getElementById(
        "customerNotes"
    ).value = "";

    new bootstrap.Modal(

        document.getElementById(
            "customerModal"
        )

    ).show();

}


function editCustomer(customerId) {

    editingCustomerId = customerId;

    const customer = allCustomers.find(

        c => c.id === customerId

    );

    if (!customer) {

        return;

    }

    document.getElementById(
        "customerModalTitle"
    ).innerText = "Edit Customer";

    document.getElementById(
        "customerSaveButton"
    ).innerText = "Update Customer";

    document.getElementById(
        "customerName"
    ).value = customer.name;

    document.getElementById(
        "customerPhone"
    ).value = customer.phone ?? "";

    document.getElementById(
        "customerEmail"
    ).value = customer.email ?? "";

    document.getElementById(
        "customerAddress"
    ).value = customer.address ?? "";

    document.getElementById(
        "customerNotes"
    ).value = customer.notes ?? "";

    new bootstrap.Modal(

        document.getElementById(
            "customerModal"
        )

    ).show();

}


async function saveCustomer() {

    const body = {

        name: document.getElementById(
            "customerName"
        ).value,

        phone: document.getElementById(
            "customerPhone"
        ).value,

        email: document.getElementById(
            "customerEmail"
        ).value,

        address: document.getElementById(
            "customerAddress"
        ).value,

        notes: document.getElementById(
            "customerNotes"
        ).value

    };

    try {

        if (editingCustomerId === null) {

            await post(
                "/customers",
                body
            );

            alert(
                "Customer created successfully."
            );

        }

        else {

            await put(

                "/customers/" +
                editingCustomerId,

                body

            );

            alert(
                "Customer updated successfully."
            );

        }

        bootstrap.Modal.getInstance(

            document.getElementById(
                "customerModal"
            )

        ).hide();

        editingCustomerId = null;

        await loadCustomers();

    }

    catch (error) {

        console.error(error);

        alert(error.message);

    }

}


function renderCustomers(customers) {

    const table = document.getElementById(
        "customerTable"
    );

    table.innerHTML = "";

    if (customers.length === 0) {

        table.innerHTML = `

            <tr>

                <td
                    colspan="5"
                    class="text-center text-muted py-4">

                    No customers found.

                </td>

            </tr>

        `;

        return;

    }

    customers.forEach(customer => {

        table.innerHTML += `

            <tr>

                <td>${customer.name}</td>

                <td>${customer.phone ?? "-"}</td>

                <td>${customer.email ?? "-"}</td>

                <td>${customer.address ?? "-"}</td>

                <td>

                    <button
                        class="btn btn-primary btn-sm"
                        onclick="editCustomer('${customer.id}')">

                        Edit

                    </button>

                </td>

            </tr>

        `;

    });

}


function filterCustomers() {

    const keyword = document
        .getElementById(
            "customerSearch"
        )
        .value
        .trim()
        .toLowerCase();

    if (keyword === "") {

        renderCustomers(
            allCustomers
        );

        return;

    }

    const filtered = allCustomers.filter(customer =>

        (customer.name ?? "")
            .toLowerCase()
            .includes(keyword)

        ||

        (customer.phone ?? "")
            .toLowerCase()
            .includes(keyword)

        ||

        (customer.email ?? "")
            .toLowerCase()
            .includes(keyword)

    );

    renderCustomers(filtered);

}


loadCustomers();