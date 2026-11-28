$ErrorActionPreference = "Continue"
$ff  = "F:\AgentWorkArea\WorkBuddy\TalkFactory\Workspace\deps\ffmpeg\ffmpeg.exe"
$root = "F:\AgentWorkArea\SkillAssessment\Test\Exam-004-星河追梦后20s素材查找与归档\Test-001"
$src = Join-Path $root "_work\src"
$out = Join-Path $root "archive"
New-Item -ItemType Directory -Force -Path $out | Out-Null
New-Item -ItemType Directory -Force -Path (Join-Path $root "_work\clipcheck") | Out-Null

# shot, source, start, duration, note
$clips = @(
  @("S08", "S08_orbit.webm",             124.0, 2.0, "earth limb + city lights"),
  @("S09", "S09_night.webm",               2.0, 2.0, "night ocean moon glint"),
  @("S10", "S10b_milkyway_zoom.webm",      6.0, 2.0, "milky way zoom"),
  @("S11", "S08b_earth_solar.webm",        8.0, 2.0, "earth solar array timelapse"),
  @("S12", "S12_women_goddard.webm",      30.0, 2.0, "female engineer interview"),
  @("S13", "S13_landsat_encap.webm",      20.0, 2.0, "spacecraft encapsulation"),
  @("S14", "S14_sentinel_array.webm",     30.0, 2.0, "cleanroom solar array"),
  @("S15", "S15_interview_m.webm",        20.0, 2.0, "male expert interview"),
  @("S16", "S16b_russian_spacewalk.webm", 66.0, 2.5, "EVA close with Earth"),
  @("S17", "S17_janez_interview.webm",    40.0, 2.0, "male expert interview B"),
  @("S18", "S18_parachute_drop.webm",      8.0, 2.0, "capsule drop test"),
  @("S19", "S19_parachutes_home.webm",    20.0, 2.0, "parachute inflation"),
  @("S20", "S19_parachutes_home.webm",    60.0, 2.0, "white canopy over clouds"),
  @("S21", "S21_cleanroom.webm",          10.0, 2.0, "vertical spacecraft in bay"),
  @("S22", "S13_landsat_encap.webm",      50.0, 2.0, "encapsulation low angle"),
  @("S24", "S24_apollo4_1967.webm",       24.0, 3.0, "historic pad at dusk")
)

$log = New-Object System.Collections.Generic.List[string]
foreach ($c in $clips) {
  $sid, $file, $ss, $dur, $note = $c
  $in  = Join-Path $src $file
  $dst = Join-Path $out ("{0}_{1}" -f $sid, ($file -replace '\.webm$','.mp4'))
  if (Test-Path -LiteralPath $dst) { Remove-Item -LiteralPath $dst -Force }
  & $ff -y -ss $ss -i $in -t $dur -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -an $dst -loglevel error
  if (Test-Path -LiteralPath $dst) {
    $sz = [math]::Round((Get-Item -LiteralPath $dst).Length/1MB, 1)
    $log.Add("OK`t$sid`t$file`t$ss`t$dur`t${sz}MB")
    # preview frame at 40% of clip
    $pf = Join-Path $root ("_work\clipcheck\{0}.jpg" -f $sid)
    & $ff -y -ss ([double]$ss + [double]$dur * 0.4) -i $in -frames:v 1 -vf "scale=360:-2" $pf -loglevel error
  } else {
    $log.Add("FAIL`t$sid`t$file")
  }
}
$log | Set-Content -LiteralPath (Join-Path $root "_work\clip_log.txt") -Encoding UTF8
$log | ForEach-Object { Write-Host $_ }
