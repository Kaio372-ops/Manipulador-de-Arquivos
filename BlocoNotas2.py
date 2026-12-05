from pathlib import Path


lembrete_path = Path.home() / "Lembrete.txt"

with lembrete_path.open("a+", encoding="utf-8") as lembrete:
    lembrete.seek(0)
    print(f"Conteúdo: {lembrete.read()}")
    pergunta1 = input("Em que música você parou?: ")
    pergunta2 = input("Qual o artista/banda?: ")
    pergunta3 = input("Qual o álbum?: ")
    print("Ok! Escreverei o que você disse.")
    lembrete.write(f"\nMúsica: {pergunta1}")
    lembrete.write(f"\nArtista/Banda: {pergunta2}")
    lembrete.write(f"\nÁlbum: {pergunta3}")

with lembrete_path.open("r", encoding="utf-8") as lembrete2:
    print(f"Conteúdo atualizado: {lembrete2.read()}")