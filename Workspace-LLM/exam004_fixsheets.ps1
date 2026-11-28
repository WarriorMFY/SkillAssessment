$ff = "F:\AgentWorkArea\WorkBuddy\TalkFactory\Workspace\deps\ffmpeg\ffmpeg.exe"
$w = "F:\AgentWorkArea\SkillAssessment\Test\Exam-004-星河追梦后20s素材查找与归档\Test-001\_work"
$jobs = @(
  @("fix_S12", "src\S12_women_goddard.webm", "fps=1/8", "4x4"),
  @("fix_S15", "src\S15_interview_m.webm", "fps=1/20", "4x5"),
  @("fix_S21", "src\S21_cleanroom.webm", "fps=1/10", "4x4"),
  @("fix_S20", "src\S19_parachutes_home.webm", "fps=1/10", "4x5"),
  @("fix_S24", "src\S24_apollo4_1967.webm", "fps=1/8", "4x4"),
  @("fix_S08", "src\S08_orbit.webm", "fps=1/2", "4x4"),
  @("fix_S09", "src\S09_night.webm", "fps=1/1", "4x4"),
  @("fix_S11", "src\S08b_earth_solar.webm", "fps=1/1", "4x3")
)
foreach ($j in $jobs) {
  $tag, $rel, $fps, $tile = $j
  $in = Join-Path $w $rel
  $out = Join-Path $w ("sheets\{0}.jpg" -f $tag)
  # limit long sources to first 180s
  $lim = if ($rel -match "S15|S21|S24|S19") { @("-t","180") } else { @() }
  & $ff -y @lim -i $in -vf "$fps,scale=300:-1,drawtext=text='%{pts\\:hms}':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=$tile" -frames:v 1 $out -loglevel error
  Write-Host "$tag done"
}
