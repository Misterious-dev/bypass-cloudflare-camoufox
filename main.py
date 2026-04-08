from camoufox.sync_api import Camoufox
from browserforge.fingerprints import Screen
import sys

def get_balance_finance(address):
    with Camoufox(os=["windows", "macos", "linux"],locale=["en-US", "fr-FR", "de-DE"], screen=Screen(max_width=1920, max_height=1080)) as browser:
        page = browser.new_page()
        page.goto("https://app.step.finance/portfolio?wallet="+address)
        page.wait_for_timeout(25000)
        res = page.evaluate("document.querySelector('.items-center.step-number.text-display.mb-1').innerText")
        page.close()
        tx_date = "--"
        return (res, tx_date)
    
if __name__ == '__main__':

    worth, tx_date =  get_balance_finance(sys.argv[1])
                
    print(worth + "||" + tx_date)
    sys.stdout.flush()