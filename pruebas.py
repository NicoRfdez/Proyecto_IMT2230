import pandas as pd
import nltk



import spacy

# 1. Cargar el modelo UNA sola vez afuera de la función


def limpiar_verbos(texto: str) -> str:
  modelo = spacy.load("en_core_web_sm", disable=["parser", "ner"])
  eliminar = {"wait", "get", "come", "take"}

  # 2. Para un solo string, usa modelo(texto) directamente
  doc = modelo(texto)
  palabras = [
      token.lemma_.lower()
      for token in doc
      if token.lemma_.lower() not in eliminar
  ]
  return " ".join(palabras)

# Esta funcion es para probarla en una cadena de texto
