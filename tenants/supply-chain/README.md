# 仓配分销租户（appliance 整机包）

add-supply-chain-vertical 任务 8.4：仓配分销模板资产进整机包（appliance 适配件腿）。

## 组件（6 个 packable）

| 组件 | 内容 | 来源（fd-erp-vertical-templates/templates/supply-chain/） |
|---|---|---|
| sc-fleet-templates-warehousing | 仓配分销舰队模板（巡检/核对/拍板三岗，错峰 06:10/06:40/07:20，账实差异清单驱动） | warehousing-fleet/template.json |
| sc-erp-connector-pack | 连接器绑定契约 pack（金蝶/WMS/支付/供应商门户/承运商门户；只读+留痕面） | connector-pack/pack.json |
| sc-erp-account-mapping-pack | 科目映射 pack（呈现层对齐内核通用科目，替换映射不改账） | account-mapping/pack.json |
| sc-erp-report-preset | 报表 preset（四组报表 + 指标口径单一出处 + 阈值预警派处置） | report-preset/preset.json |
| sc-erp-pricing-rules-pack | 取价规则 pack（客户价/活动价/券三层，带生效期与 rate_source 出处；种子演示口径） | pricing-rules/pack.json |
| sc-erp-pagesets-pack | 页面集 pack（UE 订货台/SE 业务员台/SP 供应商台/CP 承运商台四端页面契约） | pagesets/pack.json |

本租户 bundle 不含模板仓的 manifest.json（模板元数据，与 crossborder/restaurant-chain 先例同口径：模板仓元数据不入整机包）。

## 依赖（先装后用，不入本租户 bundle）

- **账本内核（erp 租户组件）先于本租户安装**：fd-erp-ledger-mcp 镜像 sha-03a70ff 或更新（产线 NodePort 31910；工具面 32 个 = 拟稿 4 + 账本 2 + 对账 2 + 计费 9 + 信用 4 + 事件 4 + 数量 2 + 过账 5）。模板层零直连库表，一切账务经内核工具面（agent 拟稿走 proposal → confirm 确认门；外部事实走导入车道）。
- 连接器 provider（归萬星连接器，open-connector-mt 独立 openspec 根）接通状态，如实口径：
  - **金蝶云星空：目录 provider 已有**（接通验证归 change 任务 3.1）。
  - **支付渠道（微信支付/支付宝/银联）：须新增**——模板资产标注「目录 provider 评估中（可用即复用）」，当前无可用目录 provider，按须新增挂账。
  - **客户 WMS：须新增**——无目录 provider，按连接器 SDK 新增（open-connector-mt 立项）。
  - 供应商/承运商门户：页面集契约已声明，连接器推送通道随首单客户接通。
- 页面集实施归壹座底座（paas 独立 openspec 根）：本包只声明四端页面契约（pagesets pack.json）；逐端页面 manifest 与 API 契约明细（templates/supply-chain/pagesets/<端>/manifest.json + api-contract.md）留在模板仓，页面实施时消费。

## 装后注入（不入包，BYOK 纪律）

- `ERP_BYOK_KINGDEE_*`：金蝶云星空授权
- `ERP_BYOK_WMS_*`：客户 WMS 授权（逐 WMS 品牌）
- `ERP_BYOK_PAY_*`：支付渠道商户侧凭据
- `ERP_BYOK_SUPPLIER_PORTAL_*` / `ERP_BYOK_CARRIER_*`：门户对接授权

## 三档对应

- 试用/演示档：模板六件（舰队 + 五 pack）+ 种子取价规则 + synthetic WMS 快照可跑通日终账实对账演示（无需真实凭据；未接通 provider 如实 NOT_WIRED）。
- 生产共享档：装后注入 BYOK 凭据即接入金蝶/支付/WMS。
- 私有化档：整机包随 erp 租户（内核 + 科目种子 + fx 基线）一并交付。

## VERIFY 判据

1. `python3 -m appliance_packer build tenants/supply-chain --out <dir>` 退出码 0，打印 `BUILT appliance-supply-chain-v1.0.0  components=6`。
2. `python3 -m appliance_packer verify <dir>` 打印 `VERIFY PASS`：manifest 全字段 + 逐组件 sha256/bytes 一致 + packable_guard violations 为空 + tar sidecar 一致。
3. 客户中性：组件与文案无锚点客户名。
