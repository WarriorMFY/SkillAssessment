# Exam-005 素材下载：按标题前缀匹配 Commons JSON 并 curl 下载
$r = "F:\AgentWorkArea\SkillAssessment\Test\Exam-005-星河追梦后30s素材采集\Test-001"
$c = "C:\Windows\System32\curl.exe"
$src = "$r\_work\src"

$wanted = @(
  @("crew_walkout",  "CFT Crew Walkout", "S01_crew_walkout.webm"),
  @("crew_walkout",  "SpaceX Crew-13 High Speed Footage Walkout", "S02_crew13_walkout.webm"),
  @("shenzhou",      "王浩泽：成为航天员我是幸运的", "S03_wanghaoze_interview.webm"),
  @("shenzhou",      "直击中国神舟十二号载人飞船发射全过程", "S07_shenzhou12_launch.webm"),
  @("shenzhou",      "神舟十二号返回舱成功着陆", "S12_shenzhou12_landing.webm"),
  @("shenzhou",      "神舟十二号飞船就位", "S09_shenzhou12_ready.webm"),
  @("capsule_recovery", "OSIRIS-REx Sample Landing and Recovery in Utah", "S13_osiris_landing.webm"),
  @("iss_cupola",    "ISS Fly-Through to Cupola", "S17_cupola_flythrough.webm"),
  @("iss_solar",     "5 Ways NASA Uses Solar Power", "S15_solar_power.webm"),
  @("canadarm",      "Animation of SAGE III Installation", "S16_canadarm_sage.webm"),
  @("canadarm",      "StationLIFE - Robotics", "S20_stationlife_robotics.webm"),
  @("eva_earth",     "NASA GoPro Spacewalk with Terry Virts", "S18_gopro_eva.webm"),
  @("soyuz_landing", "Soyuz TMA-20 landing", "S14_soyuz_tma20.webm"),
  @("iss_cupola",    "Station Tour- Cupola and Leonardo", "S17b_cupola_tour.webm")
)

$urls = @{}
Get-ChildItem "$r\_work\q\*.json" | Where-Object { $_.Length -gt 100 } | ForEach-Object {
  $key = $_.BaseName
  $d = Get-Content $_.FullName -Raw | ConvertFrom-Json
  if ($d.query.pages) {
    foreach ($p in $d.query.pages.PSObject.Properties) {
      $ii = $p.Value.imageinfo[0]
      if ($ii) { $urls[$p.Value.title] = $ii.url }
    }
  }
}

foreach ($w in $wanted) {
  $key, $prefix, $name = $w
  $title = ($urls.Keys | Where-Object { $_ -like "*$prefix*" } | Select-Object -First 1)
  if (-not $title) { "[MISS] $prefix"; continue }
  $url = $urls[$title]
  $dst = Join-Path $src $name
  & $c -s -L -m 180 -A "Mozilla/5.0 exam005" $url -o $dst
  if (Test-Path $dst) {
    $mb = [math]::Round((Get-Item $dst).Length / 1MB, 1)
    "[OK] $name  ${mb}MB  <- $title"
  } else { "[FAIL] $name" }
}
"DOWNLOAD-DONE"
