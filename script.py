import secrets
import string


def gerar_senha(tamanho=16):
    chars = secrets.SystemRandom()

    caracteres_permitidas = string.ascii_letters + string.digits + string.punctuation

    return ''.join(
        chars.choice(caracteres_permitidas)
        for _ in range(tamanho)
    )

print(gerar_senha())
