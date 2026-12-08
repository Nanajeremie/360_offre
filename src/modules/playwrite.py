from playwright.async_api import Browser, Page, Playwright


class PlayWriteModule:
    """Playwright module"""
    def __init__(self, playwright:Playwright):
        self.playwright = playwright
    
    async def getBrowser(self)->Browser:
        """This method create browser"""
        chromium = self.playwright.chromium
        browser = await chromium.launch(
            headless=False, 
            slow_mo=1000,
            args=[
                '--disable-blink-features=AutomationControlled',
                '--no-sandbox',
                '--disable-dev-shm-usage'
            ]
        )
        return browser
    
    async def getNewPage(self)->tuple[Browser,Page]:
        """This method"""
        browser = await self.getBrowser()
        page = await browser.new_page()
        await page.set_extra_http_headers({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br'
        })
        return browser,page
    
    