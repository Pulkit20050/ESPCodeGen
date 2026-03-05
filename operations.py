"""
operations.py - Comprehensive Operations Library
Maps natural language patterns to MicroPython code templates
50+ operations covering all common ESP32/Arduino use cases
"""

class OperationsLibrary:
    """
    Central library of all supported operations with code templates
    Each operation includes:
    - Natural language triggers
    - Required components
    - MicroPython code template
    - Required imports
    """
    
    def __init__(self):
        self.operations = self._load_all_operations()
    
    def _load_all_operations(self):
        """Load all operation definitions"""
        return {
            # ===================================================================
            # BASIC LED OPERATIONS
            # ===================================================================
            
            'led_on': {
                'triggers': ['turn on led', 'led on', 'enable led', 'activate led', 'light on'],
                'components': ['led'],
                'imports': ['from machine import Pin'],
                'setup': ['led = Pin({led_pin}, Pin.OUT)'],
                'template': 'led.value(1)  # Turn LED on',
            },
            
            'led_off': {
                'triggers': ['turn off led', 'led off', 'disable led', 'light off'],
                'components': ['led'],
                'imports': ['from machine import Pin'],
                'setup': ['led = Pin({led_pin}, Pin.OUT)'],
                'template': 'led.value(0)  # Turn LED off',
            },
            
            'led_blink_once': {
                'triggers': ['blink led once', 'flash led', 'blink led'],
                'components': ['led'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': ['led = Pin({led_pin}, Pin.OUT)'],
                'template': '''# Blink LED once
led.value(1)
time.sleep({delay})
led.value(0)''',
            },
            
            'led_blink_n_times': {
                'triggers': ['blink led times', 'flash led times', 'blink multiple'],
                'components': ['led'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': ['led = Pin({led_pin}, Pin.OUT)'],
                'template': '''# Blink LED {count} times
for i in range({count}):
    led.value(1)
    time.sleep({delay})
    led.value(0)
    time.sleep({delay})''',
            },
            
            'led_blink_forever': {
                'triggers': ['blink forever', 'keep blinking', 'blink continuously', 'blink until'],
                'components': ['led'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': ['led = Pin({led_pin}, Pin.OUT)'],
                'template': '''# Blink LED forever
while True:
    led.value(1)
    time.sleep({delay})
    led.value(0)
    time.sleep({delay})''',
            },
            
            'led_toggle': {
                'triggers': ['toggle led', 'switch led', 'flip led'],
                'components': ['led'],
                'imports': ['from machine import Pin'],
                'setup': ['led = Pin({led_pin}, Pin.OUT)'],
                'template': '''# Toggle LED state
led.value(not led.value())''',
            },
            
            'led_fade': {
                'triggers': ['fade led', 'dim led', 'brightness', 'pwm led'],
                'components': ['led', 'pwm'],
                'imports': ['from machine import Pin, PWM', 'import time'],
                'setup': ['led = PWM(Pin({led_pin}), freq=1000)'],
                'template': '''# Fade LED brightness
for duty in range(0, 1024, {step}):
    led.duty(duty)
    time.sleep({speed})
for duty in range(1023, -1, -{step}):
    led.duty(duty)
    time.sleep({speed})''',
            },
            
            # ===================================================================
            # BUTTON OPERATIONS
            # ===================================================================
            
            'button_read': {
                'triggers': ['read button', 'check button', 'button state'],
                'components': ['button'],
                'imports': ['from machine import Pin'],
                'setup': ['button = Pin({btn_pin}, Pin.IN, Pin.PULL_UP)'],
                'template': '''# Read button state
button_state = button.value()
print(f"Button state: {button_state}")''',
            },
            
            'button_wait_press': {
                'triggers': ['wait for button', 'wait button press', 'until button'],
                'components': ['button'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': ['button = Pin({btn_pin}, Pin.IN, Pin.PULL_UP)'],
                'template': '''# Wait for button press
while button.value() == 1:
    time.sleep(0.1)
print("Button pressed!")''',
            },
            
            'button_led_conditional': {
                'triggers': ['when button', 'if button', 'button pressed led'],
                'components': ['button', 'led'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': [
                    'button = Pin({btn_pin}, Pin.IN, Pin.PULL_UP)',
                    'led = Pin({led_pin}, Pin.OUT)'
                ],
                'template': '''# Control LED with button
while True:
    if button.value() == 0:  # Button pressed (active LOW)
        led.value(1)
    else:
        led.value(0)
    time.sleep(0.1)  # Debounce delay''',
            },
            
            'button_toggle_led': {
                'triggers': ['button toggle', 'press to toggle', 'toggle on press'],
                'components': ['button', 'led'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': [
                    'button = Pin({btn_pin}, Pin.IN, Pin.PULL_UP)',
                    'led = Pin({led_pin}, Pin.OUT)',
                    'last_state = 1'
                ],
                'template': '''# Toggle LED on button press
while True:
    current_state = button.value()
    if current_state == 0 and last_state == 1:  # Button pressed
        led.value(not led.value())
        time.sleep(0.3)  # Debounce
    last_state = current_state
    time.sleep(0.05)''',
            },
            
            # ===================================================================
            # BUZZER OPERATIONS
            # ===================================================================
            
            'buzzer_beep_once': {
                'triggers': ['beep once', 'single beep', 'make sound'],
                'components': ['buzzer'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': ['buzzer = Pin({buzzer_pin}, Pin.OUT)'],
                'template': '''# Beep buzzer once
buzzer.value(1)
time.sleep({duration})
buzzer.value(0)''',
            },
            
            'buzzer_beep_n_times': {
                'triggers': ['beep times', 'multiple beeps', 'beep several'],
                'components': ['buzzer'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': ['buzzer = Pin({buzzer_pin}, Pin.OUT)'],
                'template': '''# Beep buzzer {count} times
for i in range({count}):
    buzzer.value(1)
    time.sleep({duration})
    buzzer.value(0)
    time.sleep({delay})''',
            },
            
            'buzzer_tone': {
                'triggers': ['play tone', 'buzzer frequency', 'tone buzzer'],
                'components': ['buzzer'],
                'imports': ['from machine import Pin, PWM', 'import time'],
                'setup': ['buzzer = PWM(Pin({buzzer_pin}), freq={freq}, duty=512)'],
                'template': '''# Play tone on buzzer
buzzer.duty(512)
time.sleep({duration})
buzzer.duty(0)''',
            },
            
            'buzzer_alarm': {
                'triggers': ['alarm sound', 'alert sound', 'siren'],
                'components': ['buzzer'],
                'imports': ['from machine import Pin, PWM', 'import time'],
                'setup': ['buzzer = PWM(Pin({buzzer_pin}))'],
                'template': '''# Alarm sound pattern
frequencies = [1000, 1500, 2000, 1500]
for freq in frequencies:
    buzzer.freq(freq)
    buzzer.duty(512)
    time.sleep(0.2)
buzzer.duty(0)''',
            },
            
            # ===================================================================
            # SERVO OPERATIONS
            # ===================================================================
            
            'servo_set_angle': {
                'triggers': ['rotate servo', 'move servo', 'servo angle', 'position servo'],
                'components': ['servo'],
                'imports': ['from machine import Pin, PWM', 'import time'],
                'setup': ['servo = PWM(Pin({servo_pin}), freq=50)'],
                'template': '''# Set servo to {angle} degrees
def set_angle(angle):
    duty = int((angle / 180) * 102 + 26)
    servo.duty(duty)

set_angle({angle})
time.sleep(1)''',
            },
            
            'servo_sweep': {
                'triggers': ['sweep servo', 'servo sweep', 'back and forth'],
                'components': ['servo'],
                'imports': ['from machine import Pin, PWM', 'import time'],
                'setup': ['servo = PWM(Pin({servo_pin}), freq=50)'],
                'template': '''# Sweep servo back and forth
def set_angle(angle):
    duty = int((angle / 180) * 102 + 26)
    servo.duty(duty)

for angle in range(0, 181, 10):
    set_angle(angle)
    time.sleep(0.05)
for angle in range(180, -1, -10):
    set_angle(angle)
    time.sleep(0.05)''',
            },
            
            # ===================================================================
            # DHT SENSOR OPERATIONS
            # ===================================================================
            
            'dht_read_temp_hum': {
                'triggers': ['read temperature humidity', 'dht sensor', 'measure temp'],
                'components': ['dht'],
                'imports': ['from dht import DHT22', 'from machine import Pin'],
                'setup': ['sensor = DHT22(Pin({dht_pin}))'],
                'template': '''# Read temperature and humidity
sensor.measure()
temperature = sensor.temperature()
humidity = sensor.humidity()
print(f"Temperature: {temperature}°C")
print(f"Humidity: {humidity}%")''',
            },
            
            'dht_continuous_read': {
                'triggers': ['monitor temperature', 'continuous read', 'keep reading'],
                'components': ['dht'],
                'imports': ['from dht import DHT22', 'from machine import Pin', 'import time'],
                'setup': ['sensor = DHT22(Pin({dht_pin}))'],
                'template': '''# Continuously read temperature and humidity
while True:
    try:
        sensor.measure()
        temp = sensor.temperature()
        hum = sensor.humidity()
        print(f"Temp: {temp}°C, Humidity: {hum}%")
    except OSError:
        print("Sensor read error")
    time.sleep({period})''',
            },
            
            'dht_threshold_alert': {
                'triggers': ['temperature above', 'temperature threshold', 'if temp greater'],
                'components': ['dht', 'led'],
                'imports': ['from dht import DHT22', 'from machine import Pin', 'import time'],
                'setup': [
                    'sensor = DHT22(Pin({dht_pin}))',
                    'led = Pin({led_pin}, Pin.OUT)'
                ],
                'template': '''# Alert if temperature exceeds threshold
while True:
    try:
        sensor.measure()
        temp = sensor.temperature()
        if temp > {threshold}:
            led.value(1)
            print(f"HIGH TEMP: {temp}°C")
        else:
            led.value(0)
    except OSError:
        pass
    time.sleep(2)''',
            },
            
            # ===================================================================
            # ULTRASONIC SENSOR OPERATIONS
            # ===================================================================
            
            'ultrasonic_measure_distance': {
                'triggers': ['measure distance', 'ultrasonic sensor', 'read distance', 'check distance'],
                'components': ['ultrasonic'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': [
                    'trig = Pin({trig_pin}, Pin.OUT)',
                    'echo = Pin({echo_pin}, Pin.IN)'
                ],
                'template': '''# Measure distance with HC-SR04
def measure_distance():
    trig.off()
    time.sleep_us(2)
    trig.on()
    time.sleep_us(10)
    trig.off()
    
    while echo.value() == 0:
        pulse_start = time.ticks_us()
    while echo.value() == 1:
        pulse_end = time.ticks_us()
    
    duration = time.ticks_diff(pulse_end, pulse_start)
    distance = (duration * 0.0343) / 2
    return distance

distance = measure_distance()
print(f"Distance: {distance:.1f} cm")''',
            },
            
            'ultrasonic_proximity_alert': {
                'triggers': ['proximity alert', 'distance warning', 'close object'],
                'components': ['ultrasonic', 'buzzer'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': [
                    'trig = Pin({trig_pin}, Pin.OUT)',
                    'echo = Pin({echo_pin}, Pin.IN)',
                    'buzzer = Pin({buzzer_pin}, Pin.OUT)'
                ],
                'template': '''# Proximity alert system
def measure_distance():
    trig.off()
    time.sleep_us(2)
    trig.on()
    time.sleep_us(10)
    trig.off()
    while echo.value() == 0:
        pulse_start = time.ticks_us()
    while echo.value() == 1:
        pulse_end = time.ticks_us()
    duration = time.ticks_diff(pulse_end, pulse_start)
    return (duration * 0.0343) / 2

while True:
    dist = measure_distance()
    if dist < 20:  # Less than 20cm
        buzzer.value(1)
        time.sleep(0.1)
        buzzer.value(0)
    time.sleep(0.3)''',
            },
            
            # ===================================================================
            # PIR MOTION SENSOR OPERATIONS
            # ===================================================================
            
            'pir_detect_motion': {
                'triggers': ['detect motion', 'motion sensor', 'pir sensor', 'check motion'],
                'components': ['pir'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': ['pir = Pin({pir_pin}, Pin.IN)'],
                'template': '''# Detect motion
while True:
    if pir.value() == 1:
        print("Motion detected!")
        time.sleep(1)
    time.sleep(0.1)''',
            },
            
            'pir_motion_led': {
                'triggers': ['motion turn on led', 'led when motion', 'motion activated'],
                'components': ['pir', 'led'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': [
                    'pir = Pin({pir_pin}, Pin.IN)',
                    'led = Pin({led_pin}, Pin.OUT)'
                ],
                'template': '''# Turn on LED when motion detected
while True:
    if pir.value() == 1:
        led.value(1)
        print("Motion detected!")
        time.sleep(5)  # LED stays on for 5 seconds
        led.value(0)
    time.sleep(0.1)''',
            },
            
            'pir_motion_relay': {
                'triggers': ['motion relay', 'turn on relay motion', 'relay when motion'],
                'components': ['pir', 'relay'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': [
                    'pir = Pin({pir_pin}, Pin.IN)',
                    'relay = Pin({relay_pin}, Pin.OUT)'
                ],
                'template': '''# Activate relay when motion detected
while True:
    if pir.value() == 1:
        relay.value(1)
        print("Motion - Relay ON")
        time.sleep(10)
        relay.value(0)
    time.sleep(0.5)''',
            },
            
            # ===================================================================
            # RELAY OPERATIONS
            # ===================================================================
            
            'relay_on': {
                'triggers': ['turn on relay', 'activate relay', 'relay on'],
                'components': ['relay'],
                'imports': ['from machine import Pin'],
                'setup': ['relay = Pin({relay_pin}, Pin.OUT)'],
                'template': 'relay.value(1)  # Activate relay',
            },
            
            'relay_off': {
                'triggers': ['turn off relay', 'deactivate relay', 'relay off'],
                'components': ['relay'],
                'imports': ['from machine import Pin'],
                'setup': ['relay = Pin({relay_pin}, Pin.OUT)'],
                'template': 'relay.value(0)  # Deactivate relay',
            },
            
            'relay_timed': {
                'triggers': ['relay for seconds', 'timed relay', 'relay duration'],
                'components': ['relay'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': ['relay = Pin({relay_pin}, Pin.OUT)'],
                'template': '''# Turn on relay for {duration} seconds
relay.value(1)
time.sleep({duration})
relay.value(0)''',
            },
            
            # ===================================================================
            # OLED DISPLAY OPERATIONS
            # ===================================================================
            
            'oled_display_text': {
                'triggers': ['display text', 'show text', 'oled text', 'print on oled'],
                'components': ['oled'],
                'imports': ['from machine import I2C, Pin', 'from ssd1306 import SSD1306_I2C'],
                'setup': [
                    'i2c = I2C(scl=Pin({i2c_scl}), sda=Pin({i2c_sda}))',
                    'oled = SSD1306_I2C(128, 64, i2c)'
                ],
                'template': '''# Display text on OLED
oled.fill(0)
oled.text("{text}", 0, 0)
oled.show()''',
            },
            
            'oled_display_sensor': {
                'triggers': ['display sensor', 'show temperature', 'oled sensor data'],
                'components': ['oled', 'dht'],
                'imports': [
                    'from machine import I2C, Pin',
                    'from ssd1306 import SSD1306_I2C',
                    'from dht import DHT22',
                    'import time'
                ],
                'setup': [
                    'i2c = I2C(scl=Pin({i2c_scl}), sda=Pin({i2c_sda}))',
                    'oled = SSD1306_I2C(128, 64, i2c)',
                    'sensor = DHT22(Pin({dht_pin}))'
                ],
                'template': '''# Display sensor data on OLED
while True:
    sensor.measure()
    temp = sensor.temperature()
    hum = sensor.humidity()
    
    oled.fill(0)
    oled.text("Temp: " + str(temp) + "C", 0, 0)
    oled.text("Humidity: " + str(hum) + "%", 0, 20)
    oled.show()
    time.sleep(2)''',
            },
            
            'oled_clear': {
                'triggers': ['clear oled', 'blank display', 'clear screen'],
                'components': ['oled'],
                'imports': ['from machine import I2C, Pin', 'from ssd1306 import SSD1306_I2C'],
                'setup': [
                    'i2c = I2C(scl=Pin({i2c_scl}), sda=Pin({i2c_sda}))',
                    'oled = SSD1306_I2C(128, 64, i2c)'
                ],
                'template': '''# Clear OLED display
oled.fill(0)
oled.show()''',
            },
            
            # ===================================================================
            # MOTOR OPERATIONS
            # ===================================================================
            
            'motor_forward': {
                'triggers': ['motor forward', 'drive forward', 'spin motor'],
                'components': ['motor'],
                'imports': ['from machine import Pin, PWM'],
                'setup': [
                    'motor_in1 = Pin({in1_pin}, Pin.OUT)',
                    'motor_in2 = Pin({in2_pin}, Pin.OUT)',
                    'motor_en = PWM(Pin({en_pin}), freq=1000)'
                ],
                'template': '''# Drive motor forward
motor_in1.value(1)
motor_in2.value(0)
motor_en.duty(512)  # Half speed''',
            },
            
            'motor_backward': {
                'triggers': ['motor backward', 'reverse motor', 'motor back'],
                'components': ['motor'],
                'imports': ['from machine import Pin, PWM'],
                'setup': [
                    'motor_in1 = Pin({in1_pin}, Pin.OUT)',
                    'motor_in2 = Pin({in2_pin}, Pin.OUT)',
                    'motor_en = PWM(Pin({en_pin}), freq=1000)'
                ],
                'template': '''# Drive motor backward
motor_in1.value(0)
motor_in2.value(1)
motor_en.duty(512)  # Half speed''',
            },
            
            'motor_stop': {
                'triggers': ['stop motor', 'motor stop', 'halt motor'],
                'components': ['motor'],
                'imports': ['from machine import Pin, PWM'],
                'setup': [
                    'motor_in1 = Pin({in1_pin}, Pin.OUT)',
                    'motor_in2 = Pin({in2_pin}, Pin.OUT)',
                    'motor_en = PWM(Pin({en_pin}), freq=1000)'
                ],
                'template': '''# Stop motor
motor_in1.value(0)
motor_in2.value(0)
motor_en.duty(0)''',
            },
            
            # ===================================================================
            # WIFI OPERATIONS
            # ===================================================================
            
            'wifi_connect': {
                'triggers': ['connect wifi', 'join network', 'wifi connection'],
                'components': ['wifi'],
                'imports': ['import network', 'import time'],
                'setup': [],
                'template': '''# Connect to WiFi
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect("{ssid}", "{password}")

print("Connecting to WiFi...")
while not wlan.isconnected():
    time.sleep(1)
    print(".", end="")

print(f"\\nConnected! IP: {wlan.ifconfig()[0]}")''',
            },
            
            'wifi_scan': {
                'triggers': ['scan wifi', 'list networks', 'available networks'],
                'components': ['wifi'],
                'imports': ['import network'],
                'setup': [],
                'template': '''# Scan WiFi networks
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
networks = wlan.scan()

print("Available networks:")
for net in networks:
    ssid = net[0].decode()
    print(f"  - {ssid}")''',
            },
            
            # ===================================================================
            # HTTP OPERATIONS
            # ===================================================================
            
            'http_get_request': {
                'triggers': ['http get', 'web request', 'api call', 'fetch data'],
                'components': ['http', 'wifi'],
                'imports': ['import urequests'],
                'setup': [],
                'template': '''# Make HTTP GET request
response = urequests.get("{url}")
print(f"Status: {response.status_code}")
print(f"Data: {response.text}")
response.close()''',
            },
            
            'http_post_request': {
                'triggers': ['http post', 'send data', 'post request'],
                'components': ['http', 'wifi'],
                'imports': ['import urequests'],
                'setup': [],
                'template': '''# Make HTTP POST request
data = {{"sensor": "value"}}
response = urequests.post("{url}", json=data)
print(f"Status: {response.status_code}")
response.close()''',
            },
            
            # ===================================================================
            # MQTT OPERATIONS
            # ===================================================================
            
            'mqtt_publish': {
                'triggers': ['mqtt publish', 'send mqtt', 'publish message'],
                'components': ['mqtt', 'wifi'],
                'imports': ['from umqtt.simple import MQTTClient'],
                'setup': [
                    'client = MQTTClient("{client_id}", "{broker}")',
                    'client.connect()'
                ],
                'template': '''# Publish MQTT message
client.publish(b"{topic}", b"{message}")
print("Message published")''',
            },
            
            'mqtt_subscribe': {
                'triggers': ['mqtt subscribe', 'listen mqtt', 'receive mqtt'],
                'components': ['mqtt', 'wifi'],
                'imports': ['from umqtt.simple import MQTTClient'],
                'setup': [],
                'template': '''# Subscribe to MQTT topic
def callback(topic, msg):
    print(f"Received: {msg.decode()}")

client = MQTTClient("{client_id}", "{broker}")
client.set_callback(callback)
client.connect()
client.subscribe(b"{topic}")

while True:
    client.check_msg()
    time.sleep(0.1)''',
            },
            
            # ===================================================================
            # WEB SERVER OPERATIONS
            # ===================================================================
            
            'web_server_basic': {
                'triggers': ['web server', 'host server', 'http server', 'serve webpage'],
                'components': ['server', 'wifi'],
                'imports': ['import socket'],
                'setup': [],
                'template': '''# Start basic web server
def web_page():
    html = """<html><body>
    <h1>ESP32 Web Server</h1>
    <p>Hello from ESP32!</p>
    </body></html>"""
    return html

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('', 80))
s.listen(5)
print("Web server started on port 80")

while True:
    conn, addr = s.accept()
    request = conn.recv(1024)
    response = web_page()
    conn.send('HTTP/1.1 200 OK\\n')
    conn.send('Content-Type: text/html\\n')
    conn.send('Connection: close\\n\\n')
    conn.sendall(response)
    conn.close()''',
            },
            
            # ===================================================================
            # ADVANCED PATTERNS
            # ===================================================================
            
            'function_definition': {
                'triggers': ['define function', 'create function', 'make function'],
                'components': [],
                'imports': [],
                'setup': [],
                'template': '''# Define custom function
def {function_name}():
    """Custom function"""
    {body}''',
            },
            
            'while_loop': {
                'triggers': ['while loop', 'loop while', 'repeat while'],
                'components': [],
                'imports': [],
                'setup': [],
                'template': '''# While loop
while {condition}:
    {action}''',
            },
            
            'for_loop': {
                'triggers': ['for loop', 'loop for', 'iterate'],
                'components': [],
                'imports': [],
                'setup': [],
                'template': '''# For loop
for i in range({count}):
    {action}''',
            },
            
            'if_conditional': {
                'triggers': ['if statement', 'conditional', 'check if'],
                'components': [],
                'imports': [],
                'setup': [],
                'template': '''# Conditional statement
if {condition}:
    {action}''',
            },
            
            'deep_sleep': {
                'triggers': ['deep sleep', 'sleep mode', 'power save', 'hibernate'],
                'components': [],
                'imports': ['from machine import deepsleep'],
                'setup': [],
                'template': '''# Enter deep sleep
print("Going to sleep...")
deepsleep({duration} * 1000)  # milliseconds''',
            },
            
            'timer_periodic': {
                'triggers': ['timer', 'periodic task', 'every second', 'schedule'],
                'components': ['timer'],
                'imports': ['from machine import Timer'],
                'setup': [],
                'template': '''# Periodic timer
def callback(timer):
    {action}

timer = Timer(0)
timer.init(period={period}, mode=Timer.PERIODIC, callback=callback)''',
            },
            
            'adc_read': {
                'triggers': ['read analog', 'adc read', 'analog input', 'read voltage'],
                'components': ['adc'],
                'imports': ['from machine import ADC, Pin'],
                'setup': [
                    'adc = ADC(Pin(34))',
                    'adc.atten(ADC.ATTN_11DB)'
                ],
                'template': '''# Read analog value
value = adc.read()  # 0-4095
voltage = value * 3.3 / 4095
print(f"ADC Value: {value}, Voltage: {voltage:.2f}V")''',
            },
            
            # ===================================================================
            # SENSOR DATA LOGGING
            # ===================================================================
            
            'log_sensor_data': {
                'triggers': ['log data', 'save data', 'record data', 'data logging'],
                'components': ['dht'],
                'imports': ['from dht import DHT22', 'from machine import Pin', 'import time'],
                'setup': ['sensor = DHT22(Pin({dht_pin}))'],
                'template': '''# Log sensor data to file
while True:
    sensor.measure()
    temp = sensor.temperature()
    hum = sensor.humidity()
    timestamp = time.time()
    
    with open('sensor_log.txt', 'a') as f:
        f.write(f"{timestamp},{temp},{hum}\\n")
    
    print(f"Logged: {temp}°C, {hum}%")
    time.sleep(60)  # Log every minute''',
            },
            
            # ===================================================================
            # RGB LED OPERATIONS
            # ===================================================================
            
            'rgb_set_color': {
                'triggers': ['rgb color', 'set color', 'rgb led', 'change color'],
                'components': ['led'],
                'imports': ['from machine import Pin, PWM'],
                'setup': [
                    'red = PWM(Pin(25), freq=1000)',
                    'green = PWM(Pin(26), freq=1000)',
                    'blue = PWM(Pin(27), freq=1000)'
                ],
                'template': '''# Set RGB LED color
red.duty(512)    # 0-1023
green.duty(0)
blue.duty(1023)''',
            },
            
            'rgb_rainbow': {
                'triggers': ['rainbow', 'color cycle', 'rgb cycle'],
                'components': ['led'],
                'imports': ['from machine import Pin, PWM', 'import time'],
                'setup': [
                    'red = PWM(Pin(25), freq=1000)',
                    'green = PWM(Pin(26), freq=1000)',
                    'blue = PWM(Pin(27), freq=1000)'
                ],
                'template': '''# Rainbow color cycle
colors = [
    (1023, 0, 0),      # Red
    (1023, 512, 0),    # Orange
    (1023, 1023, 0),   # Yellow
    (0, 1023, 0),      # Green
    (0, 0, 1023),      # Blue
    (512, 0, 1023),    # Purple
]

while True:
    for r, g, b in colors:
        red.duty(r)
        green.duty(g)
        blue.duty(b)
        time.sleep(1)''',
            },
            
            # ===================================================================
            # SOIL MOISTURE OPERATIONS
            # ===================================================================
            
            'soil_moisture_read': {
                'triggers': ['soil moisture', 'check soil', 'plant sensor', 'moisture level'],
                'components': ['soil'],
                'imports': ['from machine import ADC, Pin'],
                'setup': ['soil = ADC(Pin(35))', 'soil.atten(ADC.ATTN_11DB)'],
                'template': '''# Read soil moisture
moisture = soil.read()
percentage = (moisture / 4095) * 100
print(f"Soil Moisture: {percentage:.1f}%")

if moisture < 1000:
    print("Soil is dry - needs water!")
elif moisture > 3000:
    print("Soil is wet")
else:
    print("Soil moisture is good")''',
            },
            
            'soil_auto_water': {
                'triggers': ['auto water', 'automatic watering', 'water plant'],
                'components': ['soil', 'relay'],
                'imports': ['from machine import ADC, Pin', 'import time'],
                'setup': [
                    'soil = ADC(Pin(35))',
                    'soil.atten(ADC.ATTN_11DB)',
                    'pump = Pin({relay_pin}, Pin.OUT)'
                ],
                'template': '''# Automatic watering system
DRY_THRESHOLD = 1500

while True:
    moisture = soil.read()
    print(f"Moisture: {moisture}")
    
    if moisture < DRY_THRESHOLD:
        print("Watering plant...")
        pump.value(1)
        time.sleep(5)  # Water for 5 seconds
        pump.value(0)
        time.sleep(3600)  # Wait 1 hour
    
    time.sleep(300)  # Check every 5 minutes''',
            },
            
            # ===================================================================
            # LDR LIGHT SENSOR OPERATIONS
            # ===================================================================
            
            'ldr_read_light': {
                'triggers': ['read light', 'light level', 'brightness sensor', 'ldr'],
                'components': ['ldr'],
                'imports': ['from machine import ADC, Pin'],
                'setup': ['ldr = ADC(Pin(34))', 'ldr.atten(ADC.ATTN_11DB)'],
                'template': '''# Read light level
light_level = ldr.read()
print(f"Light Level: {light_level}")

if light_level < 500:
    print("Dark")
elif light_level < 2000:
    print("Dim")
else:
    print("Bright")''',
            },
            
            'ldr_auto_light': {
                'triggers': ['automatic light', 'night light', 'auto led'],
                'components': ['ldr', 'led'],
                'imports': ['from machine import ADC, Pin', 'import time'],
                'setup': [
                    'ldr = ADC(Pin(34))',
                    'ldr.atten(ADC.ATTN_11DB)',
                    'led = Pin({led_pin}, Pin.OUT)'
                ],
                'template': '''# Automatic night light
DARK_THRESHOLD = 1000

while True:
    light_level = ldr.read()
    
    if light_level < DARK_THRESHOLD:
        led.value(1)  # Turn on in dark
        print("Dark - LED ON")
    else:
        led.value(0)  # Turn off in light
        print("Bright - LED OFF")
    
    time.sleep(1)''',
            },
            
            # ===================================================================
            # INTERRUPT OPERATIONS
            # ===================================================================
            
            'button_interrupt': {
                'triggers': ['button interrupt', 'irq button', 'callback button'],
                'components': ['button'],
                'imports': ['from machine import Pin'],
                'setup': ['button = Pin({btn_pin}, Pin.IN, Pin.PULL_UP)'],
                'template': '''# Button interrupt handler
def button_callback(pin):
    print("Button pressed!")

button.irq(trigger=Pin.IRQ_FALLING, handler=button_callback)

print("Interrupt set up. Press button...")
while True:
    pass  # Main loop does nothing, interrupt handles button''',
            },
            
            # ===================================================================
            # TOUCH SENSOR OPERATIONS
            # ===================================================================
            
            'touch_sensor_read': {
                'triggers': ['touch sensor', 'capacitive touch', 'touch pad'],
                'components': [],
                'imports': ['from machine import Pin, TouchPad', 'import time'],
                'setup': ['touch = TouchPad(Pin(4))'],
                'template': '''# Read touch sensor
TOUCH_THRESHOLD = 300

while True:
    value = touch.read()
    
    if value < TOUCH_THRESHOLD:
        print("Touched!")
        time.sleep(0.5)
    
    time.sleep(0.1)''',
            },
            
            # ===================================================================
            # NEOPIXEL LED OPERATIONS
            # ===================================================================
            
            'neopixel_set_color': {
                'triggers': ['neopixel', 'ws2812', 'led strip', 'addressable led'],
                'components': [],
                'imports': ['from machine import Pin', 'from neopixel import NeoPixel'],
                'setup': ['np = NeoPixel(Pin(4), 8)'],
                'template': '''# Control NeoPixel LED strip
# Set all LEDs to red
for i in range(8):
    np[i] = (255, 0, 0)
np.write()''',
            },
            
            'neopixel_rainbow': {
                'triggers': ['neopixel rainbow', 'led strip rainbow', 'color wave'],
                'components': [],
                'imports': ['from machine import Pin', 'from neopixel import NeoPixel', 'import time'],
                'setup': ['np = NeoPixel(Pin(4), 8)'],
                'template': '''# Rainbow effect on NeoPixel strip
def wheel(pos):
    if pos < 85:
        return (pos * 3, 255 - pos * 3, 0)
    elif pos < 170:
        pos -= 85
        return (255 - pos * 3, 0, pos * 3)
    else:
        pos -= 170
        return (0, pos * 3, 255 - pos * 3)

while True:
    for j in range(255):
        for i in range(8):
            np[i] = wheel((i * 32 + j) & 255)
        np.write()
        time.sleep(0.05)''',
            },
            
            # ===================================================================
            # WATCHDOG TIMER
            # ===================================================================
            
            'watchdog_enable': {
                'triggers': ['watchdog', 'wdt', 'auto reset', 'crash protection'],
                'components': [],
                'imports': ['from machine import WDT'],
                'setup': [],
                'template': '''# Enable watchdog timer
wdt = WDT(timeout=5000)  # 5 second timeout

while True:
    # Do work
    print("Working...")
    wdt.feed()  # Reset watchdog
    time.sleep(1)''',
            },
            
            # ===================================================================
            # SD CARD OPERATIONS
            # ===================================================================
            
            'sd_card_write': {
                'triggers': ['sd card', 'save to sd', 'sd storage', 'write sd'],
                'components': [],
                'imports': ['from machine import SDCard', 'import os'],
                'setup': [
                    'sd = SDCard(slot=2)',
                    "os.mount(sd, '/sd')"
                ],
                'template': '''# Write to SD card
with open('/sd/data.txt', 'w') as f:
    f.write('Hello from ESP32!\\n')
    f.write('Sensor data logged\\n')

print("Data written to SD card")''',
            },
            
            # ===================================================================
            # RTC OPERATIONS
            # ===================================================================
            
            'rtc_set_time': {
                'triggers': ['set time', 'rtc', 'real time clock', 'set date'],
                'components': [],
                'imports': ['from machine import RTC'],
                'setup': ['rtc = RTC()'],
                'template': '''# Set RTC time
# Format: (year, month, day, weekday, hour, minute, second, subseconds)
rtc.datetime((2024, 1, 1, 0, 12, 0, 0, 0))
print(f"Time set: {rtc.datetime()}")''',
            },
            
            'rtc_read_time': {
                'triggers': ['get time', 'read time', 'current time', 'check time'],
                'components': [],
                'imports': ['from machine import RTC'],
                'setup': ['rtc = RTC()'],
                'template': '''# Read current time
dt = rtc.datetime()
year, month, day, weekday, hour, minute, second, subsecond = dt
print(f"Date: {year}-{month:02d}-{day:02d}")
print(f"Time: {hour:02d}:{minute:02d}:{second:02d}")''',
            },
            
            # ===================================================================
            # COMPLEX COMPOSITE OPERATIONS
            # ===================================================================
            
            'smart_thermostat': {
                'triggers': ['smart thermostat', 'temperature control', 'climate control'],
                'components': ['dht', 'relay'],
                'imports': ['from dht import DHT22', 'from machine import Pin', 'import time'],
                'setup': [
                    'sensor = DHT22(Pin({dht_pin}))',
                    'heater = Pin({relay_pin}, Pin.OUT)'
                ],
                'template': '''# Smart thermostat
TARGET_TEMP = 22.0
HYSTERESIS = 1.0

while True:
    sensor.measure()
    temp = sensor.temperature()
    print(f"Current temp: {temp}°C")
    
    if temp < TARGET_TEMP - HYSTERESIS:
        heater.value(1)
        print("Heater ON")
    elif temp > TARGET_TEMP + HYSTERESIS:
        heater.value(0)
        print("Heater OFF")
    
    time.sleep(10)''',
            },
            
            'parking_sensor': {
                'triggers': ['parking sensor', 'distance alarm', 'proximity warning'],
                'components': ['ultrasonic', 'buzzer'],
                'imports': ['from machine import Pin, PWM', 'import time'],
                'setup': [
                    'trig = Pin({trig_pin}, Pin.OUT)',
                    'echo = Pin({echo_pin}, Pin.IN)',
                    'buzzer = PWM(Pin({buzzer_pin}))'
                ],
                'template': '''# Parking sensor with beeping
def measure_distance():
    trig.off()
    time.sleep_us(2)
    trig.on()
    time.sleep_us(10)
    trig.off()
    while echo.value() == 0:
        pulse_start = time.ticks_us()
    while echo.value() == 1:
        pulse_end = time.ticks_us()
    duration = time.ticks_diff(pulse_end, pulse_start)
    return (duration * 0.0343) / 2

while True:
    dist = measure_distance()
    print(f"Distance: {dist:.1f} cm")
    
    if dist < 10:
        buzzer.freq(2000)
        buzzer.duty(512)
        time.sleep(0.1)
        buzzer.duty(0)
        time.sleep(0.1)
    elif dist < 30:
        buzzer.freq(1000)
        buzzer.duty(512)
        time.sleep(0.3)
        buzzer.duty(0)
        time.sleep(0.3)
    else:
        buzzer.duty(0)
        time.sleep(0.5)''',
            },
            
            'iot_weather_station': {
                'triggers': ['weather station', 'iot weather', 'cloud weather'],
                'components': ['dht', 'wifi', 'http'],
                'imports': [
                    'from dht import DHT22',
                    'from machine import Pin',
                    'import network',
                    'import urequests',
                    'import time'
                ],
                'setup': [
                    'sensor = DHT22(Pin({dht_pin}))',
                    'wlan = network.WLAN(network.STA_IF)',
                    'wlan.active(True)'
                ],
                'template': '''# IoT Weather Station
# Connect to WiFi
wlan.connect("{ssid}", "{password}")
while not wlan.isconnected():
    time.sleep(1)
print("Connected to WiFi")

# Read and send data
while True:
    sensor.measure()
    temp = sensor.temperature()
    hum = sensor.humidity()
    
    data = {{
        "temperature": temp,
        "humidity": hum,
        "location": "ESP32"
    }}
    
    try:
        response = urequests.post("{url}", json=data)
        print(f"Data sent: {temp}°C, {hum}%")
        response.close()
    except Exception as e:
        print(f"Error: {e}")
    
    time.sleep(300)  # Send every 5 minutes''',
            },
            
            'security_alarm': {
                'triggers': ['security alarm', 'intruder alarm', 'motion alarm'],
                'components': ['pir', 'buzzer', 'led'],
                'imports': ['from machine import Pin', 'import time'],
                'setup': [
                    'pir = Pin({pir_pin}, Pin.IN)',
                    'buzzer = Pin({buzzer_pin}, Pin.OUT)',
                    'led = Pin({led_pin}, Pin.OUT)',
                    'armed = True'
                ],
                'template': '''# Security alarm system
print("Security system armed")

while True:
    if armed and pir.value() == 1:
        print("⚠️  INTRUDER DETECTED!")
        
        # Alarm sequence
        for _ in range(10):
            led.value(1)
            buzzer.value(1)
            time.sleep(0.2)
            led.value(0)
            buzzer.value(0)
            time.sleep(0.2)
        
        time.sleep(5)  # Cooldown
    
    time.sleep(0.1)''',
            },
        }
    
    def get_all_operations(self):
        """Return all operation names"""
        return self.operations
    
    def find_operations_by_trigger(self, text):
        """Find operations that match the given text"""
        matches = []
        text_lower = text.lower()
        
        for op_name, op_data in self.operations.items():
            for trigger in op_data['triggers']:
                if trigger in text_lower:
                    matches.append((op_name, op_data))
                    break
        
        return matches
    
    def get_operation(self, op_name):
        """Get a specific operation by name"""
        return self.operations.get(op_name)