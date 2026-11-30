# 餐饮连锁租户（appliance 整机包）

add-erp-vertical-templates 任务 4.2：餐饮连锁对账模板资产进整机包。

## 组件

| 组件 | 内容 | 来源 |
|---|---|---|
| rest-fleet-templates-dailyclose | 门店日结舰队模板（巡检/核对/拍板三岗，错峰） | fd-erp-vertical-templates/templates/restaurant-chain/dailyclose-fleet |
| rest-erp-connector-pack | POS BYOK 适配器框架 + 收款渠道框架面 pack 清单 | …/restaurant-chain/connector-pack |
| rest-erp-account-mapping-pack | 科目映射 pack（呈现层对齐内核通用科目） | …/restaurant-chain/account-mapping |
| rest-erp-report-preset | 日报三段/佣金核对/分成核对单 preset | …/restaurant-chain/report-preset |

## 装后注入（不入包，BYOK 纪律）

- `ERP_BYOK_POS_<厂商>_<店>`：POS 授权逐店开通（首个厂商由首单客户决定）
- `ERP_BYOK_PAY_<渠道>`：微信支付/支付宝/美团商户侧凭据
- 账本内核（erp 租户组件）先于本租户安装：模板层零直连库表，一切账务经内核 8 工具。

## 三档对应

- 试用/演示档：模板四件套 + synthetic 厂商/渠道可跑通日结演示（无需真实凭据）。
- 生产共享档：装后注入商户凭据即接入。
- 私有化档：整机包随 erp 租户（内核 + 科目种子 + fx 基线）一并交付。
