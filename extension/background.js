var blockedDomains = [
    "doubleclick.net",
    "google-analytics.com",
    "facebook.com"
];

var blockedCount = 0;

browser.webRequest.onBeforeRequest.addListener(
    function(details) {
        for (let domain of blockedDomains) {
            if (details.url.includes(domain)) {
                blockedCount++;

                browser.storage.local.set({blocked: blockedCount});
                console.log("Blocked:", details.url);

                return { cancel: true };
            }
        }
    },
    { urls: ["<all_urls>"] },
    ["blocking"]
);
