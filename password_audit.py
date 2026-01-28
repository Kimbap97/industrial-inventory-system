import re

def check_password_strength(password):
    strength = 0
    feedback = []

    if len(password) >= 12:
        strength += 1
    else:
        feedback.append("Longitud insuficiente (mínimo 12 caracteres).")

    if re.search(r"[A-Z]", password) and re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Faltan mayúsculas o minúsculas.")

    if re.search(r"\d", password):
        strength += 1
    else:
        feedback.append("Falta incluir números.")

    if re.search(r"[ !@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        feedback.append("Falta incluir caracteres especiales.")

    return strength, feedback

if __name__ == "__main__":
    print("--- Auditoría de Seguridad de Credenciales ---")
    pwd = input("Ingrese contraseña para analizar: ")
    score, tips = check_password_strength(pwd)
    
    levels = {0: "MUY DÉBIL", 1: "DÉBIL", 2: "MODERADA", 3: "FUERTE", 4: "EXCELENTE"}
    print(f"\nResultado: {levels[score]}")
    for tip in tips:
        print(f"-> {tip}")