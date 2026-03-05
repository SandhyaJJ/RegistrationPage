# https://demo.automationtesting.in/Register.html

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    #browser = p.webkit.launch(headless=False)
    page = browser.new_page()
    
    page.goto("https://demo.automationtesting.in/Register.html")
    page.wait_for_url("https://demo.automationtesting.in/Register.html")
    print("URL is launched")
    
    page.locator('//input[@placeholder="First Name"]').fill("firstName123")
    page.locator('//input[@placeholder="Last Name"]').type("LastName123")
    page.locator('//textarea[@ng-model="Adress"]').fill("address123, testing")
    page.locator('//input[@type="email"]').fill("email123@gmail.com")
    
    page.locator('//input[@type="tel"]').fill("8939225522")
    
    page.locator('//input[@value="FeMale"]').click()
    page.wait_for_timeout(500)
    
    all_hobbies = page.locator('//input[@type="checkbox"]').all()
    print("Listes hobbies are",len(all_hobbies))
    for i in all_hobbies:
        i.check()
    print("Hobbies got selected.")    
    page.locator('//input[@id="checkbox2"]').uncheck()
    
    # Languages
    # page.locator('//div[@id="msdd"]').click()
    # options=('//li[@class="ng-scope"]')
    # count=options.count()
    # for i in count:
    #     page.locator(options[i]).click()
    
    page.locator('//div[@id="msdd"]').click()
    page.locator('//a[text()="Arabic"]').click()
    page.wait_for_timeout(5000)
    
    # page.locator('//div[@id="msdd"]').click()
    # all_options = page.locator('//a[@class="ui-corner-all"]').all() #to get all options from the dropdown
    # print(len(all_options))
    # for i in all_options:
    #     page.wait_for_timeout(200)
    #     i.click()    
    #     page.wait_for_timeout(200)
    # page.wait_for_timeout(1000)
    
    # Customized drop downs - 1
    page.locator('//span[@class="select2-selection select2-selection--single"]').click()
    page.locator('//input[@class="select2-search__field"]').fill("South Africa")
    page.locator('//li[text()="South Africa"]').click()
    #############(((((((OR)))))))#######################
    # country = page.locator('//select[@id="country"]')
    # country.select_option(label="India")
    
    #Select Drop downs
    #Skills -> Select Skills
    page.select_option("#Skills",label="Analytics")
    
    # Date of Birth -> year; month; day
    page.select_option("#yearbox",label="1916")
    page.select_option('select[placeholder="Month"]',label="January")
    page.select_option("#daybox",label="2")
    page.wait_for_timeout(3000)
    
    page.locator('//input[@id="firstpassword"]').fill("testing@123")
    
    page.locator('//input[@id="secondpassword"]').fill("testing@123")
    page.wait_for_timeout(5000)
    
    page.locator('//input[@id="imagesrc"]').set_input_files('D://PlaywrightWithPythonCourse//FileUpload//test.docx')
    page.wait_for_timeout(5000)
    
    