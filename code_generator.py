"""
advanced_code_generator.py - Multi-Variation MicroPython Code Generator
Generates multiple valid interpretations of the same command
"""

from typing import Dict, List, Tuple


class MicroPythonCodeGenerator:
    """
    Generates multiple code variations based on different interpretations
    of the natural language command
    """
    
    def __init__(self):
        self.default_pins = {
            'led': 2,
            'button': 0,
            'buzzer': 4,
            'servo': 5,
            'relay': 12,
            'dht': 4,
            'trig': 5,
            'echo': 18,
            'pir': 13,
            'ldr': 34,
            'i2c_scl': 22,
            'i2c_sda': 21,
        }
    
    def generate_all_variations(self, parsed: Dict) -> List[Dict]:
        """
        Generate all possible code variations based on interpretations
        """
        variations = []
        
        for interpretation in parsed['variations']:
            approach = interpretation['approach']
            
            if approach == 'nested_sync':
                code = self._generate_synchronized(parsed)
            elif approach == 'sequential':
                code = self._generate_sequential(parsed)
            elif approach == 'modular':
                code = self._generate_modular(parsed)
            elif approach == 'conditional_loop':
                code = self._generate_conditional_loop(parsed)
            elif approach == 'interrupt':
                code = self._generate_interrupt(parsed)
            elif approach == 'infinite_loop':
                code = self._generate_infinite_loop(parsed)
            elif approach == 'loop_with_break':
                code = self._generate_loop_with_break(parsed)
            else:
                code = self._generate_simple(parsed)
            
            variations.append({
                'name': interpretation['name'],
                'description': interpretation['description'],
                'code': code,
                'approach': approach
            })
        
        return variations
    
    def _header(self) -> str:
        """Standard header for all generated code"""
        return """# Generated MicroPython Code for ESP32
# Upload this code to your ESP32 board using Thonny, ampy, or esptool
# Console output can be viewed via USB serial connection

"""
    
    def _get_imports(self, parsed: Dict, include_time: bool = True) -> str:
        """Generate necessary imports based on components"""
        imports = ['from machine import Pin']
        
        if include_time or parsed['timing'].get('count') or parsed['timing'].get('duration'):
            imports.append('import time')
        
        components = parsed['components']
        
        if 'dht' in components:
            imports.append('from dht import DHT22')
        
        if 'oled' in components:
            imports.append('from machine import I2C')
            imports.append('from ssd1306 import SSD1306_I2C')
        
        if 'servo' in components:
            imports.append('from machine import PWM')
        
        if 'ultrasonic' in components:
            pass  # Already have Pin and time
        
        return '\n'.join(imports) + '\n\n'
    
    def _get_pin_setup(self, parsed: Dict) -> str:
        """Generate pin configuration code"""
        setup = "# Pin Configuration\n"
        components = parsed['components']
        
        if 'led' in components:
            setup += f"led = Pin({self.default_pins['led']}, Pin.OUT)\n"
        
        if 'button' in components:
            setup += f"button = Pin({self.default_pins['button']}, Pin.IN, Pin.PULL_UP)\n"
        
        if 'buzzer' in components:
            setup += f"buzzer = Pin({self.default_pins['buzzer']}, Pin.OUT)\n"
        
        if 'relay' in components:
            setup += f"relay = Pin({self.default_pins['relay']}, Pin.OUT)\n"
        
        if 'dht' in components:
            setup += f"sensor = DHT22(Pin({self.default_pins['dht']}))\n"
        
        if 'pir' in components:
            setup += f"pir = Pin({self.default_pins['pir']}, Pin.IN)\n"
        
        if 'ultrasonic' in components:
            setup += f"trig = Pin({self.default_pins['trig']}, Pin.OUT)\n"
            setup += f"echo = Pin({self.default_pins['echo']}, Pin.IN)\n"
        
        if 'oled' in components:
            setup += f"i2c = I2C(scl=Pin({self.default_pins['i2c_scl']}), sda=Pin({self.default_pins['i2c_sda']}))\n"
            setup += "oled = SSD1306_I2C(128, 64, i2c)\n"
        
        return setup + "\n"
    
    def _generate_synchronized(self, parsed: Dict) -> str:
        """
        Generate code where actions happen simultaneously
        Example: "Blink LED and every time it blinks ring buzzer"
        Both LED and buzzer act together in each iteration
        """
        code = self._header()
        code += self._get_imports(parsed)
        code += self._get_pin_setup(parsed)
        
        count = parsed['timing'].get('count', 3)
        delay = parsed['timing'].get('delay', 0.5)
        
        code += "# Main Code - Synchronized Execution\n"
        code += "# LED and buzzer act together at the same time\n\n"
        code += "print('Starting synchronized actions...')\n"
        code += f"for i in range({count}):\n"
        code += f"    print(f'Cycle {{i+1}}/{count}')\n"
        code += "    \n"
        
        if 'led' in parsed['components']:
            code += "    # Turn on LED\n"
            code += "    led.value(1)\n"
        
        if 'buzzer' in parsed['components']:
            code += "    # Turn on buzzer at the same time\n"
            code += "    buzzer.value(1)\n"
        
        code += f"    time.sleep({delay})\n"
        code += "    \n"
        
        if 'led' in parsed['components']:
            code += "    # Turn off LED\n"
            code += "    led.value(0)\n"
        
        if 'buzzer' in parsed['components']:
            code += "    # Turn off buzzer\n"
            code += "    buzzer.value(0)\n"
        
        code += f"    time.sleep({delay})\n"
        code += "    print('  - Completed')\n"
        code += "\nprint('All cycles completed!')\n"
        
        return code
    
    def _generate_sequential(self, parsed: Dict) -> str:
        """
        Generate code where actions happen one after another
        Example: First complete all LED blinks, then all buzzer beeps
        """
        code = self._header()
        code += self._get_imports(parsed)
        code += self._get_pin_setup(parsed)
        
        count = parsed['timing'].get('count', 3)
        delay = parsed['timing'].get('delay', 0.5)
        
        code += "# Main Code - Sequential Execution\n"
        code += "# First complete one action, then the next\n\n"
        
        sequences = parsed['sequences']
        
        if len(sequences) > 1 and sequences[0]['type'] == 'sequential':
            # Handle "then" sequences
            for i, seq in enumerate(sequences):
                code += f"# Step {i+1}: {seq['action']}\n"
                code += f"print('Step {i+1}: Starting...')\n"
                
                if 'blink' in seq['action'] and 'led' in parsed['components']:
                    code += f"for i in range({count}):\n"
                    code += "    led.value(1)\n"
                    code += f"    time.sleep({delay})\n"
                    code += "    led.value(0)\n"
                    code += f"    time.sleep({delay})\n"
                    code += "    print(f'  - Blink {i+1}')\n"
                
                elif 'beep' in seq['action'] and 'buzzer' in parsed['components']:
                    code += f"for i in range({count}):\n"
                    code += "    buzzer.value(1)\n"
                    code += f"    time.sleep({delay})\n"
                    code += "    buzzer.value(0)\n"
                    code += f"    time.sleep({delay})\n"
                    code += "    print(f'  - Beep {i+1}')\n"
                
                code += f"print('Step {i+1}: Completed')\n\n"
        
        else:
            # Default sequential for synchronized commands
            if 'led' in parsed['components']:
                code += f"# First: Blink LED {count} times\n"
                code += f"print('Phase 1: Blinking LED {count} times...')\n"
                code += f"for i in range({count}):\n"
                code += "    led.value(1)\n"
                code += f"    time.sleep({delay})\n"
                code += "    led.value(0)\n"
                code += f"    time.sleep({delay})\n"
                code += "    print(f'  LED blink {i+1}/{count}')\n"
                code += "print('LED phase completed!\\n')\n\n"
            
            if 'buzzer' in parsed['components']:
                code += f"# Second: Beep buzzer {count} times\n"
                code += f"print('Phase 2: Beeping buzzer {count} times...')\n"
                code += f"for i in range({count}):\n"
                code += "    buzzer.value(1)\n"
                code += f"    time.sleep({delay})\n"
                code += "    buzzer.value(0)\n"
                code += f"    time.sleep({delay})\n"
                code += "    print(f'  Buzzer beep {i+1}/{count}')\n"
                code += "print('Buzzer phase completed!')\n"
        
        code += "\nprint('\\nAll tasks completed successfully!')\n"
        
        return code
    
    def _generate_modular(self, parsed: Dict) -> str:
        """
        Generate fully modular code with reusable functions
        Best for maintainability and code reuse
        """
        code = self._header()
        code += self._get_imports(parsed)
        code += self._get_pin_setup(parsed)
        
        count = parsed['timing'].get('count', 3)
        delay = parsed['timing'].get('delay', 0.5)
        
        code += "# Function Definitions\n"
        code += "# Reusable functions for each component\n\n"
        
        # LED functions
        if 'led' in parsed['components']:
            code += """def blink_led(times=1, delay_time=0.5):
    \"\"\"Blink the LED a specified number of times\"\"\"
    for i in range(times):
        led.value(1)
        time.sleep(delay_time)
        led.value(0)
        time.sleep(delay_time)
        print(f'  LED blink {i+1}/{times}')
    print(f'LED blinked {times} times')

"""
        
        # Buzzer functions
        if 'buzzer' in parsed['components']:
            code += """def beep_buzzer(times=1, delay_time=0.5):
    \"\"\"Beep the buzzer a specified number of times\"\"\"
    for i in range(times):
        buzzer.value(1)
        time.sleep(delay_time)
        buzzer.value(0)
        time.sleep(delay_time)
        print(f'  Buzzer beep {i+1}/{times}')
    print(f'Buzzer beeped {times} times')

"""
        
        # Main execution
        code += "# Main Execution\n"
        code += "print('=== Starting Program ===')\n"
        code += "print('Using modular approach with reusable functions\\n')\n\n"
        
        if parsed['pattern'] == 'synchronized':
            code += f"# Execute synchronized actions {count} times\n"
            code += f"for cycle in range({count}):\n"
            code += f"    print(f'\\nCycle {{cycle+1}}/{count}:')\n"
            if 'led' in parsed['components']:
                code += f"    blink_led(1, {delay})\n"
            if 'buzzer' in parsed['components']:
                code += f"    beep_buzzer(1, {delay})\n"
        else:
            if 'led' in parsed['components']:
                code += f"blink_led({count}, {delay})\n"
            if 'buzzer' in parsed['components']:
                code += f"beep_buzzer({count}, {delay})\n"
        
        code += "\nprint('\\n=== Program Completed ===')\n"
        
        return code
    
    def _generate_conditional_loop(self, parsed: Dict) -> str:
        """Generate code with conditional monitoring"""
        code = self._header()
        code += self._get_imports(parsed)
        code += self._get_pin_setup(parsed)
        
        code += "# Main Loop - Conditional Monitoring\n"
        code += "print('Starting monitoring loop...')\n"
        code += "print('Press Ctrl+C to stop\\n')\n\n"
        
        code += "try:\n"
        code += "    while True:\n"
        
        if 'dht' in parsed['components']:
            code += "        # Read sensor\n"
            code += "        try:\n"
            code += "            sensor.measure()\n"
            code += "            temp = sensor.temperature()\n"
            code += "            hum = sensor.humidity()\n"
            code += "            print(f'Temp: {temp}°C, Humidity: {hum}%')\n"
            code += "            \n"
            
            if parsed['conditions']:
                cond = parsed['conditions'][0]
                if cond['type'] == 'comparison':
                    code += f"            if temp {cond['operator']} {cond['value']}:\n"
                    code += "                print('  ⚠️  Threshold exceeded!')\n"
                    if 'relay' in parsed['components']:
                        code += "                relay.value(1)\n"
                        code += "                print('  Fan turned ON')\n"
                    if 'led' in parsed['components']:
                        code += "                led.value(1)\n"
                    code += "            else:\n"
                    if 'relay' in parsed['components']:
                        code += "                relay.value(0)\n"
                    if 'led' in parsed['components']:
                        code += "                led.value(0)\n"
            
            code += "        except OSError as e:\n"
            code += "            print(f'Sensor error: {e}')\n"
        
        elif 'button' in parsed['components']:
            code += "        # Check button state\n"
            code += "        if button.value() == 0:  # Button pressed\n"
            code += "            print('Button pressed!')\n"
            if 'led' in parsed['components']:
                code += "            led.value(not led.value())  # Toggle\n"
                code += "            print(f'  LED: {\"ON\" if led.value() else \"OFF\"}')\n"
            code += "            time.sleep(0.3)  # Debounce\n"
        
        code += "        \n"
        code += "        time.sleep(1)\n"
        code += "\nexcept KeyboardInterrupt:\n"
        code += "    print('\\nProgram stopped by user')\n"
        
        return code
    
    def _generate_interrupt(self, parsed: Dict) -> str:
        """Generate interrupt-driven code"""
        code = self._header()
        code += self._get_imports(parsed)
        code += self._get_pin_setup(parsed)
        
        code += "# Interrupt Handler\n"
        code += "def button_handler(pin):\n"
        code += "    print('Button interrupt triggered!')\n"
        if 'led' in parsed['components']:
            code += "    led.value(not led.value())\n"
            code += "    print(f'  LED toggled: {\"ON\" if led.value() else \"OFF\"}')\n"
        code += "\n"
        
        code += "# Set up interrupt\n"
        if 'button' in parsed['components']:
            code += "button.irq(trigger=Pin.IRQ_FALLING, handler=button_handler)\n"
        code += "print('Interrupt configured. Waiting for events...')\n"
        code += "print('Press Ctrl+C to exit\\n')\n\n"
        
        code += "try:\n"
        code += "    while True:\n"
        code += "        time.sleep(0.1)\n"
        code += "except KeyboardInterrupt:\n"
        code += "    print('\\nProgram stopped')\n"
        
        return code
    
    def _generate_infinite_loop(self, parsed: Dict) -> str:
        """Generate infinite loop code"""
        code = self._header()
        code += self._get_imports(parsed)
        code += self._get_pin_setup(parsed)
        
        delay = parsed['timing'].get('delay', 0.5)
        
        code += "# Infinite Loop\n"
        code += "print('Running forever... Press Ctrl+C to stop\\n')\n\n"
        
        code += "try:\n"
        code += "    while True:\n"
        
        if 'blink' in parsed['actions'] and 'led' in parsed['components']:
            code += "        led.value(1)\n"
            code += f"        time.sleep({delay})\n"
            code += "        led.value(0)\n"
            code += f"        time.sleep({delay})\n"
        
        code += "except KeyboardInterrupt:\n"
        code += "    print('\\nStopped by user')\n"
        if 'led' in parsed['components']:
            code += "    led.value(0)  # Turn off LED\n"
        
        return code
    
    def _generate_loop_with_break(self, parsed: Dict) -> str:
        """Generate loop with break condition"""
        code = self._header()
        code += self._get_imports(parsed)
        code += self._get_pin_setup(parsed)
        
        code += "# Loop with Break Condition\n"
        code += "print('Running... Press button to stop\\n')\n\n"
        
        code += "while True:\n"
        
        if 'button' in parsed['components']:
            code += "    if button.value() == 0:\n"
            code += "        print('Button pressed - exiting')\n"
            code += "        break\n"
            code += "    \n"
        
        if 'blink' in parsed['actions'] and 'led' in parsed['components']:
            delay = parsed['timing'].get('delay', 0.5)
            code += "    led.value(1)\n"
            code += f"    time.sleep({delay})\n"
            code += "    led.value(0)\n"
            code += f"    time.sleep({delay})\n"
        
        code += "\nprint('Program ended')\n"
        
        return code
    
    def _generate_simple(self, parsed: Dict) -> str:
        """Generate simple straightforward code"""
        code = self._header()
        code += self._get_imports(parsed)
        code += self._get_pin_setup(parsed)
        
        count = parsed['timing'].get('count', 3)
        delay = parsed['timing'].get('delay', 0.5)
        
        code += "# Simple Implementation\n"
        
        if 'blink' in parsed['actions'] and 'led' in parsed['components']:
            code += f"for i in range({count}):\n"
            code += "    led.value(1)\n"
            code += f"    time.sleep({delay})\n"
            code += "    led.value(0)\n"
            code += f"    time.sleep({delay})\n"
        
        return code


# Test function
def test_generator():
    """Test the code generator"""
    from nl_parser import AdvancedNLParser
    
    parser = AdvancedNLParser()
    generator = AdvancedCodeGenerator()
    
    test_cmd = "Blink LED and every time LED blinks ring the buzzer"
    
    print(f"Command: {test_cmd}\n")
    
    parsed = parser.parse(test_cmd)
    variations = generator.generate_all_variations(parsed)
    
    for i, var in enumerate(variations, 1):
        print(f"\n{'='*80}")
        print(f"VARIATION {i}: {var['name']}")
        print(f"Description: {var['description']}")
        print('='*80)
        print(var['code'])


if __name__ == '__main__':
    test_generator()