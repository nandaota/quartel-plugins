param([string]$src, [string]$dst, [int]$w = 2000, [long]$q = 82)
Add-Type -AssemblyName System.Drawing
New-Item -ItemType Directory -Force $dst | Out-Null
$dst = (Resolve-Path $dst).Path
$enc = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
$p = New-Object System.Drawing.Imaging.EncoderParameters(1)
$p.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter([System.Drawing.Imaging.Encoder]::Quality, $q)
Get-ChildItem $src | ForEach-Object {
  $i = [System.Drawing.Image]::FromFile($_.FullName)
  $h = [int]($i.Height * $w / $i.Width)
  $b = New-Object System.Drawing.Bitmap($w, $h)
  $g = [System.Drawing.Graphics]::FromImage($b)
  $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $g.DrawImage($i, 0, 0, $w, $h)
  $b.Save((Join-Path $dst ($_.BaseName + '.jpg')), $enc, $p)
  $g.Dispose(); $b.Dispose(); $i.Dispose()
}
Get-ChildItem $dst | Select-Object Name, @{n = 'KB'; e = { [int]($_.Length / 1kb) } }
