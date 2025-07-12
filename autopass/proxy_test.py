import os
import zipfile

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService

PROXY_HOST = 'asc1.proxi.es'  # rotating proxy or host
PROXY_PORT = 3450 # port
PROXY_USER = 'proxidize-Vr0D0' # username
PROXY_PASS = 'Lz00R' # password

from pathlib import Path
from selenium.webdriver import ChromeOptions


def install_plugin(
    chrome_options: ChromeOptions, proxy_host: str, proxy_port: int, username: str, password: str
) -> None:
    """Install plugin on the fly for proxy authentication
    
    :type chrome_options: ChromeOptions
    :param chrome_options: ChromeOptions instance to add plugin
    :type proxy_host: str
    :param proxy_host: Proxy host
    :type proxy_port: int
    :param proxy_port: Proxy port
    :type username: str
    :param username: Proxy username
    :type password: str
    :param password: Proxy password
    """

    manifest_json = """
{
    "version": "1.0.0",
    "manifest_version": 3,
    "name": "Chrome Proxy Authentication",
    "permissions": [
        "proxy",
        "tabs",
        "unlimitedStorage",
        "storage",
        "webRequest",
        "webRequestAuthProvider"
    ],
    "host_permissions": [
        "<all_urls>"
    ],
    "background": {
        "service_worker": "background.js"
    },
    "minimum_chrome_version": "108"
}
"""

    background_js = """
var config = {
    mode: "fixed_servers",
    rules: {
        singleProxy: {
            scheme: "http",
            host: "%s",
            port: %s
        },
        bypassList: ["localhost"]
    }
};
chrome.proxy.settings.set({value: config, scope: "regular"}, function() {});
function callbackFn(details) {
    return {
        authCredentials: {
            username: "%s",
            password: "%s"
        }
    };
}
chrome.webRequest.onAuthRequired.addListener(
    callbackFn,
    { urls: ["<all_urls>"] },
    ['blocking']
);
""" % (
        proxy_host,
        proxy_port,
        username,
        password,
    )

    plugin_folder = Path.cwd() / "proxy_auth_plugin"
    plugin_folder.mkdir(exist_ok=True)

    with open(plugin_folder / "manifest.json", "w") as manifest_file:
        manifest_file.write(manifest_json)

    with open(plugin_folder / "background.js", "w") as background_js_file:
        background_js_file.write(background_js)

    chrome_options.add_argument(f"--load-extension={plugin_folder}")

def get_chromedriver(use_proxy=False, user_agent=None):
    service = ChromeService(executable_path="C:\\webdrivers\\chromedriver-win64\\chromedriver.exe")
    # path = os.path.dirname(os.path.abspath(__file__))
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)
    if use_proxy:
        # pluginfile = 'proxy_auth_plugin.zip'

        # with zipfile.ZipFile(pluginfile, 'w') as zp:
        #     zp.writestr("manifest.json", manifest_json)
        #     zp.writestr("background.js", background_js)
        # options.add_extension(pluginfile)
        # install_plugin(
        #     options, PROXY_HOST, PROXY_PORT, PROXY_USER, PROXY_PASS
        # )
        # options.add_extension("proxy_auth_plugin.crx")
         pass
    if user_agent:
       options.add_argument('--user-agent=%s' % user_agent)
    options.add_argument(f"--load-extension=proxy_auth_plugin")
    driver = webdriver.Chrome(service=service, options=options)
    return driver

def main():
    driver = get_chromedriver(use_proxy=True)
    #driver.get('https://www.google.com/search?q=my+ip+address')
    driver.get('https://httpbin.org/ip')

if __name__ == '__main__':
    main()