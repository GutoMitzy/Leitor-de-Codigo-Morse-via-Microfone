# 🎧 Decodificador de Código Morse por Áudio

Este projeto implementa um decodificador de código Morse em tempo real utilizando o microfone do computador.  
Ele detecta batidas sonoras (como palmas, toques ou bipes), define **1 repetição** como **ponto (`.`)** e **2 repetições** como **linha (`-`)**, e detecta as pausas entre elas, convertendo automaticamente em símbolos Morse e a respectiva tradução.

---

## 📌 Funcionalidades

- Captura de áudio em tempo real pelo microfone  
- Detecção de batidas sonoras baseada em volume  
- Separação correta entre:  
  - símbolos  
  - letras  
  - palavras  
- Conversão de Morse para texto  

---

## 🧠 Como funciona

- O áudio é capturado continuamente usando `sounddevice`  
- O volume do sinal é analisado para detectar som ou silêncio  
- **1 batida** gera `.`  
- **2 batidas** geram `-`  
- A sequência Morse é buscada em um dicionário (`morse`)  

---

## ⏱️ Parâmetros importantes

Você pode ajustar a sensibilidade e o tempo de leitura modificando estas variáveis:

- `limiar` → sensibilidade do microfone  
- `tempo_min_batida` → tempo mínimo entre batidas  
- `pausa_simbolo` → separação entre pontos e traços  
- `pausa_letra` → separação entre letras  
- `pausa_palavra` → separação entre palavras  

---

## 🛑 Encerramento

O programa encerra automaticamente caso sejam detectadas **7 batidas seguidas**, funcionando como um comando de parada.
