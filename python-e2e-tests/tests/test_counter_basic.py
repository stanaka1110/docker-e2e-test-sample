import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from tests.base_test import BaseTest

class TestCounterBasic(BaseTest):
    """カウンターアプリの基本機能テスト"""
    
    def test_page_loads_correctly(self):
        """ページが正しく読み込まれることを確認"""
        self.navigate_to_app()
        
        # タイトルの確認
        assert "カウンターアプリ" in self.driver.title
        
        # ヘッダーの確認
        header = self.driver.find_element(By.TAG_NAME, "h1")
        assert header.text == "カウンター"
        
        # 初期カウント値の確認
        assert self.get_counter_value() == 0
        
        # ボタンの存在確認
        increase_btn = self.driver.find_element(By.ID, "increaseBtn")
        decrease_btn = self.driver.find_element(By.ID, "decreaseBtn")
        
        assert increase_btn.is_displayed()
        assert decrease_btn.is_displayed()
        assert increase_btn.text == "+"
        assert decrease_btn.text == "-"
    
    def test_counter_increase_functionality(self):
        """カウンター増加機能のテスト"""
        self.navigate_to_app()
        
        # 初期値確認
        assert self.get_counter_value() == 0
        
        # +ボタンを1回クリック
        self.click_increase_button()
        assert self.wait_for_counter_value(1)
        assert self.get_counter_value() == 1
        
        # +ボタンをさらに4回クリック
        for i in range(4):
            self.click_increase_button()
        
        assert self.wait_for_counter_value(5)
        assert self.get_counter_value() == 5
    
    def test_counter_decrease_functionality(self):
        """カウンター減少機能のテスト"""
        self.navigate_to_app()
        
        # 初期値確認
        assert self.get_counter_value() == 0
        
        # -ボタンを1回クリック
        self.click_decrease_button()
        assert self.wait_for_counter_value(-1)
        assert self.get_counter_value() == -1
        
        # -ボタンをさらに4回クリック
        for i in range(4):
            self.click_decrease_button()
        
        assert self.wait_for_counter_value(-5)
        assert self.get_counter_value() == -5
    
    def test_counter_mixed_operations(self):
        """増加と減少の組み合わせテスト"""
        self.navigate_to_app()
        
        # 初期値確認
        assert self.get_counter_value() == 0
        
        # +ボタンを3回クリック
        for i in range(3):
            self.click_increase_button()
        assert self.wait_for_counter_value(3)
        assert self.get_counter_value() == 3
        
        # -ボタンを1回クリック
        self.click_decrease_button()
        assert self.wait_for_counter_value(2)
        assert self.get_counter_value() == 2
        
        # -ボタンを5回クリック
        for i in range(5):
            self.click_decrease_button()
        assert self.wait_for_counter_value(-3)
        assert self.get_counter_value() == -3
        
        # +ボタンを3回クリックして0に戻す
        for i in range(3):
            self.click_increase_button()
        assert self.wait_for_counter_value(0)
        assert self.get_counter_value() == 0
    
    def test_button_styles(self):
        """ボタンのスタイル確認"""
        self.navigate_to_app()
        
        increase_btn = self.driver.find_element(By.ID, "increaseBtn")
        decrease_btn = self.driver.find_element(By.ID, "decreaseBtn")
        
        # ボタンのクラス確認
        assert "increase-btn" in increase_btn.get_attribute("class")
        assert "decrease-btn" in decrease_btn.get_attribute("class")
        
        # ボタンが有効か確認
        assert increase_btn.is_enabled()
        assert decrease_btn.is_enabled()
        
        # ボタンがクリック可能か確認
        assert increase_btn.is_displayed()
        assert decrease_btn.is_displayed()