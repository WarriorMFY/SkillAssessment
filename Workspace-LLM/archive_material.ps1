# Exam-001~006 素材按关键词归档到 Material/（Exam-007 不动）
$root = "F:\AgentWorkArea\SkillAssessment"
$t = "$root\Test"
$m = "$root\Material"
$r4 = (Get-ChildItem $t -Directory -Filter "Exam-004*").FullName
$r5 = (Get-ChildItem $t -Directory -Filter "Exam-005*").FullName
$r6 = (Get-ChildItem $t -Directory -Filter "Exam-006*").FullName
$s4 = "$r4\Test-001\_work\src"
$s5 = "$r5\Test-001\_work\src"
$s6 = "$r6\Test-001\_work"

$plan = @(
  # --- 01 发射与火箭 ---
  @("01_发射与火箭","EX05",$s5,"S07_shenzhou12_launch.webm"),
  @("01_发射与火箭","EX05",$s5,"S09_shenzhou12_ready.webm"),
  @("01_发射与火箭","EX06",$s6,"artemis4k.webm"),
  # --- 02 人物与乘组 ---
  @("02_人物与乘组","EX04",$s4,"S12_women_goddard.webm"),
  @("02_人物与乘组","EX04",$s4,"S15_interview_m.webm"),
  @("02_人物与乘组","EX04",$s4,"S17_interview_m2.webm"),
  @("02_人物与乘组","EX04",$s4,"S17_janez_interview.webm"),
  @("02_人物与乘组","EX05",$s5,"S01_crew_walkout.webm"),
  @("02_人物与乘组","EX05",$s5,"S02_crew13_walkout.webm"),
  @("02_人物与乘组","EX05",$s5,"S03_wanghaoze_interview.webm"),
  @("02_人物与乘组","EX05",$s5,"S04b_whitson_suitup.webm"),
  @("02_人物与乘组","EX05",$s5,"S23_wang_space.webm"),
  # --- 03 空间站与在轨 ---
  @("03_空间站与在轨","EX04",$s4,"S08b_earth_solar.webm"),
  @("03_空间站与在轨","EX04",$s4,"S16_eva.webm"),
  @("03_空间站与在轨","EX04",$s4,"S16b_russian_spacewalk.webm"),
  @("03_空间站与在轨","EX05",$s5,"S15_solar_power.webm"),
  @("03_空间站与在轨","EX05",$s5,"S17_cupola_flythrough.webm"),
  @("03_空间站与在轨","EX05",$s5,"S17b_cupola_tour.webm"),
  @("03_空间站与在轨","EX05",$s5,"S18_gopro_eva.webm"),
  @("03_空间站与在轨","EX05",$s5,"S20_stationlife_robotics.webm"),
  @("03_空间站与在轨","EX06",$s6,"eva1080.webm"),
  # --- 04 返回与回收 ---
  @("04_返回与回收","EX04",$s4,"S18_parachute_drop.webm"),
  @("04_返回与回收","EX04",$s4,"S19_parachutes_home.webm"),
  @("04_返回与回收","EX05",$s5,"S11_artemis_chutes.webm"),
  @("04_返回与回收","EX05",$s5,"S12_shenzhou12_landing.webm"),
  @("04_返回与回收","EX05",$s5,"S13_osiris_landing.webm"),
  @("04_返回与回收","EX05",$s5,"S14_soyuz_tma20.webm"),
  # --- 05 月面与深空 ---
  @("05_月面与深空","EX04",$s4,"S10_milkyway.webm"),
  @("05_月面与深空","EX04",$s4,"S10b_milkyway_zoom.webm"),
  @("05_月面与深空","EX04",$s4,"S10c_neowise.webm"),
  @("05_月面与深空","EX04",$s4,"S10d_milkyway_oasis.webm"),
  @("05_月面与深空","EX04",$s4,"S24_apollo4_1967.webm"),
  @("05_月面与深空","EX04",$s4,"S24b_apollo4_separation.webm"),
  @("05_月面与深空","EX05",$s5,"apollo11_montage.mp4"),
  @("05_月面与深空","EX05",$s5,"S20_apollo16_rover.webm"),
  @("05_月面与深空","EX05",$s5,"S21_apollo11_eva.webm"),
  @("05_月面与深空","EX06",$s6,"mwtl.webm"),
  @("05_月面与深空","EX06",$s6,"mwzoom.webm"),
  # --- 06 地球与夜景 ---
  @("06_地球与夜景","EX04",$s4,"S08_orbit.webm"),
  @("06_地球与夜景","EX04",$s4,"S09_night.webm"),
  # --- 07 总装与洁净室 ---
  @("07_总装与洁净室","EX04",$s4,"S13_landsat_encap.webm"),
  @("07_总装与洁净室","EX04",$s4,"S13b_roman_encap.webm"),
  @("07_总装与洁净室","EX04",$s4,"S14_sentinel_array.webm"),
  @("07_总装与洁净室","EX04",$s4,"S14b_artemis_vab.webm"),
  @("07_总装与洁净室","EX04",$s4,"S21_cleanroom.webm"),
  # --- 08 CG 与动画 ---
  @("08_CG与动画","EX05",$s5,"S16_canadarm_sage.webm"),
  # --- 09 参考片与混剪 ---
  @("09_参考片与混剪","EX04","$r4\Test-001\_work","ref_10_30.mp4"),
  @("09_参考片与混剪","EX05","$r5\Test-001\_work","ref_194_224.mp4"),
  @("09_参考片与混剪","EX05","$r5\Test-001\_work","ref_195_225.mp4")
)

$ok = 0; $fail = @(); $log = @()
foreach ($p in $plan) {
  $cat, $pre, $srcDir, $name = $p
  $src = Join-Path $srcDir $name
  $dstDir = Join-Path $m $cat
  New-Item -ItemType Directory -Force -Path $dstDir | Out-Null
  $dst = Join-Path $dstDir "$($pre)_$name"
  if (-not (Test-Path $src)) { $fail += "MISSING $src"; continue }
  if (Test-Path $dst) { Remove-Item $dst -Force }
  Copy-Item $src $dst
  if ((Get-Item $dst).Length -eq (Get-Item $src).Length) { $ok++; $log += "$cat,$($pre)_$name,$($pre),$([math]::Round((Get-Item $src).Length/1MB,1))" } else { $fail += "SIZE MISMATCH $name" }
}
"COPIED: $ok / $($plan.Count)"
if ($fail.Count) { "FAIL:"; $fail } else { "ALL OK" }
$log | Set-Content "$m\_copy_log.csv" -Encoding UTF8
