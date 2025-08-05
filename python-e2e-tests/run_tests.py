#!/usr/bin/env python3
"""
E2Eテスト実行スクリプト
DockerのFirefoxを使用してカウンターアプリをテストします。
"""

import os
import sys
import subprocess
import time
import requests
import argparse

def check_app_running(url="http://localhost:3000", timeout=30):
    """アプリケーションが起動しているかチェック"""
    print(f"アプリケーションの起動確認中: {url}")
    
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print("✅ アプリケーションが起動しています")
                return True
        except requests.exceptions.RequestException:
            pass
        
        print("⏳ アプリケーションの起動を待機中...")
        time.sleep(2)
    
    print("❌ アプリケーションが起動していません")
    return False

def install_dependencies():
    """依存関係のインストール"""
    print("📦 依存関係をインストール中...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True, capture_output=True, text=True)
        print("✅ 依存関係のインストール完了")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 依存関係のインストール失敗: {e}")
        print(f"エラー出力: {e.stderr}")
        return False

def run_tests(test_args):
    """テストの実行"""
    print("🧪 E2Eテストを実行中...")
    
    # レポートディレクトリの作成
    os.makedirs("reports", exist_ok=True)
    os.makedirs("reports/screenshots", exist_ok=True)
    
    # pytestコマンドの構築
    cmd = [
        sys.executable, "-m", "pytest",
        "tests/",
        "-v",  # 詳細出力
        "--html=reports/report.html",  # HTMLレポート
        "--self-contained-html",  # 自己完結型HTML
        "--tb=short",  # トレースバックを短縮
    ]
    
    # 追加引数の適用
    if test_args:
        cmd.extend(test_args)
    
    try:
        result = subprocess.run(cmd, text=True, capture_output=True)
        
        print("\n" + "="*50)
        print("テスト実行結果:")
        print("="*50)
        print(result.stdout)
        
        if result.stderr:
            print("\nエラー・警告:")
            print(result.stderr)
        
        if result.returncode == 0:
            print("✅ すべてのテストが成功しました")
        else:
            print("❌ 一部のテストが失敗しました")
        
        print(f"\n📊 詳細レポート: reports/report.html")
        return result.returncode == 0
        
    except Exception as e:
        print(f"❌ テスト実行中にエラーが発生: {e}")
        return False

def main():
    """メイン処理"""
    parser = argparse.ArgumentParser(description="カウンターアプリのE2Eテスト実行")
    parser.add_argument(
        "--skip-app-check", 
        action="store_true", 
        help="アプリケーションの起動確認をスキップ"
    )
    parser.add_argument(
        "--headless", 
        action="store_true", 
        help="ヘッドレスモードでテスト実行"
    )
    parser.add_argument(
        "--install-deps", 
        action="store_true", 
        help="依存関係を自動インストール"
    )
    parser.add_argument(
        "pytest_args", 
        nargs="*", 
        help="pytestに渡す追加引数"
    )
    
    args = parser.parse_args()
    
    print("🎯 カウンターアプリ E2Eテスト")
    print("="*40)
    
    # 依存関係のインストール
    if args.install_deps:
        if not install_dependencies():
            sys.exit(1)
    
    # アプリケーション起動確認
    if not args.skip_app_check:
        if not check_app_running():
            print("\n💡 カウンターアプリを起動してください:")
            print("   cd counter-app && npm run dev")
            sys.exit(1)
    
    # pytest引数の準備
    pytest_args = args.pytest_args.copy()
    if args.headless:
        pytest_args.append("--headless")
    
    # テスト実行
    success = run_tests(pytest_args)
    
    if success:
        print("\n🎉 テスト完了!")
        sys.exit(0)
    else:
        print("\n💥 テスト失敗")
        sys.exit(1)

if __name__ == "__main__":
    main()