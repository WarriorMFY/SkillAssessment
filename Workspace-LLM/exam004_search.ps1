param(
  [string]$OutFile = "F:\AgentWorkArea\SkillAssessment\Test\Exam-004-星河追梦后20s素材查找与归档\Test-001\_work\commons_candidates.tsv"
)
$ErrorActionPreference = "Continue"
$ua = "SkillAssessment/1.0 (research; contact: local)"
$queries = @(
  @("S8",  "earth limb sunrise"),
  @("S9",  "Earth at night ISS timelapse"),
  @("S9b", "International Space Station night Earth"),
  @("S10", "Milky Way timelapse"),
  @("S10b","stars from space station"),
  @("S11", "ISS Earth sunset timelapse"),
  @("S13", "payload fairing encapsulation"),
  @("S13b","satellite fairing cleanroom"),
  @("S14", "satellite solar array cleanroom"),
  @("S16", "astronaut EVA Earth"),
  @("S18", "capsule parachute drop test"),
  @("S19", "parachute inflation test"),
  @("S20", "Orion parachute test"),
  @("S21", "Orion spacecraft cleanroom"),
  @("S22", "spacecraft encapsulation fairing"),
  @("S23", "Chinese flag slow motion"),
  @("S24", "Saturn V launch 1967"),
  @("S24b","Apollo 4 launch"),
  @("S12", "engineer interview"),
  @("S15", "expert interview")
)
$rows = New-Object System.Collections.Generic.List[string]
$rows.Add("shot`tquery`ttitle`twidth`theight`tduration_s`tsize_mb`tlicense`tpage`turl")
foreach ($item in $queries) {
  $sid, $q = $item
  $api = "https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=15&gsrsearch=" +
         [uri]::EscapeDataString($q + " filetype:video") +
         "&prop=imageinfo&iiprop=url%7Csize%7Cmime%7Cextmetadata"
  $tmp = Join-Path $env:TEMP ("commons_" + [guid]::NewGuid().ToString("N") + ".json")
  & curl.exe -sS -L --max-time 50 -A $ua $api -o $tmp
  if (Test-Path -LiteralPath $tmp) {
    try {
      $r = Get-Content -Raw -LiteralPath $tmp | ConvertFrom-Json
      $pages = $r.query.pages.PSObject.Properties.Value
      foreach ($p in $pages) {
        $ii = $p.imageinfo[0]
        if (-not $ii -or $ii.mime -notlike "video/*") { continue }
        if ($ii.width -lt 640 -or $ii.size -lt 500000 -or $ii.size -gt 180MB) { continue }
        $lic = $ii.extmetadata.LicenseShortName.value
        $desc = $ii.extmetadata.ImageDescription.value
        if ($desc) { $desc = ($desc -replace '<[^>]+>',' ' -replace '\s+',' ').Trim() }
        $row = @($sid,$q,$p.title,$ii.width,$ii.height,[math]::Round([double]$ii.duration,2),
                 [math]::Round($ii.size/1MB,1),$lic,$ii.descriptionurl,$ii.url) -join "`t"
        $rows.Add($row)
      }
    } catch { Write-Host "PARSE_FAIL $sid $q : $($_.Exception.Message)" }
    Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
  } else { Write-Host "FETCH_FAIL $sid $q" }
  Start-Sleep -Milliseconds 400
}
$rows | Set-Content -LiteralPath $OutFile -Encoding UTF8
Write-Host "WROTE $OutFile rows=$($rows.Count-1)"
