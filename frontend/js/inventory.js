let allInventory = [];

let selectedProductId = null;


async function loadInventory() {

    try {

        allInventory = await get("/inventory");

        renderInventory(allInventory);

    }

    catch (error) {

        console.error(error);

    }

}


function getStockBadge(item) {

    if (item.quantity_available === 0) {

        return `
            <span class="badge bg-danger">
                Out of Stock
            </span>
        `;

    }

    if (item.quantity_available <= item.minimum_stock) {

        return `
            <span class="badge bg-warning text-dark">
                Low Stock
            </span>
        `;

    }

    return `
        <span class="badge bg-success">
            Healthy
        </span>
    `;

}


function renderInventory(items) {

    const table = document.getElementById("inventoryTable");

    table.innerHTML = "";

    if (items.length === 0) {

        table.innerHTML = `

            <tr>

                <td colspan="7" class="text-center text-muted py-4">

                    No inventory records found.

                </td>

            </tr>

        `;

        return;

    }

    items.forEach(item => {

        table.innerHTML += `

            <tr>

                <td>${item.product_name}</td>

                <td>${item.quantity_available}</td>

                <td>${item.minimum_stock}</td>

                <td>${item.reorder_level}</td>

                <td>${item.warehouse_location ?? "-"}</td>

                <td>${getStockBadge(item)}</td>

                <td>

                    <button
                        class="btn btn-success btn-sm me-1"
                        onclick="openAddStock('${item.product_id}')">

                        Add Stock

                    </button>

                    <button
                        class="btn btn-primary btn-sm me-1"
                        onclick="openEditInventory('${item.product_id}')">

                        Edit

                    </button>

                    <button
                        class="btn btn-danger btn-sm"
                        onclick="deleteInventory('${item.product_id}')">

                        Delete

                    </button>

                </td>

            </tr>

        `;

    });

}


function filterInventory() {

    const keyword = document
        .getElementById("inventorySearch")
        .value
        .trim()
        .toLowerCase();

    if (keyword === "") {

        renderInventory(allInventory);

        return;

    }

    const filtered = allInventory.filter(item =>

        (item.product_name ?? "")
            .toLowerCase()
            .includes(keyword)

        ||

        (item.warehouse_location ?? "")
            .toLowerCase()
            .includes(keyword)

    );

    renderInventory(filtered);

}


function openAddStock(productId) {

    selectedProductId = productId;

    const item = allInventory.find(

        inventory => inventory.product_id === productId

    );

    if (!item) {

        return;

    }

    document.getElementById("stockProductName").value =
        item.product_name;

    document.getElementById("currentStock").value =
        item.quantity_available;

    document.getElementById("stockQuantity").value = "";

    const modal = new bootstrap.Modal(
        document.getElementById("addStockModal")
    );

    modal.show();

}


function openEditInventory(productId) {

    console.log(productId);

    alert("Edit Inventory feature coming next.");

}


async function deleteInventory(productId) {

    if (!confirm("Are you sure you want to delete this inventory record?")) {

        return;

    }

    try {

        const response = await fetch(

            CONFIG.BASE_URL +
            "/inventory/" +
            productId,

            {

                method: "DELETE"

            }

        );

        if (!response.ok) {

            throw new Error("Delete failed.");

        }

        alert("Inventory deleted successfully.");

        await loadInventory();

    }

    catch (error) {

        console.error(error);

        alert(error.message);

    }

}


document
.getElementById("saveStockButton")
.addEventListener(

    "click",

    async () => {

        const quantity = Number(

            document.getElementById(
                "stockQuantity"
            ).value

        );

        if (

            Number.isNaN(quantity)

            ||

            quantity <= 0

        ) {

            alert(
                "Please enter a valid quantity."
            );

            return;

        }

        try {

            await put(

                "/inventory/" +
                selectedProductId +
                "/stock",

                {

                    quantity: quantity

                }

            );

            bootstrap.Modal
                .getInstance(

                    document.getElementById(
                        "addStockModal"
                    )

                )
                .hide();

            await loadInventory();

            alert(
                "Stock updated successfully."
            );

        }

        catch (error) {

            console.error(error);

            alert(error.message);

        }

    }

);


loadInventory();