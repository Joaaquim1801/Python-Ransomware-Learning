from cryptography.fernet import Fernet
import os

def gerar_chave():
    chave = Fernet