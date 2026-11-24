## 店面组件（change establish-ai-native-ecommerce-stack 5.2）

bundle v1.1.0 起，本租户额外携带店面的两件：

| 组件 | 内容 | 生成入口 |
|---|---|---|
| `shop-storefront-html` | 店面静态产物（商品橱窗 + 下单表单） | `fd-erp/tools/gen_storefront.py` |
| `shop-tenant-manifest` | 店面租户清单（开张输入） | `fd-erp/tenants/example-shop.json` |

**为什么不单立一个「店面 tenant」**：店面单独不构成可交付产品——它缺 paas、postgres
与账本内核，`appliance_packer surface` 会如实拒掉（「只含服务与资产的包不算产品」）。
店面是这条 ERP 线的**一个呈现面**，不是一个独立交付单元。

装后开张：`python3 fd-erp/tools/open_shop.py <清单>`（校验 → 建 schema → 建数据根
→ 打印部署三件套）。四步验收见 `fd-erp/docs/storefront-runbook.md`。

## 交付栈（bundle v1.2.0）

`compose.yaml` 随包（`content/stack/compose.yaml`）：postgres + kernel + paas 三服务，
dsh 随 paas 镜像。`postgres` / `paas` / `dsh-runtime` 三个 required 项在 bundle 里各有一条
指向它——surface 闸判的是**组件名在不在包里**，只标 `provided_by` 不够。

**2026-11-24 之前这个包算不上可交付产品**：`d27e89d` 的提交信息写「erp 5→7 组件
（+postgres +paas）」，但 `bundle.json` 实际只加了 3 个，那两个从未入包。四个 tenant
当时全部 `SURFACE REFUSED`。现在 erp 是第一个 `SURFACE PASS` 的。

compose 里**不许有公网默认地址**：`LLM_BASE_URL` 的默认值原先是
`https://token.finddatatech.cloud/v1`，被 guard 判红（包内文件含公网硬依赖）。
现留空——断网即 `models:[]`，对话不可用而产品面照常。
