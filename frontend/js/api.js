const BASE_URL = CONFIG.BASE_URL;

async function get(endpoint) {

    const response = await fetch(
        BASE_URL + endpoint
    );

    if (!response.ok) {
        throw new Error("API request failed.");
    }

    return await response.json();
}

async function uploadAudio(file) {

    const formData = new FormData();

    formData.append(
        "file",
        file
    );

    const response = await fetch(

        CONFIG.BASE_URL +
        "/process-audio/",

        {
            method: "POST",
            body: formData,
        }

    );

    const data = await response.json();

    if (!response.ok) {

        throw new Error(
            data.detail || "Upload failed."
        );

    }

    return data;

}

async function post(endpoint, body) {

    const response = await fetch(

        CONFIG.BASE_URL + endpoint,

        {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(body)

        }

    );

    const data = await response.json();

    if (!response.ok) {

        throw new Error(
            data.detail || "Request failed."
        );

    }

    return data;

}

async function put(endpoint, body) {

    const response = await fetch(

        CONFIG.BASE_URL + endpoint,

        {

            method: "PUT",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify(body)

        }

    );

    const data = await response.json();

    if (!response.ok) {

        throw new Error(

            data.detail || "Request failed."

        );

    }

    return data;

}

async function del(endpoint) {

    const response = await fetch(

        CONFIG.BASE_URL + endpoint,

        {

            method: "DELETE"

        }

    );

    const data = await response.json();

    if (!response.ok) {

        throw new Error(

            data.detail || "Delete failed."

        );

    }

    return data;

}