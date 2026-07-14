let auditLogs = [];


async function loadAuditLogs() {

    try {

        auditLogs = await get("/audit");

        renderAuditLogs(auditLogs);

    }

    catch (error) {

        console.error(error);

    }

}


function getActionBadge(action) {

    switch (action.toUpperCase()) {

        case "INSERT":

            return `
                <span class="badge bg-success">
                    INSERT
                </span>
            `;

        case "UPDATE":

            return `
                <span class="badge bg-warning text-dark">
                    UPDATE
                </span>
            `;

        case "DELETE":

            return `
                <span class="badge bg-danger">
                    DELETE
                </span>
            `;

        default:

            return `
                <span class="badge bg-secondary">
                    ${action}
                </span>
            `;

    }

}


function renderAuditLogs(data) {

    const table =
        document.getElementById(
            "auditTable"
        );

    table.innerHTML = "";

    if (data.length === 0) {

        table.innerHTML = `

            <tr>

                <td
                    colspan="5"
                    class="text-center text-muted py-4">

                    No audit logs found.

                </td>

            </tr>

        `;

        return;

    }

    data.forEach(log => {

        table.innerHTML += `

            <tr>

                <td>${getActionBadge(log.action)}</td>

                <td>${log.user_name}</td>

                <td>${log.table_name}</td>

                <td>${log.record || "-"}</td>

                <td>${new Date(
                    log.created_at
                ).toLocaleString()}</td>

            </tr>

        `;

    });

}


function filterAuditLogs() {

    const keyword = document
        .getElementById(
            "auditSearch"
        )
        .value
        .trim()
        .toLowerCase();

    if (keyword === "") {

        renderAuditLogs(auditLogs);

        return;

    }

    const filtered = auditLogs.filter(log =>

        (log.action ?? "")
            .toLowerCase()
            .includes(keyword)

        ||

        (log.user_name ?? "")
            .toLowerCase()
            .includes(keyword)

        ||

        (log.table_name ?? "")
            .toLowerCase()
            .includes(keyword)

        ||

        (log.record ?? "")
            .toLowerCase()
            .includes(keyword)

    );

    renderAuditLogs(filtered);

}


loadAuditLogs();