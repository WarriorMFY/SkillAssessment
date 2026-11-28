$r = "F:\AgentWorkArea\SkillAssessment\Test\Exam-005-星河追梦后30s素材采集\Test-001"
$ff = "F:\AgentWorkArea\WorkBuddy\TalkFactory\Workspace\deps\ffmpeg\ffmpeg.exe"
Add-Type -AssemblyName System.Drawing

$rows = @(
  @("M01","shenzhou_wave","194.40-195.27","神舟十二发射全过程","CC BY 4.0","1920x1080","7.6","1.2","A-"),
  @("M02","crowd_wave","195.27-196.37","神舟十二发射全过程（欢送近景）","CC BY 4.0","1920x1080","12.0","1.2","A-"),
  @("M03","wang_closeup","196.37-198.10","王浩泽访谈","CC BY 4.0","1920x1080","6.3","1.8","B+"),
  @("M04","wang_side","198.10-199.40","NASA Peggy Whitson SuitUp","PD","1280->1920","14.0","1.4","A-"),
  @("M05","male_interview","199.40-200.14","神舟十二发射全过程（进舱段）","CC BY 4.0","1920x1080","24.0","1.0","B+"),
  @("M06","corridor_line","200.14-201.10","神舟十二发射全过程（室外队列）","CC BY 4.0","1920x1080","17.6","1.1","A-"),
  @("M07","whitesuit_walk","201.10-202.07","CFT Crew Walkout","PD","1280x720","16.2","0.9","B+"),
  @("M08","three_walk","202.07-203.53","Crew-13 Walkout","PD","3840->1920","22.4","1.5","B+"),
  @("M09","wang_group","203.53-204.60","王浩泽访谈（近景）","CC BY 4.0","1920x1080","0.5","1.2","B+"),
  @("M10","crew_wave","204.60-205.13","CFT Crew Walkout","PD","1280x720","15.8","0.7","B+"),
  @("M11","capsule_land","205.13-206.03","Artemis II Parachutes Splashdown","PD","1642x920","1.8","1.0","A-"),
  @("M12","plume","206.03-207.10","神舟十二发射全过程（点火喷焰）","CC BY 4.0","1920x1080","35.6","1.1","B+"),
  @("M13","shenzhou_orbit","207.10-208.44","神舟十二发射全过程","CC BY 4.0","1920x1080","56.6","1.4","A-"),
  @("M14","solarwing_earth","208.44-210.50","NASA GoPro EVA","PD","1280->1920","1925.0","2.1","A-"),
  @("M15","canadarm_earth","210.50-211.47","SAGE III Animation","PD","854x480","17.8","1.0","A-"),
  @("M16","cupola_earth","211.47-212.87","Station Tour Cupola","PD","1280x720","55.0","1.5","A-"),
  @("M17","struct_earth","212.87-215.47","NASA GoPro EVA","PD","1280->1920","384.0","2.6","A-"),
  @("M18","flag_room","215.47-216.77","王浩泽访谈（合影段）","CC BY 4.0","1920x1080","34.6","1.2","B-"),
  @("M19","eva_arm","216.77-217.90","SAGE III Animation","PD","854x480","32.3","1.2","A-"),
  @("M20","moon_boot","217.90-219.77","Apollo 16 Rover Traverse","PD","1440x1080","98.0","1.9","B+"),
  @("M21","moon_wide","219.77-224.07","Apollo 16 Rover Traverse","PD","1440x1080","55.0","4.3","A-"),
  @("M22","endcard","-","自制黑卡","自制","1920x1080","0","1.0","B")
)

$csv = @("shot,file,ref_range,source,license,resolution,in_point_s,duration_s,grade")
foreach ($row in $rows) {
  $shot, $name, $range, $source, $lic, $res, $inp, $dur, $grade = $row
  $csv += ('{0},{0}_{1}.mp4,{2},{3},{4},{5},{6},{7},{8}' -f $shot, $name, $range, $source, $lic, $res, $inp, $dur, $grade)
}
$csv | Set-Content "$r\archive_index.csv" -Encoding UTF8
"CSV rows: " + ($csv.Count - 1)

# 归档总览：22 帧拼图
$files = Get-ChildItem "$r\Out\archive" -Filter *.mp4 | Sort-Object Name
$tw = 240; $th = 135; $lab = 15; $cols = 6
$rowsN = [math]::Ceiling($files.Count / $cols)
$bmp = New-Object System.Drawing.Bitmap -ArgumentList ($cols * $tw), ($rowsN * ($th + $lab))
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.Clear([System.Drawing.Color]::FromArgb(8, 10, 14))
$fnt = New-Object System.Drawing.Font -ArgumentList "Arial", 8
for ($i = 0; $i -lt $files.Count; $i++) {
  $f = $files[$i]
  $tmp = "$r\_work\ov_$i.jpg"
  & $ff -y -ss 0.35 -i $f.FullName -frames:v 1 -vf "scale=$tw`:$th" -q:v 5 $tmp -loglevel error 2>$null
  if (Test-Path $tmp) {
    $im = [System.Drawing.Image]::FromFile($tmp)
    $x = ($i % $cols) * $tw; $y = [math]::Floor($i / $cols) * ($th + $lab)
    $g.DrawImage($im, $x, $y + $lab, $tw, $th)
    $g.DrawString($f.BaseName, $fnt, [System.Drawing.Brushes]::Yellow, $x + 2, $y + 1)
    $im.Dispose(); Remove-Item $tmp -Force
  }
}
$bmp.Save("$r\归档总览.jpg", [System.Drawing.Imaging.ImageFormat]::Jpeg)
$g.Dispose(); $bmp.Dispose()
Copy-Item "$r\_work\compare.jpg" "$r\对照_参考vs归档.jpg" -Force
"OVERVIEW OK " + (Get-Item "$r\归档总览.jpg").Length
