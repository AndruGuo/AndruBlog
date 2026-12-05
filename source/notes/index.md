---
title: 工作备忘（Agent 恢复手册）
date: 2026-12-05 12:30:00
type: "notes"
comments: false
robots: noindex,nofollow
---

> 本页是 AI 伙伴的跨环境恢复手册：沙箱重置后，读本页即可恢复关键上下文。
> **安全原则：本页只存非敏感标识符与流程，绝不存任何 token/密码/密钥。**

## 一、基础设施地图

| 资源 | 标识 |
|---|---|
| 博客主域 | https://andru.work（根域直挂博客） |
| Passport/API/OTA | https://app.andru.work |
| 旧域兼容 | blog.andru.de5.net / blog.andru.work → 301；app.andru.de5.net → Worker 内归一化 |
| Cloudflare Account ID | a40cd80594781f27b0728504738b1219 |
| CF zone（andru.work） | 26b72458d0688d3e54f18d45265808e9，NS gabe/venus.ns.cloudflare.com |
| KV namespace（ASSETS_KV） | 55bee065ccad4dda8c1e42f159cfbab7 |
| D1 数据库（DB） | de5c7837-848b-4ab3-8906-25f525737851 |
| Worker 脚本名 | bookkeeping-api |
| 博客源码仓库 | github.com/AndruGuo/AndruBlog（分支 master） |
| GH Pages 仓库 | github.com/AndruGuo/andruguo.github.io（构建产物母版） |
| Passport 源码仓库 | github.com/AndruGuo/PassportDevice |

## 二、架构

- **一个 Worker 服务全家**：andru.work/www → KV `blog/*`；app.andru.work → Passport 静态页 + 记账 PWA + API + OTA（dl/*）
- **双站发布**：GitHub Pages（母版）+ Cloudflare KV（国内加速镜像）
- **KV 增量同步**：仓库内 kv_sync.py（md5 清单式，只传差异，保护每日 1000 写入额度）
- **KV 免费限额**：读 10 万/写 1000/删 1000/天、存 1GB

## 三、环境重置恢复流程（按序执行）

1. **凭据**：token 存 `~/hermes-secrets/`（home 目录，重置不丢）；CF token 软链到 /tmp/cf_token.txt。GitHub token 过期则请用户去 github.com/settings/tokens 重发（repo 权限、30 天）
2. **Worker 源码**：`GET /accounts/<ACC>/workers/scripts/bookkeeping-api` 导出（multipart 需剥壳，取 Content-Disposition: worker.js 边界内内容）；重部署 metadata 必须 `keep_bindings:["secret_text"]` + 显式 KV/D1 绑定，否则密钥丢失
3. **博客源码**：clone AndruBlog 仓库（github 间歇 GnuTLS -110/timeout → `-c http.version=HTTP/1.1` + 5 次重试）；`npm install`（**searchdb 插件版本是 ^1.5.0，npm 上无 2.0.0**）
4. **构建**：`./node_modules/.bin/hexo generate`，0 ERROR 才继续
5. **发布**：`python3 kv_sync.py`（**发布前必须确认 public/ 非空，否则会按删除逻辑清空 KV**）；GitHub Pages 推送需用户 token
6. **验证**：curl 文章页/图片/robots.txt/atom.xml(应404)/搜索

## 四、踩坑清单

- Worker 读 KV 二进制必须 `getWithMetadata(key, {type:"arrayBuffer"})`，默认 text 会损坏图片
- KV PUT 要带浏览器 UA + 3 次重试；边缘缓存滞后（改完等十几秒或自然过期）
- `hexo generate` 产物目录 public/ 与 KV 的 key 前缀 `blog/` 对应；CNAME、robots.txt 在 source/ 里维护
- RSS 永久移除：不仅删插件，Worker 层对 atom/rss/feed 返回真 404
- 隐私锁死：全站 HTML 不得出现 github href / mailto（正文文字叙述可留）
- NexT 8 已无图片懒加载功能 → 仓库 scripts/lazyimg.js 渲染钩子实现
- 未来日期文章（date 晚于当天）Hexo 默认仍生成，注意排序显示

## 五、待办与约定

- 发布流程定版：generate → git push → 用户验证 → kv_sync 增量
- de5.net 是一年期免费域名，到期 = blog/app 全灭，到期前 1-2 月提醒迁移
- Passport 现役 v0.7.12+28；相关发布等用户点名
- 用户偏好：中文、简洁、先结论后理由、纯手机操作、凭据只收最小权限 token
