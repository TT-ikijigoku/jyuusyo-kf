# 必要なライブラリをインポート
import os
import streamlit as st       # Webアプリを簡単に作れるライブラリ
import requests              # Web APIにアクセスするためのライブラリ
import pandas as pd          # 表形式データを扱うライブラリ
from urllib.parse import quote  # URLに日本語を安全に埋め込むための関数

# 作業ディレクトリを現在のファイルの場所に変更
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# 住所から緯度経度を取得する関数
def geocode(address):
    # OpenStreetMapのNominatim APIを利用
    url = "https://nominatim.openstreetmap.org/search"
    params = {"q": address, "format": "json", "limit": 1}
    headers = {"User-Agent": "Mozilla/5.0 (TrainingProject)"}
    try:
        res = requests.get(url, params=params, headers=headers)
        res.raise_for_status()   # 通信エラーがあれば例外を出す
        data = res.json()        # 結果をJSON形式で受け取る
        if len(data) == 0:
            return None, None    # 住所が見つからなければ空を返す
        return float(data[0]["lat"]), float(data[0]["lon"])
    except Exception:
        return None, None        # エラー時は空を返す

# Streamlitアプリのタイトル
st.title("住所から緯度経度を取得して地図表示＋検索リンク")

# ユーザー入力欄
address = st.text_input("住所を入力してください", "東京都新宿区西新宿7丁目")

# ボタンを押したら処理開始
if st.button("検索する"):
    lat, lon = geocode(address)
    if lat and lon:
        st.success(f"緯度: {lat}, 経度: {lon}")
        # 緯度経度をDataFrameにして地図表示
        df = pd.DataFrame([[lat, lon]], columns=["lat", "lon"])
        st.map(df)
    else:
        st.warning("緯度経度は取得できませんでした。検索リンクを利用してください。")

    # 各種検索リンクを日本語住所で作成
    st.markdown(f"[DuckDuckGo マップ](https://duckduckgo.com/?q={quote(address)}&ia=maps)")
    st.markdown(f"[Startpage 検索](https://www.startpage.com/sp/search?q={quote(address)})")
    st.markdown(f"[Google Maps](https://www.google.com/maps/search/{quote(address)})")
    st.markdown(f"[MSN Maps](https://www.bing.com/maps?q={quote(address)})")

    # 周辺情報検索リンク（飲食店・観光地）
    st.markdown(f"[DuckDuckGoで周辺の飲食店検索](https://duckduckgo.com/?q={quote(address)}+飲食店&ia=web)")
    st.markdown(f"[Googleで周辺の観光地検索](https://www.google.com/search?q={quote(address)}+観光地)")
