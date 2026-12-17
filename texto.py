import re
import unicodedata

def limpar_texto(texto):
  '''Remove acentos, pontuação e espaços, retornando o texto em maiúsculas.'''
    texto_acento_sep = unicodedata.normalize('NFD', texto)
    texto_only_alfanum = re.sub(r'[^a-zA-Z0-9\s]', '', texto_acento_sep)
    texto_limpo = ''.join(texto_only_alfanum.split())
    texto_no_keysensitive = texto_limpo.upper()
    return texto_no_keysensitive

def main():
    texto = input()
    return limpar_texto(texto)

if __name__ == "__main__":
  main()
