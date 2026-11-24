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
