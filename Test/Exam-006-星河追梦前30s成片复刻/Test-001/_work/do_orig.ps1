$ErrorActionPreference = "Continue"
$w = "f:\AgentWorkArea\SkillAssessment\Test\Exam-006-星河追梦前30s成片复刻\Test-001\_work"
$ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
$c = "C:\Windows\System32\curl.exe"

# 1) ffmpeg via pip mirror
$ff = (& python -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())" 2>$null)
if (-not $ff -or -not (Test-Path $ff)) {
  & python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple --no-cache-dir -q "imageio-ffmpeg==0.4.9" 2>&1 | Select-Object -Last 2
  $ff = (& python -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())" 2>$null)
}
Write-Host "FFMPEG=$ff"

# 2) Bilibili playurl via curl
& $c -s -m 20 -A $ua -e "https://www.bilibili.com" "https://api.bilibili.com/x/web-interface/view?bvid=BV18NF9zUEq3" -o "$w\view.json"
$vj = Get-Content "$w\view.json" -Raw -Encoding UTF8 | ConvertFrom-Json
if ($vj.code -ne 0) { Write-Host "VIEW_FAIL $($vj.code) $($vj.message)"; exit 1 }
$cid = $vj.data.pages[0].cid
Write-Host "CID=$cid DUR=$($vj.data.pages[0].duration)"

& $c -s -m 20 -A $ua -e "https://www.bilibili.com" "https://api.bilibili.com/x/player/playurl?bvid=BV18NF9zUEq3&cid=$cid&qn=64&fnval=4048&fnver=0&fourk=1" -o "$w\playurl2.json"
$pu = Get-Content "$w\playurl2.json" -Raw -Encoding UTF8 | ConvertFrom-Json
if ($pu.code -ne 0) { Write-Host "PU_FAIL $($pu.code) $($pu.message)"; exit 1 }
$vids = $pu.data.dash.video | Where-Object { $_.id -in 64,32,16 } | Sort-Object id
if (-not $vids) { $vids = $pu.data.dash.video | Sort-Object id }
$sv = $vids[-1]
$sa = $pu.data.dash.audio | Sort-Object bandwidth | Select-Object -Last 1
Write-Host "V id=$($sv.id) $($sv.width)x$($sv.height) codecs=$($sv.codecs); A id=$($sa.id) bw=$($sa.bandwidth)"

& $c -s -L --fail -m 240 -A $ua -e "https://www.bilibili.com/video/BV18NF9zUEq3" -H "Referer: https://www.bilibili.com/video/BV18NF9zUEq3" $sv.baseUrl -o "$w\orig_v.m4s"
if (-not (Test-Path "$w\orig_v.m4s") -or (Get-Item "$w\orig_v.m4s").Length -lt 100000) { Write-Host "V_FAIL"; exit 2 }
& $c -s -L --fail -m 240 -A $ua -e "https://www.bilibili.com/video/BV18NF9zUEq3" -H "Referer: https://www.bilibili.com/video/BV18NF9zUEq3" $sa.baseUrl -o "$w\orig_a.m4s"
if (-not (Test-Path "$w\orig_a.m4s") -or (Get-Item "$w\orig_a.m4s").Length -lt 50000) { Write-Host "A_FAIL"; exit 3 }
Write-Host ("SIZES v={0} a={1}" -f (Get-Item "$w\orig_v.m4s").Length, (Get-Item "$w\orig_a.m4s").Length)
Write-Host "ORIG-DONE"
