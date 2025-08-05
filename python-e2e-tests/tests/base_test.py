import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

class BaseTest:
    """Docker Compose環境用のSeleniumテストのベースクラス"""
    
    @pytest.fixture(autouse=True)
    def setup_driver(self):
        """テスト実行前のSeleniumドライバー設定"""
        # Firefox オプションの設定
        firefox_options = Options()
        firefox_options.add_argument("--no-sandbox")
        firefox_options.add_argument("--disable-dev-shm-usage")
        firefox_options.add_argument("--headless")  # Docker環境では常にヘッドレス
        
        # プロファイル設定
        firefox_options.set_preference("dom.webnotifications.enabled", False)
        firefox_options.set_preference("media.volume_scale", "0.0")
        firefox_options.set_preference("browser.tabs.remote.autostart", False)
        firefox_options.set_preference("browser.tabs.remote.autostart.2", False)
        
        try:
            # Firefoxドライバーの初期化
            self.driver = webdriver.Firefox(options=firefox_options)
            self.driver.set_window_size(1920, 1080)
            self.wait = WebDriverWait(self.driver, 10)
            
            # カウンターアプリのベースURL（Docker Compose内のサービス名）
            self.base_url = os.environ.get("APP_URL", "http://counter-app:3000")
            
            yield
            
        finally:
            # テスト後のクリーンアップ
            if hasattr(self, 'driver'):
                self.driver.quit()
    
    def navigate_to_app(self):
        """カウンターアプリにナビゲート"""
        self.driver.get(self.base_url)
        # ページが完全に読み込まれるまで待機
        self.wait.until(EC.presence_of_element_located((By.ID, "counter")))
    
    def get_counter_value(self):
        """現在のカウンター値を取得"""
        counter_element = self.driver.find_element(By.ID, "counter")
        return int(counter_element.text)
    
    def click_increase_button(self):
        """増加ボタンをクリック"""
        increase_btn = self.wait.until(EC.element_to_be_clickable((By.ID, "increaseBtn")))
        increase_btn.click()
    
    def click_decrease_button(self):
        """減少ボタンをクリック"""
        decrease_btn = self.wait.until(EC.element_to_be_clickable((By.ID, "decreaseBtn")))
        decrease_btn.click()
    
    def wait_for_counter_value(self, expected_value, timeout=5):
        """指定した値になるまで待機"""
        end_time = time.time() + timeout
        while time.time() < end_time:
            current_value = self.get_counter_value()
            if current_value == expected_value:
                return True
            time.sleep(0.1)
        return False