#resumen.py
import sys

def resumir(archivo):
    ruta = f'libros_gutenberg/{archivo}'
    with open(ruta, 'r', encoding='utf-8', errors='ignore') as f:
        texto = f.read().lower()

    for c in '.,;:!?"-()[]{}':
        texto = texto.replace(c, ' ')

    palabras = texto.split()

    stopwords = ['the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 
                 'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'be',
                 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will',
                 'would', 'could', 'should', 'may', 'might', 'must', 'can', 'this',
                 'that', 'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they']

    palabras = [p for p in palabras if p not in stopwords and len(p) > 3]

    frecuencias = {}
    for palabra in palabras:
        if palabra in frecuencias:
            frecuencias[palabra] += 1
        else:
            frecuencias[palabra] = 1

    ordenadas = sorted(frecuencias.items(), key=lambda x: x[1], reverse=True)
    top20 = [palabra for palabra, freq in ordenadas[:20]]

    print(f"Resumen de {archivo}:")
    print(", ".join(top20))

if __name__ == "__main__":
    resumir(sys.argv[1])
