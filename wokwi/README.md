# Medidor de temperatura no Wokwi

Projeto para testar no simulador **Wokwi** o medidor de temperatura (DS18B20 + OLED SSD1306), com a mesma pinagem da BitDogLab.

## Arquivos

- **`main.py`** – código MicroPython (leitura DS18B20 + exibição no OLED).
- **`diagram.json`** – circuito: Pi Pico, DS18B20, resistor 4,7 kΩ, OLED SSD1306.
- **`ssd1306.py`** – driver do display (incluído porque o simulador pode não ter o módulo embutido).

## Como usar no Wokwi

### Opção 1: Novo projeto no site

1. Acesse [wokwi.com/projects/new/micropython-pi-pico](https://wokwi.com/projects/new/micropython-pi-pico).
2. Apague o conteúdo de **diagram.json** e cole o conteúdo do arquivo `wokwi/diagram.json` deste repositório.
3. Substitua **main.py** pelo conteúdo do arquivo `wokwi/main.py`.
4. Adicione o arquivo **ssd1306.py**: no menu do projeto, “Add file” (ou arrastar) e criar `ssd1306.py` com o conteúdo do arquivo `wokwi/ssd1306.py`.
5. Clique em **Run** (Play) para iniciar a simulação.

### Opção 2: Extensão Wokwi no VS Code / Cursor

1. Instale a extensão **Wokwi**.
2. Abra a pasta **wokwi** (onde estão `main.py`, `diagram.json` e `ssd1306.py`).
3. Use o comando “Wokwi: Start Simulation” (ou o botão de Play da extensão).

## No simulador

- **Alterar a temperatura:** clique no componente **DS18B20** no diagrama e use o slider “Temperature” para mudar o valor (ex.: 25 °C, 30 °C). A leitura no display e no Serial Monitor deve acompanhar.
- **Serial:** abra o Serial Monitor para ver as mensagens `Temperatura: XX.X C`.

## Ligação (igual à BitDogLab)

| Componente   | Pino  | Pico   |
|------------|-------|--------|
| DS18B20 DQ | dados | GP4    |
| DS18B20 VCC| 3,3 V | 3V3    |
| DS18B20 GND| GND   | GND    |
| Resistor 4,7 kΩ | entre DQ e 3V3 | — |
| OLED SDA   | I2C   | GP14   |
| OLED SCL   | I2C   | GP15   |
| OLED VCC/GND | 3,3 V / GND | 3V3 / GND |

Depois de testar no Wokwi, use o mesmo `main.py` (e o mesmo `ssd1306.py` se o firmware da placa não tiver o módulo) na BitDogLab com o hardware real.
