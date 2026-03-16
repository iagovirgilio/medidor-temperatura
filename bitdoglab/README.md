# Medidor de temperatura na BitDogLab v6.3

Código para rodar na placa **BitDogLab v6.3** (Raspberry Pi Pico W) com sensor **DS18B20** e exibição no **visor OLED** da placa.

## Ligação do DS18B20

| Fio / Pino | Conexão |
|------------|---------|
| **Vermelho (VCC)** | 3,3 V da BitDogLab |
| **Preto (GND)** | GND da BitDogLab |
| **Amarelo (Dados)** | **GPIO 4** + resistor **4,7 kΩ** entre este fio e 3,3 V |

Use o conector de expansão da placa (se tiver) ou uma protoboard para levar 3V3, GND e GP4 até o sensor e ao resistor.

## Firmware necessário

- Use o **firmware MicroPython da BitDogLab** (arquivo `BitDogLab_W.uf2` para Pico W), que já inclui o driver do display `ssd1306`.
- Download: [Fruett/BitDogLab – Firmware](https://github.com/Fruett/BitDogLab/tree/main/Firmware).

## Como gravar o programa na placa

1. Conecte a BitDogLab ao PC por USB.
2. Abra o **Thonny** (ou outra IDE que suporte MicroPython no Pico).
3. Selecione o interpretador: **MicroPython (Raspberry Pi Pico)** e a porta da placa.
4. Abra o arquivo **`main.py`** desta pasta.
5. Salve na placa: **Arquivo → Salvar como…** e escolha **“Raspberry Pi Pico”**; salve com o nome **`main.py`** (ele será executado ao ligar a placa).

Se preferir copiar manualmente: copie o conteúdo de **`main.py`** para um arquivo chamado **`main.py`** na raiz do sistema de arquivos do Pico (quando ele aparece como drive USB).

## Comportamento

- Ao ligar, o visor mostra “Temp. Agua” e “Iniciando...” ou “Conecte sensor” se o DS18B20 não for encontrado.
- A cada 2 segundos o programa lê a temperatura e atualiza o visor (ex.: `25.3 C`).
- Se o sensor não estiver conectado ou houver erro, aparece “Conecte sensor” ou “Erro leitura”.

## Se o display der erro de “ssd1306”

Se o seu firmware não tiver o módulo `ssd1306`, copie também o arquivo **`ssd1306.py`** da pasta **`wokwi`** do projeto para a raiz do Pico (junto do `main.py`).
