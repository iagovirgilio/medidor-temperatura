# Plano do programa: medidor de temperatura de água (BitDogLab v6.3 + DS18B20)

Objetivo: ler a temperatura com um DS18B20 e exibir no visor (OLED) da BitDogLab v6.3.

---

## 1. Escopo

- **Hardware:** BitDogLab v6.3 (Pi Pico W), display OLED integrado (SSD1306 I2C), sensor DS18B20 externo.
- **Função:** Medir temperatura (ex.: água), atualizar leitura periodicamente e mostrar no OLED (e opcionalmente no console).

---

## 2. Pré-requisitos de hardware e software

- BitDogLab v6.3 com firmware MicroPython (ex.: `BitDogLab_W.uf2` do repositório BitDogLab).
- DS18B20 ligado em um GPIO livre (recomendado **GPIO 4**) com resistor de pull-up 4,7 kΩ e 3,3 V (ver `docs/REFERENCIAS_BITDOGLAB.md`).
- Gravação do código: Thonny, VS Code com extensão Pico, ou BitDogLab-IDE.

---

## 3. Etapas do desenvolvimento

### Fase 1: Testar display e sensor separadamente

1. **Testar o OLED**
   - Inicializar I2C (SCL=15, SDA=14) e SSD1306.
   - Escrever um texto fixo (ex.: "BitDogLab OK") e chamar `show()`.
   - Objetivo: garantir que o display da placa responde.

2. **Testar o DS18B20**
   - Configurar One-Wire no pino escolhido (ex.: GPIO 4).
   - Fazer `scan()` para listar os dispositivos na linha.
   - Fazer um ciclo: `convert_temp()` → `sleep_ms(750)` → `read_temp(rom)` e imprimir no console.
   - Objetivo: validar ligação e leitura antes de integrar ao display.

### Fase 2: Integrar leitura + exibição

3. **Loop principal**
   - Inicializar display e sensor uma vez.
   - Em loop:
     - Iniciar conversão: `ds_sensor.convert_temp()`.
     - Esperar ≥ 750 ms.
     - Ler temperatura para o ROM encontrado.
     - Formatar valor (ex.: `"{:.1f} °C"` ou `"Erro"` se falhar).
     - Atualizar o OLED (limpar, desenhar texto, `show()`).
     - Esperar um intervalo (ex.: 2–5 s) antes da próxima leitura.

4. **Tratamento de erros**
   - Se `scan()` não encontrar dispositivo: mostrar mensagem no display (ex.: "Sensor?" ou "Conecte DS18B20").
   - Se `read_temp()` falhar ou retornar valor fora da faixa esperada: exibir "---" ou "Erro" e tentar de novo no próximo ciclo.

### Fase 3: Melhorias opcionais

5. **Interface**
   - Título fixo no topo (ex.: "Temp. Agua").
   - Temperatura em destaque (fonte maior ou centralizada, se a lib permitir).
   - Opcional: indicar unidade (°C) e talvez mín/máx ou última atualização.

6. **Uso dos botões (opcional)**
   - Botão A (GPIO 5) ou B (GPIO 6): pausar/retomar atualização ou trocar tela (temperatura atual vs. mín/máx).

7. **Wi‑Fi (opcional, Pico W)**
   - Enviar temperatura para servidor ou MQTT; não é necessário para “medidor local no visor”.

---

## 4. Estrutura sugerida do código (MicroPython)

```
1. Imports: machine, onewire, ds18x20, time, ssd1306 (e Pin, SoftI2C).
2. Constantes: pino do DS18B20 (ex.: 4), talvez intervalo de leitura em ms.
3. Inicialização:
   - I2C(15, 14) e SSD1306_I2C(128, 64, i2c).
   - Pin(4) e DS18X20(OneWire(pin)).
   - ds_sensor.scan() e guardar o primeiro ROM (ou None se vazio).
4. Função para atualizar o display:
   - oled.fill(0)
   - oled.text("Temp. Agua", 0, 0)
   - oled.text(string_da_temperatura, 0, 20)  # ou posição que preferir
   - oled.show()
5. Loop principal:
   - Se não tem ROM: mostrar "Conecte sensor" e sleep; continuar.
   - convert_temp(); sleep_ms(750); temp = read_temp(rom).
   - Formatar string; chamar função de atualização do display.
   - sleep(intervalo_entre_leituras).
```

---

## 5. Ordem sugerida de implementação

| # | Tarefa | Entregável |
|---|--------|------------|
| 1 | Documentação e pinagem | `docs/REFERENCIAS_BITDOGLAB.md` (feito) |
| 2 | Script mínimo: só OLED com texto fixo | Confirma display |
| 3 | Script mínimo: só DS18B20 no console | Confirma sensor |
| 4 | Script integrado: ler temp e mostrar no OLED em loop | MVP |
| 5 | Tratamento de erro (sensor não encontrado) | Robusto |
| 6 | Ajustes de texto/layout e intervalo de atualização | Polimento |
| 7 | (Opcional) Botões ou Wi‑Fi | Extras |

---

## 6. Referências rápidas

- Pinagem e links: `docs/REFERENCIAS_BITDOGLAB.md`
- MicroPython DS18B20: [Random Nerd Tutorials – Pico + DS18B20](https://randomnerdtutorials.com/raspberry-pi-pico-ds18b20-micropython/)
- Display: exemplo em `BitDogLab/BitDogLab` → `Firmware/main.py` (função `update_oled` e inicialização do `ssd1306`).

Com este plano e a documentação de referência, você pode implementar o medidor de temperatura de água passo a passo e exibir no visor da BitDogLab.
