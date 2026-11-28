$r = "F:\AgentWorkArea\SkillAssessment\Test\Exam-005-星河追梦后30s素材采集\Test-001"
$ff = "F:\AgentWorkArea\WorkBuddy\TalkFactory\Workspace\deps\ffmpeg\ffmpeg.exe"
$src = "$r\_work\src"
$arc = "$r\archive"
$e2 = "F:\AgentWorkArea\SkillAssessment\Test\Exam-002-星河追梦前10s素材查找需求单\Test-001\archive\S1\Apollo 15 Never Been on a Ride like this Before.mp4"
$e4 = "F:\AgentWorkArea\SkillAssessment\Test\Exam-004-星河追梦后20s素材查找与归档\Test-001\_work\src\S24b_apollo4_separation.webm"

$clips = @(
  @("M01_shenzhou_wave",      "$src\S07_shenzhou12_launch.webm", 7.6,  1.2, "1080"),
  @("M02_crowd_wave",         "$src\S07_shenzhou12_launch.webm", 8.9,  1.2, "1080"),
  @("M03_wang_closeup",       "$src\S03_wanghaoze_interview.webm", 6.3, 1.8, "1080"),
  @("M04_wang_side",          "$src\S03_wanghaoze_interview.webm", 20.1, 1.4, "1080"),
  @("M05_male_interview",     "$src\S07_shenzhou12_launch.webm", 72.8, 0.8, "1080"),
  @("M06_corridor_line",      "$src\S02_crew13_walkout.webm", 13.0, 1.1, "1920"),
  @("M07_whitesuit_walk",     "$src\S02_crew13_walkout.webm", 31.6, 1.0, "1920"),
  @("M08_three_walk",         "$src\S02_crew13_walkout.webm", 22.4, 1.5, "1920"),
  @("M09_wang_group",         "$src\S03_wanghaoze_interview.webm", 33.8, 1.2, "1080"),
  @("M10_crew_wave",          "$src\S01_crew_walkout.webm", 15.8, 0.7, "720"),
  @("M11_capsule_land",       "$src\S12_shenzhou12_landing.webm", 4.6, 1.0, "608x1080"),
  @("M12_plume",              "$e4", 8.0, 1.1, "orig"),
  @("M13_shenzhou_orbit",     "$src\S07_shenzhou12_launch.webm", 56.6, 1.4, "1080"),
  @("M14_solarwing_earth",    "$src\S18_gopro_eva.webm", 1925.0, 2.1, "1920"),
  @("M15_canadarm_earth",     "$src\S16_canadarm_sage.webm", 17.8, 1.0, "orig"),
  @("M16_cupola_earth",       "$src\S17b_cupola_tour.webm", 108.3, 1.5, "720"),
  @("M17_struct_earth",       "$src\S18_gopro_eva.webm", 384.0, 2.6, "1920"),
  @("M19_eva_arm",            "$src\S16_canadarm_sage.webm", 32.3, 1.2, "orig"),
  @("M20_moon_boot",          "$e2", 100.0, 1.9, "orig"),
  @("M21_moon_wide",          "$e2", 103.0, 4.3, "orig")
)

foreach ($c in $clips) {
  $name, $in, $ss, $dur, $scale = $c
  $dst = Join-Path $arc ("{0}.mp4" -f $name)
  $vf = @()
  if ($scale -eq "1920") { $vf += "scale=1920:-2" }
  if ($scale -eq "1080") { $vf += "scale=1920:-2" }
  $vf += "scale=trunc(iw/2)*2:trunc(ih/2)*2"
  & $ff -y -ss $ss -i $in -t $dur -vf ($vf -join ",") -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -an $dst -loglevel error 2>$null
  if (Test-Path $dst) {
    $sz = [math]::Round((Get-Item $dst).Length / 1MB, 2)
    "{0}  {1}MB  {2}s" -f $name, $sz, $dur
  } else { "[FAIL] $name" }
}
"CLIP-DONE"
