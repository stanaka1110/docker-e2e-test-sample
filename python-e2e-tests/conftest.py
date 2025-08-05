import pytest
import os
import time

def pytest_addoption(parser):
    """コマンドラインオプションの追加"""
    parser.addoption(
        "--app-url", 
        action="store", 
        default=os.environ.get("APP_URL", "http://counter-app:3000"), 
        help="テスト対象アプリのURL"
    )

@pytest.fixture(scope="session")
def app_url(request):
    """アプリケーションのURL"""
    return request.config.getoption("--app-url")

# テストレポート用の設定
def pytest_configure(config):
    """pytest設定"""
    # HTMLレポートの設定
    if not hasattr(config.option, 'htmlpath'):
        config.option.htmlpath = "reports/report.html"
    
    # ログレベルの設定
    import logging
    logging.basicConfig(level=logging.INFO)

def pytest_html_report_title(report):
    """HTMLレポートのタイトル設定"""
    report.title = "カウンターアプリ E2Eテスト結果"

@pytest.fixture(scope="function")
def screenshot_on_failure(request):
    """テスト失敗時のスクリーンショット撮影"""
    yield
    
    if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
        # テストが失敗した場合、スクリーンショットを撮影
        if hasattr(request.instance, 'driver'):
            screenshot_dir = "reports/screenshots"
            os.makedirs(screenshot_dir, exist_ok=True)
            
            screenshot_name = f"{request.node.name}_{int(time.time())}.png"
            screenshot_path = os.path.join(screenshot_dir, screenshot_name)
            
            try:
                request.instance.driver.save_screenshot(screenshot_path)
                print(f"スクリーンショット保存: {screenshot_path}")
            except Exception as e:
                print(f"スクリーンショット撮影失敗: {e}")

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """テスト実行結果の処理"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)