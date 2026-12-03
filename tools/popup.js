const cookies = await chrome.cookies.getAll({"url": 'https://x.com'});

const cookiesDict = {};

cookies.forEach(c => {
    cookiesDict[c.name] = c.value;
})
const json = JSON.stringify(cookiesDict);
document.querySelector('.cookies').value = json;

const highEntropyUA = await window.navigator.userAgentData.getHighEntropyValues(['architecture']);
const ch_ua_list = [];
highEntropyUA.brands.forEach(e => {
    ch_ua_list.push(`"${e.brand}";v="${e.version}"`);
});
const ch_ua = ch_ua_list.join(', ');
const uaMobile = highEntropyUA.mobile ? '?1' : '?0';
const platform = `"${highEntropyUA.platform}"`;

const code = `UserAgent(
    '${ch_ua}',
    '${uaMobile}',
    '${platform}',
    '${window.navigator.userAgent}'
)`;
document.querySelector('.user-agent').value = code;
