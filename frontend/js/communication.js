let allCommunications = [];


async function loadCommunications() {

    try {

        allCommunications = await get(
            "/communications"
        );

        renderCommunications(
            allCommunications
        );

    }

    catch (error) {

        console.error(error);

    }

}


function getStatusBadge(status) {

    switch (status) {

        case "success":

            return `

                <span class="badge bg-success">

                    Success

                </span>

            `;

        case "failed":

            return `

                <span class="badge bg-danger">

                    Failed

                </span>

            `;

        case "processing":

            return `

                <span class="badge bg-warning text-dark">

                    Processing

                </span>

            `;

        case "ignored":

            return `

                <span class="badge bg-secondary">

                    Ignored

                </span>

            `;

        default:

            return `

                <span class="badge bg-info">

                    Pending

                </span>

            `;

    }

}


function renderCommunications(items) {

    const table = document.getElementById(
        "communicationTable"
    );

    table.innerHTML = "";

    if (items.length === 0) {

        table.innerHTML = `

            <tr>

                <td
                    colspan="7"
                    class="text-center text-muted py-4">

                    No communication history found.

                </td>

            </tr>

        `;

        return;

    }

    items.forEach(item => {

        table.innerHTML += `

            <tr>

                <td>

                    ${item.source}

                </td>

                <td>

                    ${item.customer_name ?? "-"}

                </td>

                <td>

                    ${item.phone_number ?? "-"}

                </td>

                <td>

                    ${getStatusBadge(item.ai_status)}

                </td>

                <td>

                    ${item.order_id ?? "-"}

                </td>

                <td>

                    ${new Date(
                        item.created_at
                    ).toLocaleString()}

                </td>

                <td>

                    <button

                        class="btn btn-primary btn-sm"

                        onclick="viewCommunication('${item.id}')">

                        View

                    </button>

                </td>

            </tr>

        `;

    });

}


function filterCommunications() {

    const keyword = document

        .getElementById(
            "communicationSearch"
        )

        .value

        .trim()

        .toLowerCase();

    if (keyword === "") {

        renderCommunications(
            allCommunications
        );

        return;

    }

    const filtered = allCommunications.filter(item =>

        (item.customer_name ?? "")

            .toLowerCase()

            .includes(keyword)

        ||

        (item.phone_number ?? "")

            .toLowerCase()

            .includes(keyword)

        ||

        (item.transcript ?? "")

            .toLowerCase()

            .includes(keyword)

        ||

        (item.source ?? "")

            .toLowerCase()

            .includes(keyword)

    );

    renderCommunications(filtered);

}


function viewCommunication(id) {

    const item = allCommunications.find(

        communication => communication.id === id

    );

    if (!item) {

        return;

    }

    document.getElementById(
        "viewSource"
    ).value = item.source;

    document.getElementById(
        "viewStatus"
    ).value = item.ai_status;

    document.getElementById(
        "viewCustomer"
    ).value = item.customer_name ?? "";

    document.getElementById(
        "viewPhone"
    ).value = item.phone_number ?? "";

    document.getElementById(
        "viewOrder"
    ).value = item.order_id ?? "";

    document.getElementById(
        "viewTranscript"
    ).value = item.transcript;

    document.getElementById(
        "viewAI"
    ).value = JSON.stringify(

        item.ai_response,

        null,

        4

    );

    new bootstrap.Modal(

        document.getElementById(
            "communicationModal"
        )

    ).show();

}


loadCommunications();