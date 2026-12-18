#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
