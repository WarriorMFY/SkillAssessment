Add-Type -AssemblyName System.Drawing
$root = "F:\AgentWorkArea\SkillAssessment\Test\Exam-004-星河追梦后20s素材查找与归档\Test-001"
$refDir = Join-Path $root "ref_frames"
$clipDir = Join-Path $root "_work\clipcheck"
$shots = @("S08","S09","S10","S11","S12","S13","S14","S15","S16","S17","S18","S19","S20","S21","S22","S23","S24")
$cw = 320; $ch = 200; $lab = 22
$rows = $shots.Count
$bmp = New-Object System.Drawing.Bitmap ($cw*2), ($rows*($ch+$lab))
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.Clear([System.Drawing.Color]::FromArgb(10,10,12))
$font = New-Object System.Drawing.Font("Consolas", 11)
$brush = [System.Drawing.Brushes]::White
$yellow = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(255,210,110))
$i = 0
foreach ($s in $shots) {
  $y = $i * ($ch + $lab)
  $rf = Join-Path $refDir "$s.jpg"
  if (Test-Path $rf) {
    $im = [System.Drawing.Image]::FromFile($rf)
    $g.DrawImage($im, 0, $y, $cw, $ch); $im.Dispose()
  }
  $cf = Join-Path $clipDir "$s.jpg"
  if (Test-Path $cf) {
    $im = [System.Drawing.Image]::FromFile($cf)
    $g.DrawImage($im, $cw, $y, $cw, $ch); $im.Dispose()
  } else {
    $g.DrawString("NO CLIP (gap)", $font, $yellow, $cw + 8, $y + 80)
  }
  $g.DrawString("$s  REF | ARCHIVE", $font, $yellow, 6, $y + $ch + 2)
  $i++
}
$out = Join-Path $root "对照_参考vs归档.jpg"
$bmp.Save($out, [System.Drawing.Imaging.ImageFormat]::Jpeg)
$g.Dispose(); $bmp.Dispose()
Write-Host "WROTE $out"
