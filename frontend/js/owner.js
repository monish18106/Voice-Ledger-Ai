const chatWindow =
    document.getElementById(
        "chatWindow"
    );

const askButton =
    document.getElementById(
        "askButton"
    );

const questionBox =
    document.getElementById(
        "question"
    );


askButton.addEventListener(
    "click",
    askQuestion
);

questionBox.addEventListener(
    "keypress",
    function(event){

        if(event.key==="Enter"){

            askQuestion();

        }

    }
);


function addMessage(sender,text){

    chatWindow.innerHTML += `

        <div class="mb-3">

            <strong>${sender}</strong>

            <div class="border rounded p-2 bg-white">

                ${text}

            </div>

        </div>

    `;

    chatWindow.scrollTop =
        chatWindow.scrollHeight;

}


async function askQuestion(){

    const question =
        questionBox.value.trim();

    if(question===""){

        return;

    }

    addMessage(
        "You",
        question
    );

    questionBox.value="";

    askButton.disabled=true;

    askButton.innerText="Thinking...";

    try{

        const response =
            await post(

                "/owner/query",

                {
                    question:question
                }

            );

        addMessage(
            "VoiceLedger AI",
            response.answer
        );

    }

    catch(error){

        addMessage(
            "Error",
            error.message
        );

    }

    finally{

        askButton.disabled=false;

        askButton.innerText="Ask AI";

    }

}