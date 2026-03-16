# Medidor de temperatura - BitDogLab + DS18B20 (para Wokwi)
# Display: OLED SSD1306 I2C (GP14 SDA, GP15 SCL) | Sensor: DS18B20 em GP4

import time
from machine import Pin, SoftI2C

# Aguardar USB (evita perder prints no Wokwi)
time.sleep(0.1)
print("Medidor de temperatura - iniciando...")

# === Display OLED SSD1306 (como na BitDogLab) ===
i2c = SoftI2C(scl=Pin(15), sda=Pin(14))
try:
    from ssd1306 import SSD1306_I2C
    oled = SSD1306_I2C(128, 64, i2c)
    oled.fill(0)
    oled.text("Temp. Agua", 0, 0)
    oled.text("Carregando...", 0, 20)
    oled.show()
    has_display = True
except Exception as e:
    print("Display:", e)
    has_display = False

# === Sensor DS18B20 (1-Wire em GP4) ===
DS_PIN = 4
ds_sensor = None
roms = []
try:
    import onewire
    import ds18x20
    ds_pin = Pin(DS_PIN)
    ds_sensor = ds18x20.DS18X20(onewire.OneWire(ds_pin))
    roms = ds_sensor.scan()
    has_sensor = len(roms) > 0
    if not has_sensor:
        print("Nenhum DS18B20 encontrado. Verifique a ligacao em GP4.")
except Exception as e:
    print("Sensor DS18B20:", e)
    has_sensor = False

def update_display(msg_title, msg_temp):
    if not has_display:
        return
    oled.fill(0)
    oled.text(msg_title, 0, 0)
    oled.text(msg_temp, 0, 24)
    oled.show()

# === Loop principal ===
INTERVAL_MS = 2000  # intervalo entre leituras (ms)

while True:
    if has_sensor and roms and ds_sensor is not None:
        try:
            ds_sensor.convert_temp()
            time.sleep_ms(750)
            temp = ds_sensor.read_temp(roms[0])
            msg = "{:.1f} C".format(temp)
            update_display("Temp. Agua", msg)
            print("Temperatura:", msg)
        except Exception as e:
            msg = "Erro leitura"
            update_display("Temp. Agua", msg)
            print("Erro:", e)
    else:
        update_display("Temp. Agua", "Conecte sensor")
        print("Aguardando sensor DS18B20 em GP4...")

    time.sleep_ms(INTERVAL_MS)
