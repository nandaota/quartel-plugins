param([string]$page, [int]$w = 1800, [long]$q = 76)
# Gera <pagina>-envio.html com as imagens img/*.jpg embutidas (arquivo único para enviar).
Add-Type -AssemblyName System.Drawing
$abs = (Resolve-Path $page).Path; $dir = Split-Path -Parent $abs
$tmp = Join-Path $env:TEMP "intentive-envio"; New-Item -ItemType Directory -Force $tmp | Out-Null
$enc = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
$p = New-Object System.Drawing.Imaging.EncoderParameters(1); $p.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter([System.Drawing.Imaging.Encoder]::Quality, $q)
$t = [IO.File]::ReadAllText($abs, [Text.Encoding]::UTF8)
$refs = [regex]::Matches($t, 'img/[\w\-]+\.jpg') | ForEach-Object Value | Select-Object -Unique
foreach ($r in $refs) {
  $i = [System.Drawing.Image]::FromFile((Join-Path $dir $r)); $ww = [Math]::Min($w, $i.Width); $h = [int]($i.Height * $ww / $i.Width)
  $bm = New-Object System.Drawing.Bitmap($ww, $h); $g = [System.Drawing.Graphics]::FromImage($bm); $g.InterpolationMode = 'HighQualityBicubic'; $g.DrawImage($i, 0, 0, $ww, $h)
  $o = Join-Path $tmp ([IO.Path]::GetFileName($r)); $bm.Save($o, $enc, $p); $g.Dispose(); $bm.Dispose(); $i.Dispose()
  $t = $t.Replace($r, "data:image/jpeg;base64," + [Convert]::ToBase64String([IO.File]::ReadAllBytes($o)))
}
$out = $abs -replace '\.html$', '-envio.html'
[IO.File]::WriteAllText($out, $t, (New-Object Text.UTF8Encoding $false))
"$out  ($([math]::Round((Get-Item $out).Length/1MB,1)) MB, $($refs.Count) imagens)"