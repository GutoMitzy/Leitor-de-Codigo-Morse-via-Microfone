import sounddevice as sd
import numpy as np
import time
from morse import morse
from colorama import init, Fore, Style

fs = 44100
bloco = 1024
limiar = 0.01

rodando = True

tempo_min_batida = 0.12
pausa_simbolo = 0.6
pausa_letra = 2
pausa_palavra = 4

som_ativo = False
inicio_silencio = time.time()
tempo_ultima_batida = 0

batidas_seguidas = 0
letra_atual = ""
palavra_atual = ""

def callback(indata, frames, time_info, status):
  global som_ativo, inicio_silencio, tempo_ultima_batida
  global batidas_seguidas, rodando, letra_atual, palavra_atual

  agora = time.time()
  volume = np.sqrt(np.mean(indata**2))

  if volume > limiar:
    if not som_ativo:
      som_ativo = True

    if agora - tempo_ultima_batida > tempo_min_batida:
      batidas_seguidas += 1
      tempo_ultima_batida = agora

  else:
    if som_ativo:
      som_ativo = False
      inicio_silencio = agora

    silencio = agora - inicio_silencio

    if batidas_seguidas > 0 and silencio >= pausa_simbolo:
      if batidas_seguidas == 1:
        letra_atual += "."
        print(".", end="", flush=True)
      else:
        letra_atual += "-"
        print("-", end="", flush=True)

      batidas_seguidas = 0
      tempo_ultima_batida = 0

    if silencio >= pausa_letra and letra_atual:
      letra_atual = morse.get(letra_atual, "ERROR")
      palavra_atual += letra_atual
      print(Fore.BLUE + f"\t{letra_atual}\n" + Style.RESET_ALL, end="", flush=True)
      letra_atual = ""

    if silencio >= pausa_palavra and palavra_atual:
      print(Fore.GREEN + f"{palavra_atual}\n\n" + Style.RESET_ALL, end="", flush=True)
      palavra_atual = ""

    if batidas_seguidas >= 7:
      print(f"\n{palavra_atual}\n\n", end="", flush=True)
      rodando = False
      raise sd.CallbackStop
    
    

with sd.InputStream(callback=callback, channels=1, samplerate=fs, blocksize=bloco):
  while rodando == True:
    time.sleep(0.1)

