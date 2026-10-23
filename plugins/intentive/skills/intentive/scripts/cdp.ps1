param([string]$page, [string]$name, [int]$w = 1440, [int]$h = 900, [string]$ys = "0", [int]$wait = 900, [int]$mobile = 0, [double]$scale = 1)
# Abre a página no Edge sem janela, rola até cada posição ("1200" ou "#id+offset" ou "#id%0.5" = fração do trecho rolável) e captura a tela.
$edge = "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
$sp = if ($env:INTENTIVE_SHOTS) { $env:INTENTIVE_SHOTS } else { Join-Path $env:TEMP "intentive-shots" }; New-Item -ItemType Directory -Force $sp | Out-Null
$url = "file:///" + ((Resolve-Path $page).Path -replace '\\', '/')
$port = Get-Random -Minimum 9300 -Maximum 9399
Get-CimInstance Win32_Process -Filter "Name='msedge.exe'" | Where-Object { $_.CommandLine -like "*intentive-shots*" } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
$prof = Join-Path $sp ("edge-prof-" + $port)
$p = Start-Process $edge -ArgumentList "--headless=new", "--disable-gpu", "--hide-scrollbars", "--remote-debugging-port=$port", "--user-data-dir=$prof", "--allow-file-access-from-files", "about:blank" -PassThru
$tgt = $null
for ($i = 0; $i -lt 40 -and -not $tgt; $i++) { Start-Sleep -Milliseconds 250; try { $tgt = (Invoke-RestMethod "http://127.0.0.1:$port/json" -UseBasicParsing) | Where-Object { $_.type -eq 'page' } | Select-Object -First 1 } catch {} }
if (-not $tgt) { Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue; throw "Edge sem janela não respondeu na porta $port" }
$ws = New-Object System.Net.WebSockets.ClientWebSocket
$ct = [Threading.CancellationToken]::None
$ws.ConnectAsync([Uri]$tgt.webSocketDebuggerUrl, $ct).Wait()
$script:id = 0
function Send($method, $params) {
  $script:id++
  $msg = @{ id = $script:id; method = $method; params = $params } | ConvertTo-Json -Depth 10 -Compress
  $b = [Text.Encoding]::UTF8.GetBytes($msg)
  $ws.SendAsync((New-Object ArraySegment[byte] -ArgumentList (, $b)), 'Text', $true, $ct).Wait()
  for ($n = 0; $n -lt 500; $n++) {
    $sb = New-Object Text.StringBuilder
    do {
      $buf = New-Object byte[] 1048576
      $r = $ws.ReceiveAsync((New-Object ArraySegment[byte] -ArgumentList (, $buf)), $ct).Result
      if ($ws.State -ne 'Open') { throw 'conexão com o Edge caiu' }
      [void]$sb.Append([Text.Encoding]::UTF8.GetString($buf, 0, $r.Count))
    } while (-not $r.EndOfMessage)
    $o = $sb.ToString() | ConvertFrom-Json
    if ($o.id -eq $script:id) { return $o }
  }
}
[void](Send 'Emulation.setDeviceMetricsOverride' @{ width = $w; height = $h; deviceScaleFactor = $scale; mobile = [bool]$mobile })
[void](Send 'Page.enable' @{})
[void](Send 'Page.navigate' @{ url = $url })
Start-Sleep -Milliseconds 2500
foreach ($y in $ys.Split(',')) {
  $js = "(async()=>{await document.fonts.ready;var y='$y',v;if(y[0]=='#'){var m=y.slice(1).match(/^([\w-]+)([+%])?(.*)$/),e=document.getElementById(m[1]),t=e.getBoundingClientRect().top+scrollY;v=m[2]=='%'?t+(e.offsetHeight-innerHeight)*(+m[3]):t+(+(m[3]||0))}else v=+y;scrollTo(0,v);dispatchEvent(new Event('scroll'));return scrollY})()"
  [void](Send 'Runtime.evaluate' @{ expression = $js; awaitPromise = $true })
  Start-Sleep -Milliseconds $wait
  $shot = Send 'Page.captureScreenshot' @{ format = 'png' }
  $tag = ($y -replace '[^\w]', '_')
  $out = Join-Path $sp "$name-$tag.png"
  [IO.File]::WriteAllBytes($out, [Convert]::FromBase64String($shot.result.data))
  $out
}
$ws.Dispose()
Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue
Get-Process msedge -ErrorAction SilentlyContinue | Where-Object { $_.CommandLine -like "*$prof*" } | Stop-Process -Force -ErrorAction SilentlyContinue
