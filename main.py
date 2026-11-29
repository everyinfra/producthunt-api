"""Product Hunt API 示例（Product Hunt API in Python）。

  python main.py trending --out trending.csv                                           # 热榜 / leaderboard
  python main.py product "<产品链接>" --out product.json                               # 产品资料 / product detail
  python main.py comments "<产品链接>" --out comments.csv                              # 发布讨论 / comments
  python main.py reviews https://www.producthunt.com/products/claude --out reviews.csv # 用户评价 / reviews
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("trending", help="热榜 / leaderboard")
    t.add_argument("--days", type=int, help="往前看几天 / days back")
    pr = sub.add_parser("product", help="产品资料 / product details")
    pr.add_argument("url")
    c = sub.add_parser("comments", help="发布讨论 / launch comments")
    c.add_argument("url")
    r = sub.add_parser("reviews", help="用户评价 / user reviews")
    r.add_argument("url")
    for x in (t, pr, c, r):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "trending":
        params = {**({"days": a.days} if a.days else {})}
        rows, charged = fetch("trending", params)
    elif a.cmd == "product":
        rows, charged = fetch("profile", {"url": a.url})
    elif a.cmd == "comments":
        rows, charged = fetch("comments", {"url": a.url})
    else:
        rows, charged = fetch("reviews", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
