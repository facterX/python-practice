import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/"


def fetch_html(url):
    """URLのHTMLを取得して返す。失敗したら None を返す"""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"エラー:ページを取得できませんでした({e})")
        return None

    return response.text


def parse_quotes(html):
    """HTMLから名言を取り出して、辞書のリストで返す"""
    soup = BeautifulSoup(html, "html.parser")
    quotes = []

    for block in soup.select("div.quote"):
        text_tag = block.select_one("span.text")
        author_tag = block.select_one("small.author")

        if text_tag is None or author_tag is None:
            continue  # 形が想定と違うブロックは飛ばす

        text = text_tag.get_text()
        author = author_tag.get_text()
        tags = [a.get_text() for a in block.select("a.tag")]

        quotes.append({"text": text, "author": author, "tags": tags})

    return quotes


def show_quotes(quotes):
    if len(quotes) == 0:
        print("名言が見つかりませんでした")
        return

    for i, q in enumerate(quotes, start=1):
        print(f"\n{i}. {q['text']}")
        print(f"   - {q['author']}")
        print(f"   タグ: {', '.join(q['tags'])}")


def input_page():
    """ページ番号を入力してもらう。失敗したら None を返す"""
    text = input("ページ番号 (1~10): ")
    try:
        page = int(text)
    except ValueError:
        print("エラー:1~10の範囲で整数を入力して下さい")
        return None
    if page < 1 or page > 10:
        print("エラー:1~10の範囲で整数を入力して下さい")
        return None

    return page


def main():
    print("=== 名言スクレイピングツール ===")

    while True:
        print("\nEnter: ページを取得  q: 終了")
        if input("> ") == "q":
            print("終了します")
            break

        page = input_page()
        if page is None:
            continue

        print("取得中...")
        html = fetch_html(f"{BASE_URL}page/{page}/")
        if html is None:
            continue

        quotes = parse_quotes(html)
        show_quotes(quotes)


main()
