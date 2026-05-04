# chatGPT

多分野の情報取集やアルゴリズムをコーディングをしたいと思っています

## 内容 / Contents

### アルゴリズム / Algorithms

| Category | Files |
|---|---|
| [Sorting](algorithms/sorting/) | bubble_sort, merge_sort, quick_sort, heap_sort |
| [Searching](algorithms/searching/) | binary_search, bfs_dfs |
| [Graph](algorithms/graph/) | dijkstra, topological_sort |
| [Dynamic Programming](algorithms/dynamic_programming/) | fibonacci, knapsack, longest_common_subsequence |

### ChatGPT API

- [simple_chat.py](chatgpt_api/simple_chat.py) — Multi-turn chat client using the OpenAI API

## 使い方 / Usage

各ファイルはそのまま実行できます:

```bash
python algorithms/sorting/bubble_sort.py
python algorithms/dynamic_programming/fibonacci.py
```

ChatGPT API クライアントの実行:

```bash
cd chatgpt_api
pip install -r requirements.txt
export OPENAI_API_KEY="your-api-key-here"
python simple_chat.py
```
