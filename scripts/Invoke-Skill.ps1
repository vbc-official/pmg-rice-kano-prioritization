<#
.SYNOPSIS
PowerShell runner for standalone skill repository pmg-rice-kano-prioritization.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pmg-rice-kano-prioritization'
)

$ErrorActionPreference = 'Stop'
$SkillId = '253'
$SkillSlug = 'pmg-rice-kano-prioritization'
$RepoUrl = 'https://github.com/vbc-official/pmg-rice-kano-prioritization.git'

$RequiredInputs = @(
    @{ Field = 'Candidate Initiatives List'; Detail = 'Short descriptions of 5 to 30 proposed features, improvements, or bets to be compared.' },
    @{ Field = 'Reach Baseline & Time Window'; Detail = 'Estimated number of affected users or accounts within a fixed period (e.g., per quarter).' },
    @{ Field = 'Evidence & Confidence Basis'; Detail = 'Supporting data per item (analytics, interviews, prototypes) to assign 100%, 80%, or 50% confidence.' },
    @{ Field = 'T-Shirt or Person-Month Effort'; Detail = 'Rough engineering, design, and QA effort estimates in person-weeks or person-months.' }
)
$Checklist = @(
    'Prioritized RICE + Kano scoring table with formulas, evidence notes, and ranked order.',
    'Portfolio balance summary showing allocation across Must-Be, Performance, and Attractive bets.',
    'Discovery spike list for high-Impact, low-Confidence (<= 50%) candidates.',
    'Stakeholder decision summary explaining top-selected and top-deferred initiatives.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Feature Prioritization with RICE Scoring and Kano Model Classification'
            Category = 'Product Management & Agile'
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
