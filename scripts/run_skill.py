#!/usr/bin/env python3
"""Python runner and input validator for tax-accounting-tt133-sme-setup."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "047",
  "slug": "tax-accounting-tt133-sme-setup",
  "title": "Thiết lập hệ thống tài khoản DNNVV theo Thông tư 133/2016/TT-BTC",
  "description": "Thiết lập hệ thống tài khoản, sổ sách kế toán, phương pháp tính giá vốn và mẫu biểu Báo cáo tài chính dành cho doanh nghiệp nhỏ và vừa (DNNVV) theo Thông tư 133/2016/TT-BTC (và phân biệt khi nào chuyển sang TT 99/2025).",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Ngành nghề & quy mô DN",
      "detail": "Lĩnh vực (nông lâm ngư nghiệp/công nghiệp/xây dựng hay thương mại/dịch vụ), số lao động BHXH, doanh thu và nguồn vốn."
    },
    {
      "field": "Phương pháp tính giá tồn kho",
      "detail": "Bình quân gia quyền, Nhập trước xuất trước (FIFO) hay Thực tế đích danh; kê khai thường xuyên hay kiểm kê định kỳ."
    },
    {
      "field": "Phương pháp khấu hao TSCĐ",
      "detail": "Đường thẳng, số dư giảm dần có điều chỉnh hay theo số lượng/khối lượng sản phẩm."
    },
    {
      "field": "Mẫu BCTC lựa chọn",
      "detail": "Mẫu B01a-DNNVV (hoặc B01b-DNNVV theo tính thanh khoản giảm dần)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác minh điều kiện áp dụng Thông tư 133/2016/TT-BTC",
      "actions": [
        "Kiểm tra doanh nghiệp đáp ứng tiêu chí DNNVV (hoặc siêu nhỏ nếu chọn TT 132/2018) và không thuộc đối tượng bắt buộc dùng TT 99/2025.",
        "Lưu ý: DNNVV được phép chọn áp dụng TT 99/2025 nếu muốn, nhưng phải thông báo/áp dụng nhất quán trong năm tài chính."
      ]
    },
    {
      "stepTitle": "Thiết lập danh mục tài khoản đặc thù của TT 133",
      "actions": [
        "Sử dụng TK 154 (Chi phí SXKD dở dang) tập hợp trực tiếp chi phí NVL, nhân công, sản xuất chung (TT 133 KHÔNG dùng nhóm tài khoản 621, 622, 623, 627).",
        "Sử dụng TK 642 (Chi phí quản lý kinh doanh) gồm 6421 (Chi phí bán hàng) và 6422 (Chi phí quản lý doanh nghiệp) thay cho tách riêng 641 và 642."
      ]
    },
    {
      "stepTitle": "Thiết lập chính sách hàng tồn kho, công nợ và kết chuyển",
      "actions": [
        "Cài đặt phương pháp tính giá xuất kho (thường là Bình quân gia quyền cuối kỳ) và quy trình theo dõi công nợ TK 131, TK 331 chi tiết theo từng đối tượng.",
        "Thiết lập bút toán kết chuyển cuối kỳ tự động sang TK 911 -> TK 421."
      ]
    },
    {
      "stepTitle": "Cấu hình bộ Báo cáo tài chính theo Thông tư 133",
      "actions": [
        "Thiết lập đủ 4 báo cáo: Tình hình tài chính (B01a-DNNVV), Kết quả hoạt động kinh doanh (B02-DNNVV), Lưu chuyển tiền tệ (B03-DNNVV - khuyến khích lập) và Thuyết minh BCTC (B09-DNNVV).",
        "Kiểm tra Bảng cân đối tài khoản (F01-DNNVV) nộp kèm hồ sơ BCTC."
      ]
    },
    {
      "stepTitle": "Thiết lập hệ thống sổ kế toán và lưu trữ chứng từ",
      "actions": [
        "Chọn hình thức ghi sổ (Nhật ký chung hoặc Chứng từ ghi sổ) và thiết lập đánh số chứng từ tự động theo tháng/năm.",
        "Kiểm tra định kỳ tính khớp nối giữa sổ chi tiết và sổ cái cuối mỗi tháng."
      ]
    }
  ],
  "rules": [
    "Giá thành sản xuất (TT 133) = Dở dang đầu kỳ (TK 154) + Chi phí phát sinh trong kỳ (Nợ TK 154) - Dở dang cuối kỳ (TK 154).",
    "Lợi nhuận kế toán trước thuế = Doanh thu thuần (511) + Doanh thu tài chính (515) + Thu nhập khác (711) - Giá vốn (632) - Chi phí tài chính (635) - Chi phí QLKD (642) - Chi phí khác (811).",
    "TK 6421 = Chi phí bán hàng; TK 6422 = Chi phí quản lý doanh nghiệp."
  ],
  "pitfalls": [
    "Cài đặt nhầm phần mềm theo TT 200/TT 99 (dùng TK 641, 621, 622, 627) nhưng trên Thuyết minh BCTC lại khai báo áp dụng Thông tư 133/2016/TT-BTC.",
    "Quên nộp Bảng cân đối tài khoản (Mẫu F01-DNNVV) kèm theo bộ BCTC khi nộp qua hệ thống thuế điện tử.",
    "Không theo dõi chi tiết TK 154 theo từng công trình, đơn hàng hoặc mã sản phẩm dẫn đến không tính được giá thành hợp lệ khi giải trình thuế."
  ],
  "checklist": [
    "Danh mục hệ thống tài khoản chuẩn Thông tư 133/2016/TT-BTC (chi tiết tiểu khoản 154, 6421, 6422).",
    "Văn bản lựa chọn chế độ kế toán và chính sách kế toán áp dụng tại doanh nghiệp.",
    "Bộ mẫu BCTC chuẩn TT 133 (B01a-DNNVV, B02-DNNVV, B09-DNNVV, F01-DNNVV).",
    "Quy trình khóa sổ và kết chuyển tự động cuối tháng/cuối năm."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
