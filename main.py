import fitz  # PyMuPDF
import os
from PIL import Image as PILImage
from datetime import datetime
import traceback
import re
import csv

# ------------------- Funciones de análisis de temperaturas -------------------
def parse_sp_temps(text):
    matches = re.findall(r"Sp\s*\d+\s*[:\-\s]?\s*([0-9]+(?:[.,][0-9]+)?)", text, flags=re.IGNORECASE)
    temps = []
    for m in matches:
        try:
            temps.append(float(m.replace(',', '.')))
        except:
            pass
    return temps

def parse_min_max_fallback(text):
    tmin, tmax = None, None
    min_match = re.search(r"(Minimum\s*temp\.?|Min)\s*[:\-]?\s*([0-9]+(?:[.,][0-9]+)?)", text, flags=re.IGNORECASE)
    max_match = re.search(r"(Maximum\s*temp\.?|Max)\s*[:\-]?\s*([0-9]+(?:[.,][0-9]+)?)", text, flags=re.IGNORECASE)
    try:
        if min_match:
            tmin = float(min_match.group(2).replace(',', '.'))
        if max_match:
            tmax = float(max_match.group(2).replace(',', '.'))
    except:
        pass
    return tmin, tmax

def analyze_pdf_three_times(pdf_path):
    doc = fitz.open(pdf_path)
    results = []
    labels = ["First record", "Second record", "Third record"]
    for i in range(3):
        if i < doc.page_count:
            text = doc[i].get_text("text")
            sp_temps = parse_sp_temps(text)
            if sp_temps:
                tmin, tmax = min(sp_temps), max(sp_temps)
            else:
                tmin, tmax = parse_min_max_fallback(text)
            results.append((labels[i], tmin, tmax))
        else:
            results.append((labels[i], None, None))
    doc.close()
    return results

def conclusion_from_diff(diff):
    if diff is None:
        return "No data", (1, 1, 1)
    if diff <= 3.0:
        return "Acceptable", (0.8, 1, 0.8)
    if diff <= 15.0:
        return "Warning", (1, 1, 0.6)
    return "Critical", (1, 0.6, 0.6)

# ------------------- Utilidad CSV -------------------
def buscar_equipo_en_csv(csv_path, equipo_nombre):
    if not os.path.isfile(csv_path):
        print(f"❌ No se encontró {csv_path} en la carpeta actual.")
        return None

    objetivo = equipo_nombre.strip().lower()
    with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            low = { (k or "").strip().lower(): (v or "").strip() for k, v in row.items() }
            nombre = low.get("equipo") or low.get("equipo_nombre") or low.get("nombre") or low.get("name") or low.get("equipment") or ""
            if nombre.strip().lower() == objetivo:
                tipo = low.get("tipo_equipo") or low.get("tipo") or low.get("equipment_type") or ""
                carga = low.get("load_of") or low.get("carga") or low.get("load") or ""
                t_str = low.get("time_of_test") or low.get("tiempo") or low.get("minutes") or low.get("tiempo_minutos") or ""
                t_val = None
                if t_str:
                    try:
                        t_val = int(float(t_str.replace(",", ".")))
                    except:
                        t_val = 0
                return {
                    "tipo_equipo": tipo,
                    "load_of_y": carga,
                    "time_of_test": t_val
                }
    return None

# ------------------- Portada y páginas -------------------
def crear_portada_con_bloque(portada_path, company, site, equipo, date_str, output_path, imagen_portada=None):
    doc = fitz.open(portada_path)
    page = doc[0]
    x, y = 50, 400
    font_size = 14
    page.insert_text((x, y), "Company: ", fontsize=font_size, fontname="Times-Bold")
    page.insert_text((x + 90, y), company, fontsize=font_size, fontname="Times-Roman")
    y += 20
    page.insert_text((x, y), "Site: ", fontsize=font_size, fontname="Times-Bold")
    page.insert_text((x + 90, y), site, fontsize=font_size, fontname="Times-Roman")
    y += 20
    page.insert_text((x, y), "Date: ", fontsize=font_size, fontname="Times-Bold")
    page.insert_text((x + 90, y), date_str, fontsize=font_size, fontname="Times-Roman")
    y += 20
    page.insert_text((x, y), "Equipo: ", fontsize=font_size, fontname="Times-Bold")
    page.insert_text((x + 90, y), equipo, fontsize=font_size, fontname="Times-Roman")

    if doc.page_count >= 3:
        page3 = doc[2]
        rect = page3.rect
        textbox_rect = fitz.Rect(50, 200, rect.width - 50, 270)
        page3.insert_textbox(textbox_rect, equipo or "", fontsize=16, fontname="Times-Bold", align=1)
        if imagen_portada and os.path.isfile(imagen_portada):
            with PILImage.open(imagen_portada) as im:
                iw, ih = im.size
            max_w, max_h = rect.width - 100, 300  # Ajusta la altura a 300
            scale = min(max_w / iw, max_h / ih, 1.0)
            w, h = iw * scale, ih * scale
            x0, y0 = (rect.width - w) / 2, 290
            img_rect = fitz.Rect(x0, y0, x0 + w, y0 + h)
            page3.insert_image(img_rect, filename=imagen_portada)

    doc.save(output_path)
    doc.close()

def agregar_footer_a_todas_paginas(pdf_path, texto_footer):
    doc = fitz.open(pdf_path)
    for page_number, page in enumerate(doc, start=1):
        if page_number == 1:
            continue
        rect = page.rect
        textbox_rect = fitz.Rect(rect.width - 200, rect.height - 30, rect.width - 30, rect.height)
        page.insert_textbox(textbox_rect, texto_footer, fontsize=12, fontname="Times-Roman", align=2)
    temp_footer_path = pdf_path.replace(".pdf", "_temp.pdf")
    doc.save(temp_footer_path)
    doc.close()
    os.remove(pdf_path)
    os.rename(temp_footer_path, pdf_path)

def unir_pdfs_con_pagina4(portada, pdf_original, tipo_equipo, imagen_pagina4, pdf_final, equipo_nombre, time_of_test):
    resultados = analyze_pdf_three_times(pdf_original)

    portada_doc = fitz.open(portada)
    pdf_doc = fitz.open(pdf_original)

    if portada_doc.page_count >= 4:
        page4_doc = fitz.open()
        page4_doc.insert_pdf(portada_doc, from_page=3, to_page=3)
        page4 = page4_doc[0]
        rect = page4.rect

        # Texto fijo
        page4.insert_text(
            (50, 200),
            f"Thermographic recordings were taken time of test: {time_of_test} minutes at 100 percent load.",
            fontsize=14,
            fontname="Times-Roman"
        )

        # --- Tabla siempre abajo ---
        col_widths = [80, 100, 80, 80, 80, 120]
        table_height = 25 * (1 + 1 + 3)
        y_table_start = rect.height - table_height - 80
        x_start = 50

        rect_full = fitz.Rect(x_start, y_table_start, x_start + sum(col_widths), y_table_start + 25)
        page4.draw_rect(rect_full, color=(0, 0, 0))
        page4.insert_textbox(rect_full, equipo_nombre, fontsize=12, fontname="Times-Bold", align=1)
        y_cursor = y_table_start + 25

        headers = ["Time Interval", "Room Temp", "Temp Min", "Temp Max", "Delta T", "Conclusion"]
        for col, head in enumerate(headers):
            rect_h = fitz.Rect(x_start + sum(col_widths[:col]), y_cursor,
                               x_start + sum(col_widths[:col+1]), y_cursor + 25)
            page4.draw_rect(rect_h, color=(0, 0, 0))
            page4.insert_textbox(rect_h, head, fontsize=10, align=1)
        y_cursor += 25

        for row_idx, (label, tmin, tmax) in enumerate(resultados):
            diff = round(tmax - tmin, 2) if tmin is not None and tmax is not None else None
            concl, bg_color = conclusion_from_diff(diff)
            values = [
                label,
                "26°C",
                f"{tmin:.2f}" if tmin is not None else "-",
                f"{tmax:.2f}" if tmax is not None else "-",
                f"{diff:.2f}" if diff is not None else "-",
                concl
            ]
            for col, val in enumerate(values):
                rect_d = fitz.Rect(x_start + sum(col_widths[:col]),
                                   y_cursor + 25*row_idx,
                                   x_start + sum(col_widths[:col+1]),
                                   y_cursor + 25*(row_idx+1))
                if col == 5:
                    page4.draw_rect(rect_d, color=(0, 0, 0), fill=bg_color)
                else:
                    page4.draw_rect(rect_d, color=(0, 0, 0))
                page4.insert_textbox(rect_d, val, fontsize=10, align=1)

        # --- Imagen ajustada al espacio superior ---
        if imagen_pagina4 and os.path.isfile(imagen_pagina4):
            with PILImage.open(imagen_pagina4) as im:
                iw, ih = im.size
            max_w = rect.width - 100
            max_h = y_table_start - 280
            scale = min(max_w / iw, max_h / ih, 1.0)
            w, h = iw * scale, ih * scale
            x0 = (rect.width - w) / 2
            y0 = 230
            img_rect = fitz.Rect(x0, y0, x0 + w, y0 + h)
            page4.insert_image(img_rect, filename=imagen_pagina4)

    merged = fitz.open()
    merged.insert_pdf(portada_doc, from_page=0, to_page=2)
    merged.insert_pdf(pdf_doc)
    merged.insert_pdf(page4_doc)
    merged.save(pdf_final)
    merged.close()
    portada_doc.close()
    pdf_doc.close()
    page4_doc.close()

# ------------------- Main -------------------
def main():
    try:
        portada_original = "PORTADA..pdf"
        if not os.path.isfile(portada_original):
            print(f"❌ No se encontró {portada_original}")
            return

        pdf_input = input("📂 Ruta del PDF original: ").strip()
        if not os.path.isfile(pdf_input):
            print("❌ PDF original no encontrado.")
            return

        company = input("🏢 Company: ").strip()
        site = input("📍 Site: ").strip()
        equipo_nombre = input("🏷️ Equipment name: ").strip()

        csv_path = "equipos.csv"
        datos = buscar_equipo_en_csv(csv_path, equipo_nombre)
        if not datos:
            print("❌ Tu equipo no existe en equipos.csv")
            return

        tipo_equipo = datos["tipo_equipo"]
        load_of_y = datos["load_of_y"]
        time_of_test = datos["time_of_test"]

        imagen_portada = input("📷 Image path (Page 3): ").strip() or None
        imagen_pagina4 = input("🖼️ Image path for Page 4: ").strip() or None
        fecha_actual = datetime.now().strftime("%Y-%m-%d")
        portada_temp = "portada_temp.pdf"

        crear_portada_con_bloque(portada_original, company, site, equipo_nombre, fecha_actual, portada_temp, imagen_portada)
        pdf_final = f"reporte_termografico_{equipo_nombre}.pdf"

        unir_pdfs_con_pagina4(portada_temp, pdf_input, tipo_equipo, imagen_pagina4, pdf_final, equipo_nombre, time_of_test)

        doc_final = fitz.open(pdf_final)
        if len(doc_final) > 1:
            x_coord, y_coord = 35, 600
            doc_final[1].insert_text((x_coord, y_coord), f"LOAD OF: {load_of_y}", fontsize=12, fontname="Times-Bold")
            doc_final[1].insert_text((x_coord, y_coord + 15), f"TIME OF TEST: {time_of_test} minutes", fontsize=12, fontname="Times-Bold")
            y_coord += 50
            doc_final[1].insert_text((x_coord, y_coord), "First record: Start of the test.", fontsize=12, fontname="Times-Roman")
            doc_final[1].insert_text((x_coord, y_coord + 20), f"Second record: {time_of_test//2} minutes from the start of the test.", fontsize=12, fontname="Times-Roman")
            doc_final[1].insert_text((x_coord, y_coord + 40), f"Third record: {time_of_test} minutes from the start of the test.", fontsize=12, fontname="Times-Roman")
            temp_path = pdf_final.replace(".pdf", "_temp.pdf")
            doc_final.save(temp_path)
            doc_final.close()
            os.remove(pdf_final)
            os.rename(temp_path, pdf_final)

        agregar_footer_a_todas_paginas(pdf_final, equipo_nombre)
        if os.path.exists(portada_temp):
            os.remove(portada_temp)

        print("✅ Proceso completado con éxito.")

    except Exception:
        print("❌ Ocurrió un error:")
        print(traceback.format_exc())

if __name__ == "__main__":
    main()