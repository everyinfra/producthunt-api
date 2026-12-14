# Product Hunt API

[English](#english) · [中文](#中文)

## English

This repo reads public Product Hunt data with Python or curl. You can read the leaderboard and a product's details, launch comments, and user reviews. You need one EveryInfra API key. You do not need a Product Hunt account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 4 capabilities cost $1.39 to $2.78 per 1,000 calls. Failed calls and empty results are not charged. The EveryInfra Product Hunt API has 4 capabilities, all listed on the platform page: <https://everyinfra.com/en/producthunt-api?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/producthunt-api.git
cd producthunt-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py trending --out trending.csv
python main.py product "<product url>" --out product.json
python main.py comments "<product url>" --out comments.csv
python main.py reviews https://www.producthunt.com/products/claude --out reviews.csv
```

- For `product`, `comments` and `reviews`, pass a full /posts/<launch> or /products/<product> link. `comments` are launch discussions; `reviews` are rated product reviews. They are different content.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"producthunt","action":"trending","params":{}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `profile`, `comments`, and `reviews` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `trending` | $1.39 |
| `profile` | $2.78 |
| `comments` | $1.39 |
| `reviews` | $1.39 |

- Billing is per call, about $0.0014 to $0.0028 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=en_pricing>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `trending` (trending list)

| Field | Meaning |
|---|---|
| `name` | Name of the object itself, for account, product and business capabilities. |
| `tagline` | Product tagline. |
| `url` | Link to the record on the platform. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/producthunt-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=en_fields_trending>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `slug` | Short name used in the URL. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `tagline` | Product tagline. |
| `description` | Summary or description, usually shorter than text. |
| `url` | Link to the record on the platform. |
| `website` | External website entered by the account or business. |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `follower_count` | Followers. null means not disclosed, not 0. |
| `is_top_product` | Whether the product is a featured top product. |
| `topics` | Topic tags the product belongs to. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `latest_launch_name` | Name of the product's most recent launch (profile). |
| `latest_launch_at` | When the product's most recent launch was posted, ISO 8601 (for example 2026-07-27T00:01:00-07:00) (profile). |
| `contact_website` | The website where contact_email was found (profile). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/producthunt-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=en_fields_profile>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `vote_count` | Number of votes received (upvotes); the core popularity metric on Product Hunt. |
| `is_pinned` | Whether the comment is pinned. |
| `author_name` | Author's display name. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_is_verified` | Whether the reviewer is verified. |
| `product_name` | Product name. |
| `product_url` | Link to the product page. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/producthunt-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=en_fields_comments>

#### `reviews` (reviews)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `vote_count` | Number of votes received (upvotes); the core popularity metric on Product Hunt. |
| `review_type` | Review type. |
| `author_name` | Author's display name. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_headline` | The reviewer's one-line headline. |
| `product_name` | Product name. |
| `product_url` | Link to the product page. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/producthunt-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=en_fields_reviews>

### FAQ

**Do I need a Product Hunt account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=en_faq>

**Can I connect the Product Hunt API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=en_faq>.

**What legal points apply when I use Product Hunt data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Product Hunt data can I get?**

The EveryInfra Product Hunt API has 4 capabilities:

- trending list
- profile or object details
- comments
- reviews

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/producthunt-api?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=en_faq>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py trending --out trending.csv` | 2026-11-29 19:17 | 20 | $0.001389 |
| `python main.py product "<product url>" --out product.json` | 2026-11-29 19:18 | 1 | $0.002778 |
| `python main.py comments "<product url>" --out comments.csv` | 2026-11-29 19:18 | 6 | $0.001389 |
| `python main.py reviews https://www.producthunt.com/products/claude --out reviews.csv` | 2026-11-29 19:19 | 10 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Product Hunt 公开数据：读热榜，读产品资料、发布讨论和用户评价。只需一把 EveryInfra API Key，不用 Product Hunt 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 4 个能力每千次 $1.39 到 $2.78，失败和空结果不收费。Product Hunt 共 4 个能力：<https://everyinfra.com/producthunt-api?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/producthunt-api.git
cd producthunt-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py trending --out trending.csv
python main.py product "<产品链接>" --out product.json
python main.py comments "<产品链接>" --out comments.csv
python main.py reviews https://www.producthunt.com/products/claude --out reviews.csv
```

- `product`、`comments`、`reviews` 传 /posts/<发布短名> 或 /products/<产品短名> 完整链接；`comments` 是发布讨论，`reviews` 是带星级的产品评价，两者不是同一类内容。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"producthunt","action":"trending","params":{}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`profile`、`comments`、`reviews` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 热榜 | `trending` | $1.39 |
| 主页或对象详情 | `profile` | $2.78 |
| 评论 | `comments` | $1.39 |
| 评价 | `reviews` | $1.39 |

- 按调用次数计费，每次约 $0.0014 到 $0.0028；失败、空结果、参数错误和鉴权失败都不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=zh_pricing>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `trending`（热榜）

| 字段 | 含义 |
|---|---|
| `name` | 名称。 |
| `tagline` | 产品标语。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/producthunt-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=zh_fields_trending>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `slug` | URL 短名。 |
| `name` | 名称。 |
| `tagline` | 产品标语。 |
| `description` | 简介或描述，通常比 text 短。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `website` | 账号或商家填写的外链网址。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `rating` | 评分。 |
| `follower_count` | 粉丝数。 |
| `is_top_product` | 是否为置顶推荐产品。 |
| `topics` | 所属话题标签。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `latest_launch_name` | 这个产品最近一次发布（launch）的名称（profile）。 |
| `latest_launch_at` | 这个产品最近一次发布（launch）的时间，ISO 8601 格式（如 2026-07-27T00:01:00-07:00）（profile）。 |
| `contact_website` | 找到 contact_email 的网站（profile）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/producthunt-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=zh_fields_profile>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `vote_count` | 获得的投票数（upvotes），PH 上的核心热度指标。 |
| `is_pinned` | 是否置顶。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_is_verified` | 评价人是否认证。 |
| `product_name` | 产品名称。 |
| `product_url` | 产品页链接。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/producthunt-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=zh_fields_comments>

#### `reviews`（评价）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `rating` | 评分。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `vote_count` | 获得的投票数（upvotes），PH 上的核心热度指标。 |
| `review_type` | 评价类型。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_headline` | 评价人的一句话头衔。 |
| `product_name` | 产品名称。 |
| `product_url` | 产品页链接。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/producthunt-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=zh_fields_reviews>

### 常见问题

**调用时要不要提供 Product Hunt 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=zh_faq>

**能把 Product Hunt 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=zh_faq>。

**用 Product Hunt 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Product Hunt 的哪些数据？**

Product Hunt 有 4 个能力：热榜、主页或对象详情、评论、评价。每个能力的参数和返回字段见平台页 <https://everyinfra.com/producthunt-api?utm_source=github&utm_medium=example_repo&utm_campaign=producthunt-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py trending --out trending.csv` | 2026-11-29 19:17 | 20 | $0.001389 |
| `python main.py product "<产品链接>" --out product.json` | 2026-11-29 19:18 | 1 | $0.002778 |
| `python main.py comments "<产品链接>" --out comments.csv` | 2026-11-29 19:18 | 6 | $0.001389 |
| `python main.py reviews https://www.producthunt.com/products/claude --out reviews.csv` | 2026-11-29 19:19 | 10 | $0.001389 |

`profile` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "1389272",
  "description": "Aide is a menu bar Activity Monitor for macOS. The dot insid…",
  "review_count": 0,
  "rating": 0,
  "follower_count": 23,
  "rating_scale": 5
}
```

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
