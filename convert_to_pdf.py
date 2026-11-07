import os
import subprocess
import sys
import markdown

def convert_md_to_pdf():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    md_path = os.path.join(current_dir, "chat_history.md")
    html_path = os.path.join(current_dir, "chat_history.html")
    pdf_path = os.path.join(current_dir, "chat_history.pdf")

    if not os.path.exists(md_path):
        print(f"Error: No se encontró {md_path}")
        sys.exit(1)

    print("Leyendo chat_history.md...")
    with open(md_path, "r", encoding="utf-8") as f:
        md_content = f.read()

    # Convertir markdown a HTML con soporte para tablas y bloques de código
    html_body = markdown.markdown(
        md_content,
        extensions=["tables", "fenced_code", "toc"]
    )

    # Plantilla HTML con estilo limpio para impresión / PDF
    full_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Resumen de Clase - Introducción a la Programación</title>
<style>
    @page {{
        size: A4;
        margin: 20mm 18mm 20mm 18mm;
    }}
    body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        font-size: 11pt;
        line-height: 1.55;
        color: #24292f;
        background-color: #ffffff;
        margin: 0;
        padding: 0;
    }}
    h1 {{
        font-size: 20pt;
        border-bottom: 2px solid #0969da;
        padding-bottom: 8px;
        color: #1f2328;
        margin-top: 0;
    }}
    h2 {{
        font-size: 15pt;
        border-bottom: 1px solid #d0d7de;
        padding-bottom: 6px;
        margin-top: 24px;
        color: #1f2328;
        page-break-after: avoid;
    }}
    h3 {{
        font-size: 12.5pt;
        margin-top: 18px;
        color: #24292f;
        page-break-after: avoid;
    }}
    h4 {{
        font-size: 11.5pt;
        margin-top: 14px;
        color: #24292f;
        page-break-after: avoid;
    }}
    p, li {{
        margin-top: 4px;
        margin-bottom: 6px;
    }}
    ul, ol {{
        padding-left: 24px;
        margin-top: 4px;
        margin-bottom: 8px;
    }}
    pre {{
        background-color: #f6f8fa;
        border: 1px solid #d0d7de;
        border-radius: 6px;
        padding: 12px;
        font-family: "Consolas", "Courier New", monospace;
        font-size: 9.5pt;
        line-height: 1.45;
        overflow-x: auto;
        page-break-inside: avoid;
    }}
    code {{
        background-color: rgba(175, 184, 193, 0.2);
        padding: 2px 5px;
        border-radius: 4px;
        font-family: "Consolas", "Courier New", monospace;
        font-size: 9.5pt;
    }}
    pre code {{
        background-color: transparent;
        padding: 0;
    }}
    table {{
        border-collapse: collapse;
        width: 100%;
        margin-top: 12px;
        margin-bottom: 16px;
        font-size: 10pt;
        page-break-inside: avoid;
    }}
    th, td {{
        border: 1px solid #d0d7de;
        padding: 8px 12px;
        text-align: left;
    }}
    th {{
        background-color: #f6f8fa;
        font-weight: 600;
    }}
    tr:nth-child(even) {{
        background-color: #fbfcfd;
    }}
    blockquote {{
        border-left: 4px solid #0969da;
        background-color: #f6f8fa;
        margin: 12px 0;
        padding: 8px 14px;
        color: #57606a;
    }}
    hr {{
        border: 0;
        height: 1px;
        background-color: #d0d7de;
        margin: 20px 0;
    }}
</style>
</head>
<body>
{html_body}
</body>
</html>
"""

    print("Generando HTML intermedio...")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(full_html)

    # Buscar ejecutable de Microsoft Edge
    edge_paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    edge_exe = None
    for p in edge_paths:
        if os.path.exists(p):
            edge_exe = p
            break

    if not edge_exe:
        print("Error: No se encontró msedge.exe para generar el PDF.")
        sys.exit(1)

    print(f"Generando PDF con Microsoft Edge headless...")
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        html_path
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(pdf_path):
        size_kb = os.path.getsize(pdf_path) / 1024
        print(f"Éxito: Se generó '{pdf_path}' ({size_kb:.1f} KB)")
    else:
        print("Error al generar el PDF.")
        print(result.stderr)
        sys.exit(1)

    # Limpiar archivo HTML intermedio
    if os.path.exists(html_path):
        os.remove(html_path)

if __name__ == "__main__":
    convert_md_to_pdf()
