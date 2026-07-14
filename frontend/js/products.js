let allProducts = [];
let allSuppliers = [];
let editingProductId = null;

async function loadProducts() {

    try {

        allProducts = await get("/products");

        renderProducts(allProducts);

    }

    catch (error) {

        console.error(error);

    }

}


async function loadSuppliers() {

    try {

        allSuppliers = await get("/suppliers");

        const select =
            document.getElementById(
                "supplierSelect"
            );

        select.innerHTML = "";

        allSuppliers.forEach(supplier => {

            select.innerHTML += `

                <option value="${supplier.id}">

                    ${supplier.name}

                </option>

            `;

        });

    }

    catch (error) {

        console.error(error);

    }

}


function openAddProduct() {
    editingProductId = null;

    document.getElementById(
        "productModalTitle"
    ).innerText = "Add Product";

    document.getElementById(
        "saveButtonText"
    ).innerText = "Save Product";
    
    document.getElementById(
        "productName"
    ).value = "";

    document.getElementById(
        "sku"
    ).value = "";

    document.getElementById(
        "unit"
    ).value = "";

    document.getElementById(
        "purchasePrice"
    ).value = "";

    document.getElementById(
        "sellingPrice"
    ).value = "";

    document.getElementById(
        "description"
    ).value = "";

    const modal = new bootstrap.Modal(

        document.getElementById(
            "productModal"
        )

    );

    modal.show();

}

function editProduct(productId) {

    editingProductId = productId;

    const product = allProducts.find(

        p => p.product_id === productId

    );

    if (!product) {

        return;

    }

    document.getElementById(
        "productModalTitle"
    ).innerText = "Edit Product";

    document.getElementById(
        "saveButtonText"
    ).innerText = "Update Product";

    document.getElementById(
        "supplierSelect"
    ).value = product.supplier_id;

    document.getElementById(
        "productName"
    ).value = product.name;

    document.getElementById(
        "sku"
    ).value = product.sku;

    document.getElementById(
        "unit"
    ).value = product.unit;

    document.getElementById(
        "purchasePrice"
    ).value = product.purchase_price;

    document.getElementById(
        "sellingPrice"
    ).value = product.selling_price;

    document.getElementById(
        "description"
    ).value = product.description ?? "";

    new bootstrap.Modal(

        document.getElementById(
            "productModal"
        )

    ).show();

}

async function saveProduct() {

    try {

        const body = {

            supplier_id: document.getElementById(
                "supplierSelect"
            ).value,

            name: document.getElementById(
                "productName"
            ).value,

            sku: document.getElementById(
                "sku"
            ).value,

            description: document.getElementById(
                "description"
            ).value,

            unit: document.getElementById(
                "unit"
            ).value,

            purchase_price: Number(

                document.getElementById(
                    "purchasePrice"
                ).value

            ),

            selling_price: Number(

                document.getElementById(
                    "sellingPrice"
                ).value

            ),

            is_active: true

        };

        if (editingProductId === null) {

            await post(
                "/products",
                body
            );

            alert(
                "Product created successfully."
            );

        }

        else {

            await put(
                "/products/" +
                editingProductId,
                body
            );

            alert(
                "Product updated successfully."
            );

        }

        bootstrap.Modal.getInstance(

            document.getElementById(
                "productModal"
            )

        ).hide();

        await loadProducts();

        editingProductId = null;

    }

    catch (error) {

        console.error(error);

        alert(error.message);

    }

}


function getStatusBadge(active) {

    if (active) {

        return `

            <span class="badge bg-success">

                Active

            </span>

        `;

    }

    return `

        <span class="badge bg-danger">

            Inactive

        </span>

    `;

}


function renderProducts(products) {

    const table =
        document.getElementById(
            "productTable"
        );

    table.innerHTML = "";

    if (products.length === 0) {

        table.innerHTML = `

            <tr>

                <td
                    colspan="8"
                    class="text-center text-muted py-4">

                    No products found.

                </td>

            </tr>

        `;

        return;

    }

    products.forEach(product => {

        table.innerHTML += `

            <tr>

                <td>${product.name}</td>

                <td>${product.supplier_name}</td>

                <td>${product.sku}</td>

                <td>${product.unit}</td>

                <td>₹ ${Number(product.purchase_price).toFixed(2)}</td>

                <td>₹ ${Number(product.selling_price).toFixed(2)}</td>

                <td>${getStatusBadge(product.is_active)}</td>

                <td>
                    <button
                        class="btn btn-primary btn-sm me-1"
                        onclick="editProduct('${product.product_id}')">

                        Edit

                    </button>

                    <button
                        class="btn btn-danger btn-sm"
                        onclick="deleteProduct('${product.product_id}')">

                        Delete

                    </button>
                    

                </td>

            </tr>

        `;

    });

}


function filterProducts() {

    const keyword = document
        .getElementById("productSearch")
        .value
        .trim()
        .toLowerCase();

    if (keyword === "") {

        renderProducts(allProducts);

        return;

    }

    const filtered = allProducts.filter(product =>

        (product.name ?? "")
            .toLowerCase()
            .includes(keyword)

        ||

        (product.supplier_name ?? "")
            .toLowerCase()
            .includes(keyword)

        ||

        (product.sku ?? "")
            .toLowerCase()
            .includes(keyword)

    );

    renderProducts(filtered);

}

async function deleteProduct(productId) {

    if (

        !confirm(
            "Delete this product?"
        )

    ) {

        return;

    }

    try {

        await del(

            "/products/" +
            productId

        );

        alert(
            "Product deleted successfully."
        );

        await loadProducts();

    }

    catch (error) {

        console.error(error);

        alert(error.message);

    }

}


loadSuppliers();

loadProducts();