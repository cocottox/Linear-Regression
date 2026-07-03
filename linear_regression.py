import json
import os
import matplotlib.pyplot as plt

file_json = "immobili_trieste.json"

def carica_dati():
    if not os.path.exists(file_json):
        dati_iniziali = {"case": []}
        with open(file_json, "w") as f:
            json.dump(dati_iniziali, f)
    with open(file_json, "r", encoding="utf-8") as file:
        return json.load(file)

def salva_su_file(dati):
    with open(file_json, "w") as f:
        json.dump(dati, f)

def aggiungi_case(dati):
    print("\n--- INSERISCI I DATI DI UNA NUOVA CASA A TRIESTE ---\n")
    while True:
        mq = float(input("Inserisci la superficie in metri quadri (mq): "))
        prezzo = float(input("Inserisci il prezzo di vendita (€): "))
        nuova_casa = {"mq": mq, "prezzo": prezzo}
        
        dati["case"].append(nuova_casa)
        salva_su_file(dati)
        print("Dati salvati con successo nel file JSON!")
        uscita = input("Vuoi inserire un'altra casa? (s/n): ").lower()
        if uscita != 's':
            break
def esegui_regressione_e_mostra_grafico(dati):
    X = [casa["mq"] for casa in dati["case"]]
    Y = [casa["prezzo"] for casa in dati["case"]]
    N = len(X)
    if N < 2:
        print("Servono almeno 2 case per calcolare la retta di tendenza!")
        return
    somma_X = sum(X)
    somma_Y = sum(Y)
    somma_XY = sum(x * y for x, y in zip(X, Y))
    somma_X2 = sum(x ** 2 for x in X)
    m = (N * somma_XY - somma_X * somma_Y) / (N * somma_X2 - somma_X ** 2)
    q = (somma_Y - m * somma_X) / N
    print(f"Valore medio calcolato: {m:.2f} € al mq")
    print(f"Costo base stimato (intercetta): {q:.2f} €")

    mq_test = int(input("Inserisci una metratura: "))
    prezzo_predetto = m * mq_test + q
    print(f"\nStima automatica per una casa di {mq_test} mq: {prezzo_predetto:,.2f} €")

    plt.figure(figsize=(10, 6))
    plt.scatter(X, Y, color='blue', s=100, label=f'Dati nel database ({N} case)')
    punti_retta = [m * x + q for x in X]
    plt.plot(X, punti_retta, color='red', linewidth=2, label='Previsione Algoritmo (y = mx + q)')
    plt.scatter([mq_test], [prezzo_predetto], color='green', marker='*', s=300, label=f'Stima esempio ({mq_test} mq)')
    plt.title('Immobiliare Trieste', fontsize=14)
    plt.xlabel('Superficie (Metri Quadri)', fontsize=12)
    plt.ylabel('Prezzo (Euro)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()
    
    plt.show()

def main():
    dati = carica_dati()
    
    while True:
        print("\n=== MENU SOFTWARE CASE TRIESTE ===")
        print("1. Visualizza grafico e calcola stime")
        print("2. Inserisci una nuova casa venduta")
        print("3. Esci dal programma")
        
        scelta = input("Scegli un'opzione (1/2/3): ")
        
        if scelta == "1":
            esegui_regressione_e_mostra_grafico(dati)
        elif scelta == "2":
            aggiungi_case(dati)
        elif scelta == "3":
            print("Arrivederci!")
            break
        else:
            print("Opzione non valida, riprova.")

if __name__ == "__main__":
    main()