# ChatGPT API Client

OpenAI API を使ったマルチターン対話クライアントのサンプルです。

## セットアップ

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## APIキーの設定

```bash
export OPENAI_API_KEY="your-api-key-here"
```

## 実行

```bash
python simple_chat.py
```

`quit` または `exit` と入力すると終了します。

## 仕組み

- 会話履歴をリストで保持し、毎回 API に渡すことでマルチターン対話を実現
- モデルは `gpt-4o-mini` を使用（コスト効率重視）
- `OPENAI_API_KEY` 環境変数から APIキーを読み込み
