const uploadButton =
    document.getElementById(
        "uploadButton"
    );

uploadButton.addEventListener(
    "click",
    processAudio
);

async function processAudio() {

    const file =
        document.getElementById(
            "audioFile"
        ).files[0];

    if (!file) {

        alert(
            "Please select an audio file."
        );

        return;

    }

    uploadButton.disabled = true;

    uploadButton.innerText =
        "Processing...";

    try {

        const result =
            await uploadAudio(file);

        document.getElementById(
            "transcript"
        ).innerText =
            result.transcript;

        document.getElementById(
            "intent"
        ).innerText =
            result.intent;

        document.getElementById(
            "businessResult"
        ).innerText =
            JSON.stringify(
                result.result,
                null,
                2
            );

    }

    catch (error) {

    document.getElementById(
        "businessResult"
    ).innerHTML = `

❌ ${error.message}

`;

}

    finally {

        uploadButton.disabled = false;

        uploadButton.innerText =
            "Upload & Process";

    }

}