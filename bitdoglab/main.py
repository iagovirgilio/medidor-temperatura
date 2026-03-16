# Medidor de temperatura de agua - BitDogLab v6.3
# Sensor: DS18B20 em GP4 (com resistor 4,7k entre dados e 3V3)
# Display: OLED SSD1306 da placa (I2C: SDA=GP14, SCL=GP15)

import time
from machine import Pin, SoftI2C

# === Display OLED (visor da BitDogLab) ===
# O firmware oficial BitDogLab ja inclui o modulo ssd1306
i2c = SoftI2C(scl=Pin(15), sda=Pin(14))
try:
    from ssd1306 import SSD1306_I2C
    oled = SSD1306_I2C(128, 64, i2c)
    oled.fill(0)
    oled.text("Temp. Agua", 0, 0)
    oled.text("Iniciando...", 0, 20)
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
        print("DS18B20 nao encontrado. Verifique GP4 e o resistor 4,7k.")
except Exception as e:
    print("Sensor:", e)
    has_sensor = False


def update_display(titulo, texto_temp):
    """Atualiza o visor com titulo e valor da temperatura."""
    if not has_display:
        return
    oled.fill(0)
    oled.text(titulo, 0, 0)
    oled.text(texto_temp, 0, 24)
    oled.show()


# === Loop principal ===
INTERVALO_LEITURA_MS = 2000  # tempo entre cada leitura (2 s)

while True:
    if has_sensor and roms and ds_sensor is not None:
        try:
            ds_sensor.convert_temp()
            time.sleep_ms(750)
            temp = ds_sensor.read_temp(roms[0])
            texto = "{:.1f} C".format(temp)
            update_display("Temp. Agua", texto)
            print("Temperatura:", texto)
        except Exception as e:
            update_display("Temp. Agua", "Erro leitura")
            print("Erro:", e)
    else:
        update_display("Temp. Agua", "Conecte sensor")
        print("Conecte o DS18B20 em GP4 (resistor 4,7k em dados e 3V3).")

    time.sleep_ms(INTERVALO_LEITURA_MS)
