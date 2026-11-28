$r = "F:\AgentWorkArea\SkillAssessment\Test\Exam-005-星河追梦后30s素材采集\Test-001"
$ff = "F:\AgentWorkArea\WorkBuddy\TalkFactory\Workspace\deps\ffmpeg\ffmpeg.exe"
$fp = "F:\AgentWorkArea\WorkBuddy\TalkFactory\Workspace\deps\ffmpeg\ffprobe.exe"
Add-Type -AssemblyName System.Drawing

$sources = Get-ChildItem "$r\_work\src" -File
$sheetDir = "$r\_work\sheets"
New-Item -ItemType Directory -Force -Path $sheetDir | Out-Null

foreach ($s in $sources) {
  $dur = [double](& $fp -v error -show_entries format=duration -of csv=p=0 $s.FullName)
  $ts = @(0.1, 0.3, 0.5, 0.7, 0.9) | ForEach-Object { [math]::Round($dur * $_, 1) }
  $thumbs = @()
  for ($i = 0; $i -lt $ts.Count; $i++) {
    $jpg = "$sheetDir\tmp_{0}_{1}.jpg" -f $s.BaseName, $i
    & $ff -y -ss $ts[$i] -i $s.FullName -frames:v 1 -vf "scale=320:-2" -q:v 4 $jpg -loglevel error 2>$null
    if (Test-Path $jpg) { $thumbs += $jpg }
  }
  if ($thumbs.Count -eq 0) { "$($s.Name): no thumbs"; continue }
  $w = 320; $h = 180; $lab = 16
  $bmp = New-Object System.Drawing.Bitmap -ArgumentList ($thumbs.Count * $w), ($h + $lab)
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.Clear([System.Drawing.Color]::Black)
  $fnt = New-Object System.Drawing.Font -ArgumentList "Arial", 10
  for ($j = 0; $j -lt $thumbs.Count; $j++) {
    $img = [System.Drawing.Image]::FromFile($thumbs[$j])
    $g.DrawImage($img, $j * $w, $lab, $w, $h)
    $g.DrawString(("{0}s" -f $ts[$j]), $fnt, [System.Drawing.Brushes]::Yellow, $j * $w + 2, 1)
    $img.Dispose()
  }
  $outJpg = "$sheetDir\SRC_{0}.jpg" -f $s.BaseName
  $bmp.Save($outJpg, [System.Drawing.Imaging.ImageFormat]::Jpeg)
  $g.Dispose(); $bmp.Dispose()
  foreach ($t in $thumbs) { Remove-Item $t -Force }
  "{0} dur={1}s sheet=OK" -f $s.Name, $dur
}
"THUMBS-DONE"
