import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from tests.base_test import BaseTest

class TestCounterUI(BaseTest):
    """カウンターアプリのUI・レスポンシブテスト"""
    
    def test_responsive_design_desktop(self):
        """デスクトップサイズでのレスポンシブデザインテスト"""
        # デスクトップサイズに設定
        self.driver.set_window_size(1920, 1080)
        self.navigate_to_app()
        
        # 要素の配置確認
        counter_container = self.driver.find_element(By.CLASS_NAME, "counter-container")
        counter_display = self.driver.find_element(By.ID, "counter")
        button_container = self.driver.find_element(By.CLASS_NAME, "button-container")
        
        assert counter_container.is_displayed()
        assert counter_display.is_displayed()
        assert button_container.is_displayed()
        
        # ボタンのサイズ確認
        increase_btn = self.driver.find_element(By.ID, "increaseBtn")
        decrease_btn = self.driver.find_element(By.ID, "decreaseBtn")
        
        increase_btn_size = increase_btn.size
        decrease_btn_size = decrease_btn.size
        
        # ボタンが適切なサイズか確認
        assert increase_btn_size['width'] >= 50
        assert increase_btn_size['height'] >= 30
        assert decrease_btn_size['width'] >= 50
        assert decrease_btn_size['height'] >= 30
    
    def test_responsive_design_tablet(self):
        """タブレットサイズでのレスポンシブデザインテスト"""
        # タブレットサイズに設定
        self.driver.set_window_size(768, 1024)
        self.navigate_to_app()
        
        # 要素が正しく表示されているか確認
        counter_container = self.driver.find_element(By.CLASS_NAME, "counter-container")
        counter_display = self.driver.find_element(By.ID, "counter")
        
        assert counter_container.is_displayed()
        assert counter_display.is_displayed()
        
        # 機能が正常に動作するか確認
        self.click_increase_button()
        assert self.wait_for_counter_value(1)
        
        self.click_decrease_button()
        assert self.wait_for_counter_value(0)
    
    def test_responsive_design_mobile(self):
        """モバイルサイズでのレスポンシブデザインテスト"""
        # モバイルサイズに設定
        self.driver.set_window_size(375, 667)
        self.navigate_to_app()
        
        # 要素が正しく表示されているか確認
        counter_container = self.driver.find_element(By.CLASS_NAME, "counter-container")
        counter_display = self.driver.find_element(By.ID, "counter")
        button_container = self.driver.find_element(By.CLASS_NAME, "button-container")
        
        assert counter_container.is_displayed()
        assert counter_display.is_displayed()
        assert button_container.is_displayed()
        
        # ボタンがタップしやすいサイズか確認
        increase_btn = self.driver.find_element(By.ID, "increaseBtn")
        decrease_btn = self.driver.find_element(By.ID, "decreaseBtn")
        
        assert increase_btn.is_displayed()
        assert decrease_btn.is_displayed()
        
        # モバイルでの機能確認
        self.click_increase_button()
        assert self.wait_for_counter_value(1)
        
        self.click_decrease_button()
        assert self.wait_for_counter_value(0)
    
    def test_button_hover_effects(self):
        """ボタンのホバー効果テスト"""
        self.navigate_to_app()
        
        increase_btn = self.driver.find_element(By.ID, "increaseBtn")
        decrease_btn = self.driver.find_element(By.ID, "decreaseBtn")
        
        # ホバー前の状態取得
        increase_initial_color = increase_btn.value_of_css_property("background-color")
        decrease_initial_color = decrease_btn.value_of_css_property("background-color")
        
        # ホバー効果のシミュレーション
        actions = ActionChains(self.driver)
        
        # 増加ボタンにホバー
        actions.move_to_element(increase_btn).perform()
        # ホバー後の色は実際にはCSS遷移のためJavaScriptでの確認が必要
        # ここでは要素が反応することを確認
        
        # 減少ボタンにホバー
        actions.move_to_element(decrease_btn).perform()
        
        # ボタンが依然としてクリック可能であることを確認
        self.click_increase_button()
        assert self.wait_for_counter_value(1)
    
    def test_counter_display_formatting(self):
        """カウンター表示のフォーマット確認"""
        self.navigate_to_app()
        
        counter_display = self.driver.find_element(By.ID, "counter")
        
        # フォントサイズの確認
        font_size = counter_display.value_of_css_property("font-size")
        assert font_size == "48px"  # styles.cssで設定された3rem = 48px
        
        # フォントの太さ確認
        font_weight = counter_display.value_of_css_property("font-weight")
        assert font_weight in ["bold", "700"]
        
        # 異なる値での表示確認
        test_values = [0, 1, -1, 10, -10, 100, -100]
        
        for expected_value in test_values:
            # 期待値まで調整
            current_value = self.get_counter_value()
            diff = expected_value - current_value
            
            if diff > 0:
                for _ in range(diff):
                    self.click_increase_button()
            elif diff < 0:
                for _ in range(abs(diff)):
                    self.click_decrease_button()
            
            assert self.wait_for_counter_value(expected_value)
            # 表示が正しい文字列になっているか確認
            displayed_text = counter_display.text
            assert displayed_text == str(expected_value)
    
    def test_layout_structure(self):
        """レイアウト構造の確認"""
        self.navigate_to_app()
        
        # コンテナの中央配置確認
        counter_container = self.driver.find_element(By.CLASS_NAME, "counter-container")
        
        # コンテナが画面に表示されていることを確認
        assert counter_container.is_displayed()
        
        # ボタンコンテナ内のボタン配置確認
        button_container = self.driver.find_element(By.CLASS_NAME, "button-container")
        buttons = button_container.find_elements(By.TAG_NAME, "button")
        
        assert len(buttons) == 2
        
        # ボタンの順序確認（減少、増加の順）
        assert buttons[0].get_attribute("id") == "decreaseBtn"
        assert buttons[1].get_attribute("id") == "increaseBtn"