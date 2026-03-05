"""
test_cases.py - Comprehensive Test Suite
Tests all 50+ example commands to validate the system
"""

from parser import MicroPythonParser
from code_generator import MicroPythonCodeGenerator

def test_all_commands():
    """Run all test cases"""
    parser = MicroPythonParser()
    generator = MicroPythonCodeGenerator()
    
    test_commands = [
        # ===== BASIC LED OPERATIONS =====
        "Blink the LED three times",
        "Make the buzzer beep twice",
        "Turn on the LED when I press the button",
        "Keep blinking the light until I stop it",
        "Repeat the blink pattern forever",
        "Turn off the LED after five seconds",
        "Flash the onboard LED quickly",
        "Define a function to turn the LED on",
        "Run a loop to toggle the LED",
        "Turn on LED",
        "Turn off LED",
        "Toggle LED state",
        "Fade LED brightness slowly",
        "Pulse the LED",
        
        # ===== TIMING & SPEED =====
        "Blink LED fast",
        "Flash light slowly",
        "Wait for 2 seconds",
        "Delay for 500 milliseconds",
        "Blink 10 times quickly",
        "Turn on for 3 seconds then off",
        
        # ===== BUTTON OPERATIONS =====
        "Read button state",
        "Wait for button press",
        "When button pressed turn on LED",
        "If button pressed beep buzzer",
        "Toggle LED when button is pressed",
        
        # ===== SENSOR OPERATIONS =====
        "Read temperature and humidity",
        "Measure temperature from DHT22",
        "Read distance from ultrasonic sensor",
        "Detect motion with PIR",
        "Check light level with LDR",
        "Measure soil moisture",
        "Get temperature every 5 seconds",
        
        # ===== DISPLAY OPERATIONS =====
        "Display text on OLED",
        "Show temperature on screen",
        "Clear OLED display",
        "Show distance on OLED",
        "Display sensor readings",
        
        # ===== SERVO & MOTOR =====
        "Rotate servo to 90 degrees",
        "Move servo to 45 degrees",
        "Spin motor forward",
        "Stop the motor",
        "Rotate servo slowly",
        "Drive motor at half speed",
        
        # ===== RELAY OPERATIONS =====
        "Turn on relay",
        "Turn off relay",
        "Activate relay when motion detected",
        "Turn on relay for 5 seconds",
        
        # ===== COMMUNICATION =====
        "Connect to WiFi",
        "Send data via MQTT",
        "Make HTTP GET request",
        "Start web server",
        "Publish sensor data to cloud",
        
        # ===== ADVANCED PATTERNS =====
        "Turn on LED if temperature greater than 30",
        "Beep buzzer when motion detected",
        "Blink LED when button pressed until released",
        "Read sensor every second and display",
        "Log temperature data to file",
        "Send alert when soil is dry",
        
        # ===== CONDITIONAL OPERATIONS =====
        "If light level below 500 turn on LED",
        "When distance less than 10 beep buzzer",
        "If button pressed and LED off turn it on",
        
        # ===== COMPLEX OPERATIONS =====
        "Read temperature, if above 25 turn on fan, else turn off",
        "Measure distance every second, display on OLED, if less than 20cm beep",
        "Connect to WiFi, read temperature, send via MQTT",
        "Monitor motion, when detected turn on LED and beep buzzer",
        
        # ===== FUNCTION DEFINITIONS =====
        "Define function to read sensor",
        "Create a function to blink LED",
        "Make a function that checks button",
        
        # ===== LOOPS =====
        "Loop forever and read temperature",
        "Repeat 100 times",
        "While button not pressed keep LED on",
        "For 10 iterations blink LED",
        
        # ===== POWER MANAGEMENT =====
        "Go to deep sleep for 10 seconds",
        "Sleep for 5 minutes",
        "Low power mode",
        
        # ===== TIMERS =====
        "Call function every second",
        "Run task every 5 seconds",
        "Schedule periodic task",
        
        # ===== ANALOG OPERATIONS =====
        "Read analog value from pin 34",
        "Get voltage from ADC",
        "Read potentiometer value",
        
        # ===== PWM OPERATIONS =====
        "Set PWM frequency to 1000Hz",
        "Adjust brightness with PWM",
        "Control motor speed with PWM",
        
        # ===== MULTIPLE COMPONENTS =====
        "Read temperature and display on OLED",
        "Check motion and turn on relay",
        "Read button and toggle buzzer",
        "Measure distance and blink LED if close",
        
        # ===== REAL-WORLD SCENARIOS =====
        "Create automatic night light using LDR and LED",
        "Build motion-activated alarm with PIR and buzzer",
        "Make temperature monitor with DHT and OLED",
        "Create distance warning system",
        "Build smart plant watering reminder",
    ]
    
    print("=" * 80)
    print("NATURAL LANGUAGE TO MICROPYTHON - COMPREHENSIVE TEST SUITE")
    print("=" * 80)
    print(f"\nTesting {len(test_commands)} commands...\n")
    
    passed = 0
    failed = 0
    
    for i, command in enumerate(test_commands, 1):
        print(f"\n{'='*80}")
        print(f"Test {i}/{len(test_commands)}: {command}")
        print('='*80)
        
        try:
            # Parse command
            parsed = parser.parse(command)
            
            # Generate code
            result = generator.generate_with_explanation(parsed)
            
            # Display results
            print(f"\n📊 ANALYSIS:")
            print(f"  Components: {', '.join(parsed['components']) if parsed['components'] else 'None'}")
            print(f"  Actions: {', '.join(parsed['actions']) if parsed['actions'] else 'None'}")
            
            if parsed['timing']:
                print(f"  Timing: {parsed['timing']}")
            
            if parsed['patterns']['is_conditional']:
                print(f"  Pattern: Conditional")
            elif parsed['patterns']['is_forever']:
                print(f"  Pattern: Forever Loop")
            elif parsed['patterns']['is_function']:
                print(f"  Pattern: Function Definition")
            
            print(f"\n⚡ GENERATED CODE:")
            print("-" * 80)
            print(result['code'])
            print("-" * 80)
            
            print(f"\n✅ Test PASSED")
            passed += 1
            
        except Exception as e:
            print(f"\n❌ Test FAILED: {str(e)}")
            failed += 1
    
    print(f"\n{'='*80}")
    print("TEST SUMMARY")
    print('='*80)
    print(f"Total Tests: {len(test_commands)}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"Success Rate: {(passed/len(test_commands)*100):.1f}%")
    print('='*80)

def test_specific_command(command):
    """Test a specific command"""
    parser = MicroPythonParser()
    generator = MicroPythonCodeGenerator()
    
    print(f"\nTesting: {command}")
    print("="*60)
    
    parsed = parser.parse(command)
    result = generator.generate_with_explanation(parsed)
    
    print(f"\nComponents: {parsed['components']}")
    print(f"Actions: {parsed['actions']}")
    print(f"Timing: {parsed['timing']}")
    print(f"\nGenerated Code:\n{result['code']}")

if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1:
        # Test specific command
        command = ' '.join(sys.argv[1:])
        test_specific_command(command)
    else:
        # Run all tests
        test_all_commands()