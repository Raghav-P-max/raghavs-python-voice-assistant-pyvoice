async function runJarvis() {
    let statusText = document.getElementById('status-text');
    statusText.innerHTML = "Listening...";
    statusText.style.color = "#00d2ff"; 
    
    try {
        let response = await eel.start_assistant()();

        if (response) {
            statusText.innerHTML = "You said: " + response;
        } else {
            statusText.innerHTML = "Ask me anything!!";
        }
    } catch(error){
        console.error(error);
        statusText.innerHTML = 'Error occured!';
    }
}
