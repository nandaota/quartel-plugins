// Lista os objetos inteligentes de cada PSD (nome, caixa na cena, tamanho interno) sem salvar nada.
// Uso: defina PSDS e SAIDA antes de chamar (ou edite abaixo) e rode no Photoshop: Photoshop.exe <este arquivo>
#target photoshop
app.displayDialogs = DialogModes.NO;
var PSDS = (typeof PSDS != "undefined") ? PSDS : [];
var SAIDA = (typeof SAIDA != "undefined") ? SAIDA : Folder.temp + "/psd-inspecionar.txt";
var out = [];
function walk(doc, layers, pre) {
  for (var i = 0; i < layers.length; i++) {
    var l = layers[i];
    if (l.typename == "LayerSet") { walk(doc, l.layers, pre + l.name + "/"); continue; }
    if (l.kind == LayerKind.SMARTOBJECT) {
      var b = l.bounds, info = pre + l.name + " | caixa " + Math.round(b[0].as("px")) + "," + Math.round(b[1].as("px")) + " a " + Math.round(b[2].as("px")) + "," + Math.round(b[3].as("px"));
      try {
        doc.activeLayer = l;
        executeAction(stringIDToTypeID("placedLayerEditContents"), new ActionDescriptor(), DialogModes.NO);
        var inner = app.activeDocument;
        info += " | interno " + Math.round(inner.width.as("px")) + "x" + Math.round(inner.height.as("px")) + " " + inner.name;
        inner.close(SaveOptions.DONOTSAVECHANGES);
        app.activeDocument = doc;
      } catch (e) { info += " | (não abriu: " + e + ")"; }
      out.push(info);
    }
  }
}
for (var k = 0; k < PSDS.length; k++) {
  var d = app.open(new File(PSDS[k]));
  out.push("== " + PSDS[k] + " | " + Math.round(d.width.as("px")) + "x" + Math.round(d.height.as("px")));
  walk(d, d.layers, "");
  d.close(SaveOptions.DONOTSAVECHANGES);
}
var f = new File(SAIDA); f.encoding = "UTF-8"; f.open("w"); f.write(out.join("\n")); f.close();
