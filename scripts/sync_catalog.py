import csv, io, json, pathlib, urllib.request, urllib.parse, datetime
ID = "1er8zMr90QrXDO_ncQRkye8TM4t4fAWalFOvuqND0x6c"
SHEETS = {"Configuracion":"clave","Tiendas":"tienda_id","Categorias":"categoria_id","Subcategorias":"subcategoria_id","Productos":"producto_id","Variantes":"variante_id","Promociones":"promocion_id","Combos":"combo_id","Detalle_combos":"combo_id","Banners":"banner_id","Zonas_entrega":"zona_id","Horarios":"horario_id","Fechas_bloqueadas":"fecha","Metodos_pago":"metodo_id"}
data = {}
for sheet, key in SHEETS.items():
    url = f"https://docs.google.com/spreadsheets/d/{ID}/gviz/tq?" + urllib.parse.urlencode({"tqx":"out:csv","sheet":sheet})
    with urllib.request.urlopen(url, timeout=30) as response:
        raw = response.read().decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(raw))
    if key not in (reader.fieldnames or []):
        raise ValueError(f"Hoja {sheet}: encabezado {key} no encontrado; revisar permisos y nombres.")
    data[sheet] = [{k:v for k,v in row.items() if k} for row in reader if (row.get(key) or "").strip()]
data["updated_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes")
path = pathlib.Path("data/catalog.json")
path.parent.mkdir(exist_ok=True)
path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
