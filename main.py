from pathlib import Path
from pypdf import PdfReader, PdfWriter

def split_in_pairs(input_pdf: str, out_dir: str = "salida_pares", prefix: str = "parte"):
    input_pdf = Path(input_pdf)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    reader = PdfReader(str(input_pdf))
    total = len(reader.pages)

    index = 1
    for start in range(0, total, 2):  # de 2 en 2
        writer = PdfWriter()
        writer.add_page(reader.pages[start])
        if start + 1 < total:  # si existe la siguiente página
            writer.add_page(reader.pages[start + 1])

        out_file = out_dir / f"{prefix}_{index}.pdf"
        with open(out_file, "wb") as f:
            writer.write(f)
        print(f"Generado: {out_file.name}")
        index += 1

    print(f"\nListo. Se generaron {index-1} archivos en {out_dir.resolve()}")

if __name__ == "__main__":
    # Ejemplo de uso:
    split_in_pairs("documento.pdf")
