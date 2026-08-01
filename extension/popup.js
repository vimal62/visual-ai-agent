document.getElementById("getTab").addEventListener("click", async () => {

    const tabs = await chrome.tabs.query({
        active: true,
        currentWindow: true
    });

    const tab = tabs[0];

    chrome.tabs.captureVisibleTab(null, { format: "png" }, async (image) => {

        await fetch("http://127.0.0.1:8000/activity", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                title: tab.title,

                url: tab.url,

                image: image

            })

        });

        document.getElementById("result").innerHTML =
            "Screenshot Sent Successfully ✅";

    });

});