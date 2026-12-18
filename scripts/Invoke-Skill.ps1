<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-accounting-tt133-sme-setup.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-accounting-tt133-sme-setup'
)

$ErrorActionPreference = 'Stop'
$SkillId = '047'
$SkillSlug = 'tax-accounting-tt133-sme-setup'
$RepoUrl = 'https://github.com/vbc-official/tax-accounting-tt133-sme-setup.git'

$RequiredInputs = @(
    @{ Field = 'Ngành nghề & quy mô DN'; Detail = 'Lĩnh vực (nông lâm ngư nghiệp/công nghiệp/xây dựng hay thương mại/dịch vụ), số lao động BHXH, doanh thu và nguồn vốn.' },
    @{ Field = 'Phương pháp tính giá tồn kho'; Detail = 'Bình quân gia quyền, Nhập trước xuất trước (FIFO) hay Thực tế đích danh; kê khai thường xuyên hay kiểm kê định kỳ.' },
    @{ Field = 'Phương pháp khấu hao TSCĐ'; Detail = 'Đường thẳng, số dư giảm dần có điều chỉnh hay theo số lượng/khối lượng sản phẩm.' },
    @{ Field = 'Mẫu BCTC lựa chọn'; Detail = 'Mẫu B01a-DNNVV (hoặc B01b-DNNVV theo tính thanh khoản giảm dần).' }
)
$Checklist = @(
    'Danh mục hệ thống tài khoản chuẩn Thông tư 133/2016/TT-BTC (chi tiết tiểu khoản 154, 6421, 6422).',
    'Văn bản lựa chọn chế độ kế toán và chính sách kế toán áp dụng tại doanh nghiệp.',
    'Bộ mẫu BCTC chuẩn TT 133 (B01a-DNNVV, B02-DNNVV, B09-DNNVV, F01-DNNVV).',
    'Quy trình khóa sổ và kết chuyển tự động cuối tháng/cuối năm.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết lập hệ thống tài khoản DNNVV theo Thông tư 133/2016/TT-BTC'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
