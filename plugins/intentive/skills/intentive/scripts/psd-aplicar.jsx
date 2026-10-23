// Troca o conteúdo de objetos inteligentes de um PSD de mockup e exporta um JPG, sem salvar o PSD.
// Abre o objeto inteligente, cola a arte no tamanho exato do documento interno (independe da resolução), esconde o resto e salva só o interno.
// Defina antes de chamar: TAREFAS = [{psd:"...", trocas:{"nome da camada":"arquivo.png"}, saida:"....jpg"}, ...]
#target photoshop
app.displayDialogs = DialogModes.NO;
app.preferences.rulerUnits = Units.PIXELS;
var LOG = (typeof LOG != "undefined") ? LOG : Folder.temp + "/psd-aplicar.txt";
var out = [];
function esconder(layers) { for (var i = 0; i < layers.length; i++) layers[i].visible = false; }
function colar(inner, arquivo) {
  var w = inner.width.as("px"), h = inner.height.as("px");
  var src = app.open(new File(arquivo));
  src.resizeImage(UnitValue(w, "px"), UnitValue(h, "px"), inner.resolution, ResampleMethod.BICUBIC);
  src.selection.selectAll(); src.selection.copy(); src.close(SaveOptions.DONOTSAVECHANGES);
  app.activeDocument = inner; esconder(inner.layers);
  var l = inner.paste(); l.visible = true;
  l.translate(UnitValue(-l.bounds[0].as("px"), "px"), UnitValue(-l.bounds[1].as("px"), "px"));
  inner.save(); inner.close();
}
function trocar(doc, layers, trocas, feitos) {
  for (var i = 0; i < layers.length; i++) {
    var l = layers[i];
    if (l.typename == "LayerSet") { trocar(doc, l.layers, trocas, feitos); continue; }
    var nome = l.name.replace(/\s+$/, "");
    if (l.kind == LayerKind.SMARTOBJECT && trocas[nome]) {
      doc.activeLayer = l;
      executeAction(stringIDToTypeID("placedLayerEditContents"), new ActionDescriptor(), DialogModes.NO);
      var inner = app.activeDocument, chave = inner.name;
      if (feitos[chave]) { inner.close(SaveOptions.DONOTSAVECHANGES); app.activeDocument = doc; continue; }
      colar(inner, trocas[nome]); feitos[chave] = 1; app.activeDocument = doc;
      out.push("trocado: " + nome + " (" + chave + ")");
    }
  }
}
for (var k = 0; k < TAREFAS.length; k++) {
  var t = TAREFAS[k];
  try {
    var doc = app.open(new File(t.psd));
    trocar(doc, doc.layers, t.trocas, {});
    var o = new JPEGSaveOptions(); o.quality = 10; o.embedColorProfile = true;
    doc.saveAs(new File(t.saida), o, true, Extension.LOWERCASE);
    doc.close(SaveOptions.DONOTSAVECHANGES);
    out.push("ok: " + t.saida);
  } catch (e) { out.push("erro em " + t.psd + ": " + e + " linha " + e.line); try { if (doc) doc.close(SaveOptions.DONOTSAVECHANGES); } catch (e2) {} }
}
var f = new File(LOG); f.encoding = "UTF-8"; f.open("w"); f.write(out.join("\n")); f.close();
