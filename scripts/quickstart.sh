#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="047"
SKILL_SLUG="tax-accounting-tt133-sme-setup"
REPO_URL="https://github.com/vbc-official/tax-accounting-tt133-sme-setup.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Ngành nghề & quy mô DN" "Lĩnh vực (nông lâm ngư nghiệp/công nghiệp/xây dựng hay thương mại/dịch vụ), số lao động BHXH, doanh thu và nguồn vốn."
  printf '  - %s: %s\n' "Phương pháp tính giá tồn kho" "Bình quân gia quyền, Nhập trước xuất trước (FIFO) hay Thực tế đích danh; kê khai thường xuyên hay kiểm kê định kỳ."
  printf '  - %s: %s\n' "Phương pháp khấu hao TSCĐ" "Đường thẳng, số dư giảm dần có điều chỉnh hay theo số lượng/khối lượng sản phẩm."
  printf '  - %s: %s\n' "Mẫu BCTC lựa chọn" "Mẫu B01a-DNNVV (hoặc B01b-DNNVV theo tính thanh khoản giảm dần)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Danh mục hệ thống tài khoản chuẩn Thông tư 133/2016/TT-BTC (chi tiết tiểu khoản 154, 6421, 6422)."
  printf '%s\n' "2. [ ] Văn bản lựa chọn chế độ kế toán và chính sách kế toán áp dụng tại doanh nghiệp."
  printf '%s\n' "3. [ ] Bộ mẫu BCTC chuẩn TT 133 (B01a-DNNVV, B02-DNNVV, B09-DNNVV, F01-DNNVV)."
  printf '%s\n' "4. [ ] Quy trình khóa sổ và kết chuyển tự động cuối tháng/cuối năm."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
