$r = "F:\AgentWorkArea\SkillAssessment\Test\Exam-005-星河追梦后30s素材采集\Test-001"
$ff = "F:\AgentWorkArea\WorkBuddy\TalkFactory\Workspace\deps\ffmpeg\ffmpeg.exe"
Add-Type -AssemblyName System.Drawing

$pairs = @(
  @("M01_shenzhou_wave", "t00"), @("M02_crowd_wave", "t01"), @("M03_wang_closeup", "t02"),
  @("M04_wang_side", "t03"), @("M05_male_interview", "t04"), @("M06_corridor_line", "t06"),
  @("M07_whitesuit_walk", "t07"), @("M08_three_walk", "t08"), @("M09_wang_group", "t09"),
  @("M10_crew_wave", "t10"), @("M11_capsule_land", "t11"), @("M12_plume", "t12"),
  @("M13_shenzhou_orbit", "t13"), @("M14_solarwing_earth", "t14"), @("M15_canadarm_earth", "t15"),
  @("M16_cupola_earth", "t16"), @("M17_struct_earth", "t17"), @("M18_flag_placeholder", "t18"),
  @("M19_eva_arm", "t19"), @("M20_moon_boot", "t20"), @("M21_moon_wide", "t21")
)

$tw = 300; $th = 169; $lab = 16
$bmp = New-Object System.Drawing.Bitmap -ArgumentList ($tw * 2), ($pairs.Count * ($th + $lab))
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.Clear([System.Drawing.Color]::FromArgb(10, 12, 16))
$fnt = New-Object System.Drawing.Font -ArgumentList "Arial", 9

for ($i = 0; $i -lt $pairs.Count; $i++) {
  $name, $refTag = $pairs[$i]
  $y = $i * ($th + $lab)
  $refPath = "$r\ref_frames\$refTag.jpg"
  if (Test-Path $refPath) {
    $ri = [System.Drawing.Image]::FromFile($refPath)
    $g.DrawImage($ri, 0, $y + 1, $tw, $th)
    $ri.Dispose()
  }
  $arcPath = "$r\Out\archive\$name.mp4"
  if (Test-Path $arcPath) {
    $dur = [double](& $ff -i $arcPath 2>&1 | Select-String "Duration: (\d+):(\d+):([\d.]+)" | ForEach-Object { $m = $_.Matches[0]; [double]$m.Groups[1].Value * 3600 + [double]$m.Groups[2].Value * 60 + [double]$m.Groups[3].Value })
    $mid = [math]::Round($dur * 0.5, 2)
    $tmp = "$r\_work\arcframe_$i.jpg"
    & $ff -y -ss $mid -i $arcPath -frames:v 1 -vf "scale=$tw`:$th" -q:v 4 $tmp -loglevel error 2>$null
    if (Test-Path $tmp) {
      $ai = [System.Drawing.Image]::FromFile($tmp)
      $g.DrawImage($ai, $tw, $y + 1, $tw, $th)
      $ai.Dispose()
      Remove-Item $tmp -Force
    }
  }
  $g.DrawString(("$name  |  ref=$refTag"), $fnt, [System.Drawing.Brushes]::Yellow, 2, $y + 2)
  $g.DrawString("REF", $fnt, [System.Drawing.Brushes]::Cyan, 2, $y + $th - 4)
  $g.DrawString("ARCHIVE", $fnt, [System.Drawing.Brushes]::Orange, $tw + 2, $y + $th - 4)
}
$bmp.Save("$r\_work\compare.jpg", [System.Drawing.Imaging.ImageFormat]::Jpeg)
$g.Dispose(); $bmp.Dispose()
"COMPARE OK " + (Get-Item "$r\_work\compare.jpg").Length
