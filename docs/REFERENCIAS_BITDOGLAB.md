# BitDogLab v6.3 – Referências e pinagem

Documento de apoio ao projeto **medidor de temperatura de água** com BitDogLab v6.3 (Raspberry Pi Pico W) e sensor DS18B20.

---

## 1. Onde encontrar manuais e informações

| Recurso | Link | Observação |
|--------|------|------------|
| **Repositório principal (open hardware)** | https://github.com/BitDogLab/BitDogLab | Esquemas KiCad, firmware MicroPython, exemplo `main.py` |
| **Firmware oficial (MicroPython)** | https://github.com/Fruett/BitDogLab (pasta Firmware) | UF2 para Pico H e Pico W; inclui libs: ahtx0, bh1750, ssd1306 |
| **Exemplos em C (Pico SDK)** | https://github.com/BitDogLab/BitDogLab-C | Display, PWM, Buzzer, Joystick, etc. |
| **Banco de Informações de Hardware (BIH)** | [Português](https://docs.google.com/document/d/13-68OqiU7ISE8U2KPRUXT2ISeBl3WPhXjGDFH52eWlU/edit) | Documento Google (requer login); descreve hardware em detalhe |
| **BitDogLab v7+** | https://gitlab.unicamp.br/fabiano/bitdoglab-v7 | A partir da V7 o projeto público mudou para o GitLab |

---

## 2. Visor da BitDogLab (display)

O firmware e exemplos oficiais usam **display OLED SSD1306** por **I2C**:

- **Tipo:** SSD1306, 128×64 pixels, I2C  
- **SCL:** GPIO **15**  
- **SDA:** GPIO **14**  
- **Biblioteca no firmware:** `ssd1306` (já incluída no UF2 oficial)

No exemplo `Firmware/main.py` do repositório BitDogLab:

```python
from machine import SoftI2C, Pin
from ssd1306 import SSD1306_I2C

i2c = SoftI2C(scl=Pin(15), sda=Pin(14))
oled = SSD1306_I2C(128, 64, i2c)
```

Ou seja: o “visor da BitDogLab” que você vai usar é esse OLED 128×64 em I2C (15/14).

---

## 3. Pinagem consolidada (BitDogLab – baseada no `main.py` e documentação)

GPIOs já usados na placa (evitar para o DS18B20):

| GPIO | Uso na placa |
|------|------------------|
| 5    | Botão A |
| 6    | Botão B |
| 7    | Matriz NeoPixel (25 LEDs) |
| 11   | LED RGB – verde (PWM) |
| 12   | LED RGB – vermelho (PWM) |
| 13   | LED RGB – azul (PWM) |
| 14   | I2C SDA (OLED) |
| 15   | I2C SCL (OLED) |
| 21   | Buzzer (PWM) |
| 22   | Botão do joystick |
| 26   | Joystick VRx (ADC) |
| 27   | Joystick VRy (ADC) |
| 28   | Microfone (ADC) |

**GPIOs candidatos para o DS18B20 (One-Wire):** 0, 1, 2, 3, 4, 8, 9, 10, 16, 17, 18, 19, 20.  
Recomendação: usar **GPIO 4** (comum em tutoriais de DS18B20 no Pico e muitas vezes disponível no conector de expansão).

---

## 4. Sensor DS18B20 – resumo

- **Comunicação:** 1-Wire (um fio de dados + GND e, se não for modo parasita, VCC).
- **Alimentação:** 3,0 V a 5,5 V (usar 3,3 V do Pico).
- **Resistor de pull-up:** 4,7 kΩ entre o pino de **dados** e **3,3 V** (obrigatório).
- **Precisão típica:** ±0,5 °C entre -10 °C e +85 °C.
- **Faixa:** -55 °C a +125 °C; adequado para temperatura de água.

Ligação sugerida (modo alimentado, 3,3 V):

- **VCC** do DS18B20 → 3,3 V da BitDogLab  
- **GND** do DS18B20 → GND da BitDogLab  
- **Dados** do DS18B20 → GPIO 4 (ou outro livre) + **4,7 kΩ** entre dados e 3,3 V  

Se a sua BitDogLab tiver conector de expansão (IDC), confira no BIH ou no esquema KiCad qual pino corresponde ao GPIO 4 e ao 3V3/GND para soldar ou usar protoboard.

---

## 5. MicroPython – DS18B20 no Pico

O MicroPython para RP2040 já traz os módulos `onewire` e `ds18x20`. Exemplo mínimo:

```python
import machine, onewire, ds18x20, time

ds_pin = machine.Pin(4)  # usar o GPIO escolhido
ds_sensor = ds18x20.DS18X20(onewire.OneWire(ds_pin))

roms = ds_sensor.scan()  # descobre sensores na linha
if roms:
    ds_sensor.convert_temp()
    time.sleep_ms(750)   # necessário ≥ 750 ms antes de ler
    temp = ds_sensor.read_temp(roms[0])
    print(temp)
```

Regra: sempre chamar `convert_temp()`, esperar **pelo menos 750 ms** e depois `read_temp(rom)`.

---

## 6. Resumo para o seu projeto

- **Placa:** BitDogLab v6.3 com Raspberry Pi Pico W.  
- **Display:** OLED SSD1306 I2C em GPIO 14 (SDA) e 15 (SCL).  
- **Sensor:** DS18B20 em **GPIO 4** (ou outro livre), com pull-up de 4,7 kΩ e 3,3 V.  
- **Firmware:** MicroPython (ex.: firmware BitDogLab_W.uf2 do repositório BitDogLab/Fruett).  
- **Linguagem:** MicroPython (onewire, ds18x20, machine, ssd1306).

Com isso você tem referência para ligar o sensor e exibir a temperatura no visor da BitDogLab. O plano detalhado do programa está em `PLANO_MEDIDOR_TEMPERATURA.md`.
