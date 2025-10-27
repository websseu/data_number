from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time, random

# ----------------------------
# 0. User-Agent 후보 리스트
# ----------------------------
user_agents = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:123.0) Gecko/20100101 Firefox/123.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:123.0) Gecko/20100101 Firefox/123.0",
]

# ----------------------------
# 1. Chrome 옵션 설정
# ----------------------------
options = ChromeOptions()
ua = random.choice(user_agents)
options.add_argument(f"user-agent={ua}")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--disable-infobars")
options.add_argument("--disable-notifications")
options.add_experimental_option("prefs", {
    "profile.default_content_setting_values.geolocation": 2,
    "profile.default_content_setting_values.notifications": 2
})

print("사용 중인 UA:", ua)

# ----------------------------
# 2. 브라우저 실행
# ----------------------------
browser = webdriver.Chrome(options=options)
browser.get("https://www.google.com/")
time.sleep(random.uniform(2, 4))

# ----------------------------
# 3. 검색창에 천천히 입력하기
# ----------------------------
query = "site:https://www.thecall.co.kr/"
search_box = browser.find_element(By.NAME, "q")

for ch in query:
    search_box.send_keys(ch)
    time.sleep(random.uniform(0.08, 0.25))  # 사람처럼 입력 간격

time.sleep(random.uniform(1.0, 2.0))  # 잠깐 멈췄다가
search_box.send_keys(Keys.RETURN)
print("검색 실행 완료:", query)

# ----------------------------
# 4. 결과 페이지 대기
# ----------------------------
time.sleep(random.uniform(5, 7))
print("현재 페이지:", browser.title)

# ----------------------------
# 5. 스크린샷 저장 (선택)
# ----------------------------
browser.save_screenshot("google_search_result.png")
print("스크린샷 저장 완료")

# ----------------------------
# 6. 종료
# ----------------------------
time.sleep(3)
browser.quit()
