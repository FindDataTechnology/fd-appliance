"""店面组件随 erp 整机包交付（change establish-ai-native-ecommerce-stack 5.2）。

店面**不是**独立 tenant：它单独不构成可交付产品（缺 paas / postgres / 内核），
硬立一个 tenant 会让 surface 闸如实拒掉（「只含服务与资产的包不算产品」）。
所以店面的两件（静态产物 + 租户清单）并入 erp tenant。

本测试守装配关系，不重复测 packer 本身（那是 tests/test_manifest_verify.py 的事）。
"""
from __future__ import annotations

import json
from pathlib import Path

TENANTS = Path(__file__).resolve().parents[1] / "tenants"
ERP = TENANTS / "erp"


def _load(name: str) -> dict:
    return json.loads((ERP / name).read_text(encoding="utf-8"))


def test_storefront_components_registered_and_in_bundle():
    registry = {c["name"]: c for c in _load("components.json")["components"]}
    bundle = {c["name"]: c for c in _load("bundle.json")["components"]}
    for name in ("shop-storefront-html", "shop-tenant-manifest"):
        assert name in registry, f"{name} 未登记"
        assert name in bundle, f"{name} 未入 bundle（登记 ≠ 随包）"
        assert registry[name]["class"] == "packable"


def test_storefront_sources_declared_with_tier():
    tiers = {s["source"] for s in _load("sources-tiers.json")["sources"]}
    for src in ("storefront-static", "tenant-manifest"):
        assert src in tiers, f"{src} 未声明档位——未声明档位的源不许出包"


def test_shop_components_have_provenance():
    """出处三件套是断网验收与同源核对的锚点，缺一条就无法核对。

    只断言店面组件：`erp-ledger-kernel` 这件事先于本次改动就不带 provenance
    （kind=service，文件是 README），那属于 erp tenant 的既有缺口，不在本 change 范围。
    """
    for c in _load("bundle.json")["components"]:
        if not c["name"].startswith("shop-"):
            continue
        prov = c.get("provenance") or {}
        for field in ("source", "stable_id", "as_of"):
            assert str(prov.get(field) or "").strip(), f"{c['name']} 缺 provenance.{field}"


def test_shop_files_exist_where_registered():
    for c in _load("bundle.json")["components"]:
        if c["name"].startswith("shop-"):
            assert (ERP / c["path"]).is_file(), f"{c['name']} 的文件不在：{c['path']}"


def test_storefront_page_carries_no_order_or_buyer_data():
    """随包产物会跟着交付出厂，绝不能含任何具体订单号/手机号。"""
    html = (ERP / "content" / "storefront" / "index.html").read_text(encoding="utf-8")
    for forbidden in ("SO-", "PMT-", "13800000000", "bank-ref"):
        assert forbidden not in html, forbidden


def test_tenant_manifest_has_no_credentials():
    """清单随包出厂：结算凭据按 BYOK 由商家自持，清单里不能有任何凭据字段。"""
    body = json.loads((ERP / "content" / "storefront" / "tenant-manifest.json")
                      .read_text(encoding="utf-8"))
    blob = json.dumps(body, ensure_ascii=False).lower()
    for forbidden in ("password", "secret", "token", "api_key", "apikey", "client_secret"):
        assert forbidden not in blob, forbidden


def test_compose_has_no_public_default_endpoint():
    """交付栈随包出厂：compose 里不许有公网默认地址。

    2026-11-24 实测：`LLM_BASE_URL: ${LLM_BASE_URL:-https://token.finddatatech.cloud/v1}`
    被 guard 判红（包内文件含公网硬依赖）。默认值留空才对——断网即 models:[]，
    对话不可用而产品面照常；客户要对话就自己配内网网关或 BYOK。
    """
    import re
    compose = (ERP / "content" / "stack" / "compose.yaml").read_text(encoding="utf-8")
    hits = [m.group(0) for m in re.finditer(
        r"https?://[a-zA-Z0-9.-]+\.(?:com|cloud|io|org|net)\b", compose)
        if "example.com" not in m.group(0)]
    assert hits == [], f"compose 含公网默认地址：{hits}"


def test_delivery_stack_registers_the_three_required_services():
    """postgres / paas / dsh-runtime 必须在注册表与 bundle 里都能点到。"""
    registry = {c["name"] for c in _load("components.json")["components"]}
    bundle = {c["name"] for c in _load("bundle.json")["components"]}
    for name in ("postgres", "paas", "dsh-runtime"):
        assert name in registry, f"{name} 未在注册表"
        assert name in bundle, f"{name} 未入 bundle"
