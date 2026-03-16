# Medidor de temperatura de água

Projeto de **medidor de temperatura** usando a placa **BitDogLab v6.3** (Raspberry Pi Pico W), sensor **DS18B20** e exibição no **visor OLED** integrado da placa.

---

## Hardware

| Item | Descrição |
|------|-----------|
| **Placa** | BitDogLab v6.3 (Raspberry Pi Pico W) |
| **Sensor** | DS18B20 (1-Wire), 3 fios: vermelho (VCC), preto (GND), amarelo (dados) |
| **Display** | OLED SSD1306 128×64 da própria BitDogLab (I2C) |
| **Extra** | Resistor **4,7 kΩ** entre o pino de dados do sensor e 3,3 V (pull-up) |

**Ligação do DS18B20:** VCC → 3,3 V | GND → GND | Dados → **GPIO 4** (+ resistor 4,7 kΩ para 3,3 V).

---

## Estrutura do repositório

```
medidor-temperatura/
├── README.md           # este arquivo
├── docs/               # documentação e referências
│   ├── REFERENCIAS_BITDOGLAB.md   # pinagem, links, DS18B20
│   └── PLANO_MEDIDOR_TEMPERATURA.md
├── bitdoglab/          # código para a placa real
│   ├── main.py         # programa principal (gravar no Pico)
│   └── README.md       # como gravar e usar na BitDogLab
└── wokwi/              # simulação no Wokwi
    ├── main.py
    ├── diagram.json    # circuito (Pico + DS18B20 + OLED + resistor)
    ├── ssd1306.py      # driver do display (para o simulador)
    └── README.md       # como rodar no Wokwi
```

---

## Uso rápido

### Na placa BitDogLab

1. Conecte o DS18B20 em **GPIO 4**, 3,3 V e GND, com resistor 4,7 kΩ entre dados e 3,3 V.
2. Use o firmware MicroPython da BitDogLab ([BitDogLab_W.uf2](https://github.com/Fruett/BitDogLab/tree/main/Firmware)).
3. Copie **`bitdoglab/main.py`** para o Pico como **`main.py`** (Thonny ou arrastar para o drive do Pico).
4. Reinicie a placa: a temperatura é lida a cada 2 s e exibida no OLED.

Detalhes: **[bitdoglab/README.md](bitdoglab/README.md)**.

### No simulador Wokwi

1. Crie um projeto em [wokwi.com/projects/new/micropython-pi-pico](https://wokwi.com/projects/new/micropython-pi-pico).
2. Substitua `diagram.json` e `main.py` pelos da pasta **`wokwi/`** e adicione **`ssd1306.py`**.
3. Rode a simulação e use o slider no DS18B20 para alterar a temperatura.

Detalhes: **[wokwi/README.md](wokwi/README.md)**.

---

## Documentação

- **[docs/REFERENCIAS_BITDOGLAB.md](docs/REFERENCIAS_BITDOGLAB.md)** — Pinagem da BitDogLab, links para manuais, ligação do DS18B20 e uso em MicroPython.
- **[docs/PLANO_MEDIDOR_TEMPERATURA.md](docs/PLANO_MEDIDOR_TEMPERATURA.md)** — Plano do programa e etapas de desenvolvimento.

---

## Licença

Uso livre para estudo e projetos pessoais. BitDogLab é um projeto de hardware aberto (CERN-OHL-S); consulte os repositórios oficiais para detalhes.
