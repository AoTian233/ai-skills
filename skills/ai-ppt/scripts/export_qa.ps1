<#
.SYNOPSIS
Export every slide of a .pptx to PNG through Office COM, for visual QA.

.EXAMPLE
pwsh -File export_qa.ps1 -Path C:\abs\deck.pptx -OutDir C:\abs\qa

Tries PowerPoint.Application first, then WPS (KWPP.Application). Opens read-only
without a window, exports page_01.png ... page_NN.png, closes the presentation and
only quits the COM app when it owns no other open presentation.
#>
param(
  [Parameter(Mandatory = $true)][string]$Path,
  [Parameter(Mandatory = $true)][string]$OutDir,
  [int]$Width = 1280,
  [int]$Height = 720
)
$ErrorActionPreference = 'Stop'
if (-not (Test-Path -LiteralPath $Path)) { throw "not found: $Path" }
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

$app = $null
foreach ($progid in @('PowerPoint.Application', 'KWPP.Application')) {
  try { $app = New-Object -ComObject $progid; break } catch { }
}
if (-not $app) { throw 'Neither PowerPoint nor WPS Presentation COM is available' }

$pres = $null
try {
  $pres = $app.Presentations.Open($Path, $true, $false, $false)
  $i = 1
  foreach ($sl in $pres.Slides) {
    $sl.Export((Join-Path $OutDir ("page_{0:D2}.png" -f $i)), 'PNG', $Width, $Height)
    $i++
  }
  Write-Output ("EXPORTED {0} -> {1}" -f ($i - 1), $OutDir)
}
finally {
  if ($pres) { try { $pres.Close() } catch { } }
  try { if ($app.Presentations.Count -eq 0) { $app.Quit() } } catch { }
}