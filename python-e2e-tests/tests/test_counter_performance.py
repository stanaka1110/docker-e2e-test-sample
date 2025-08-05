import pytest
import time
from tests.base_test import BaseTest

class TestCounterPerformance(BaseTest):
    """カウンターアプリのパフォーマンステスト"""
    
    def test_rapid_clicking_performance(self):
        """高速クリック時のパフォーマンステスト"""
        self.navigate_to_app()
        
        # 100回の高速クリックのパフォーマンス測定
        start_time = time.time()
        
        for i in range(100):
            self.click_increase_button()
        
        end_time = time.time()
        duration = end_time - start_time
        
        # 最終値の確認
        assert self.wait_for_counter_value(100, timeout=10)
        final_value = self.get_counter_value()
        assert final_value == 100
        
        # パフォーマンス確認（30秒以内）
        assert duration < 30, f"100回のクリックに{duration:.2f}秒かかりました"
        
        print(f"100回のクリック実行時間: {duration:.2f}秒")
    
    def test_alternating_clicks_stress(self):
        """交互クリックのストレステスト"""
        self.navigate_to_app()
        
        # 50回ずつ交互にクリック
        for i in range(50):
            self.click_increase_button()
            self.click_decrease_button()
        
        # 最終的に0に戻っているか確認
        assert self.wait_for_counter_value(0, timeout=10)
        assert self.get_counter_value() == 0
    
    def test_large_number_handling(self):
        """大きな数値での動作確認"""
        self.navigate_to_app()
        
        # 500回クリックして大きな数値をテスト
        click_count = 500
        start_time = time.time()
        
        for i in range(click_count):
            self.click_increase_button()
            # 進捗確認（100回ごと）
            if (i + 1) % 100 == 0:
                current_value = self.get_counter_value()
                expected_value = i + 1
                print(f"進捗: {i+1}/{click_count}, 現在値: {current_value}")
        
        end_time = time.time()
        duration = end_time - start_time
        
        # 最終値確認
        assert self.wait_for_counter_value(click_count, timeout=15)
        final_value = self.get_counter_value()
        assert final_value == click_count
        
        print(f"{click_count}回のクリック実行時間: {duration:.2f}秒")
        
        # 負の大きな数値もテスト
        for i in range(click_count * 2):
            self.click_decrease_button()
        
        expected_negative = -click_count
        assert self.wait_for_counter_value(expected_negative, timeout=15)
        final_negative_value = self.get_counter_value()
        assert final_negative_value == expected_negative
    
    def test_concurrent_button_interactions(self):
        """ボタンの同時操作シミュレーション"""
        self.navigate_to_app()
        
        # 高速で交互にボタンを押す
        operations = [
            (self.click_increase_button, 1),
            (self.click_increase_button, 2),
            (self.click_decrease_button, 1),
            (self.click_increase_button, 2),
            (self.click_increase_button, 3),
            (self.click_decrease_button, 2),
            (self.click_decrease_button, 1),
            (self.click_increase_button, 2),
        ]
        
        for operation, expected_value in operations:
            operation()
            # 各操作後に値が正しく更新されているか確認
            assert self.wait_for_counter_value(expected_value, timeout=2)
            actual_value = self.get_counter_value()
            assert actual_value == expected_value, f"期待値: {expected_value}, 実際の値: {actual_value}"