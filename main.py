import json

# --- CONFIGURACIÓN DE REGLAS ---
LIMIT_AMOUNT = 10000  # Regla 1: Nadie puede gastar más de 10k de golpe
SUSPICIOUS_DOMAINS = ["scam-domain.xyz", "hacker.net", "fake-bank.com"] # Regla 2: Dominios prohibidos

def load_data(file_name):
    with open(file_name, 'r') as f:
        return json.load(f)

def analyze_fraud(transactions):
    print("🕵️  STARTING FRAUD ANALYSIS...\n")
    
    # Para la Regla 3 (Velocidad), necesitamos contar cuántas veces aparece cada tarjeta
    card_usage = {}

    for t in transactions:
        # Contamos uso de tarjeta
        card = t['card']
        if card in card_usage:
            card_usage[card] += 1
        else:
            card_usage[card] = 1

    # --- ANÁLISIS DE CADA TRANSACCIÓN ---
    suspicious_count = 0
    
    for t in transactions:
        reasons = []
        is_suspicious = False

        # 🚨 REGLA 1: Cantidad exagerada
        if t['amount'] > LIMIT_AMOUNT:
            reasons.append(f"ALTO VALOR: {t['amount']}€ supera el límite de {LIMIT_AMOUNT}€")
            is_suspicious = True

        # 🚨 REGLA 2: Email sospechoso
        # Sacamos lo que hay después del @ para ver el dominio
        email_domain = t['email'].split('@')[1] 
        if email_domain in SUSPICIOUS_DOMAINS:
            reasons.append(f"BLACKLIST: El dominio '{email_domain}' está prohibido")
            is_suspicious = True

        # 🚨 REGLA 3: Velocidad (Muchas compras seguidas)
        if card_usage[t['card']] >= 4:
            reasons.append(f"VELOCIDAD: La tarjeta {t['card']} se ha usado {card_usage[t['card']]} veces (Posible robo)")
            is_suspicious = True

        # Si saltó alguna alarma, la imprimimos
        if is_suspicious:
            print(f"❌ ALERTA EN TRANSACCIÓN #{t['id']}")
            for r in reasons:
                print(f"   - {r}")
            print("-" * 30)
            suspicious_count += 1

    print(f"\n✅ ANÁLISIS COMPLETADO: Se detectaron {suspicious_count} operaciones sospechosas.")

if __name__ == "__main__":
    data = load_data('transactions.json')
    analyze_fraud(data)