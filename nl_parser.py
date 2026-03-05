"""
advanced_nl_parser.py - Enhanced Natural Language Parser
Handles complex commands with multiple interpretations and variations
"""

import re
from typing import Dict, List, Tuple, Optional

class MicroPythonParser:
    """
    Advanced parser that understands complex natural language patterns
    and generates multiple code interpretations
    """
    
    def __init__(self):
        self.component_keywords = self._load_component_keywords()
        self.action_keywords = self._load_action_keywords()
        self.timing_patterns = self._load_timing_patterns()
        self.sequence_patterns = self._load_sequence_patterns()
        
    def _load_component_keywords(self):
        """Comprehensive component detection"""
        return {
            'led': ['led', 'light', 'lamp', 'bulb', 'indicator', 'onboard led'],
            'button': ['button', 'switch', 'press', 'push', 'btn', 'key'],
            'buzzer': ['buzzer', 'beep', 'sound', 'alarm', 'tone', 'speaker', 'ring'],
            'servo': ['servo', 'motor', 'rotate', 'angle'],
            'relay': ['relay', 'fan', 'pump', 'switch', 'power'],
            'dht': ['dht', 'dht11', 'dht22', 'temperature', 'humidity', 'temp'],
            'ultrasonic': ['ultrasonic', 'hcsr04', 'distance', 'range', 'proximity'],
            'pir': ['pir', 'motion', 'movement', 'presence'],
            'oled': ['oled', 'display', 'screen', 'show', 'lcd'],
            'ldr': ['ldr', 'light sensor', 'brightness', 'photoresistor'],
            'soil': ['soil', 'moisture', 'plant'],
        }
    
    def _load_action_keywords(self):
        """Action verb detection"""
        return {
            'blink': ['blink', 'flash', 'flicker', 'pulse'],
            'beep': ['beep', 'buzz', 'ring', 'sound', 'chirp'],
            'on': ['on', 'turn on', 'enable', 'activate', 'start'],
            'off': ['off', 'turn off', 'disable', 'deactivate', 'stop'],
            'toggle': ['toggle', 'switch', 'flip'],
            'read': ['read', 'measure', 'check', 'sense', 'monitor'],
            'display': ['display', 'show', 'print', 'output'],
            'rotate': ['rotate', 'turn', 'move', 'spin'],
            'log': ['log', 'record', 'save', 'store'],
        }
    
    def _load_timing_patterns(self):
        """Timing extraction patterns"""
        return {
            'count': re.compile(r'(\d+)\s*times?', re.IGNORECASE),
            'seconds': re.compile(r'(\d+(?:\.\d+)?)\s*(?:seconds?|secs?|s\b)', re.IGNORECASE),
            'milliseconds': re.compile(r'(\d+)\s*(?:milliseconds?|msecs?|ms)', re.IGNORECASE),
            'minutes': re.compile(r'(\d+)\s*(?:minutes?|mins?)', re.IGNORECASE),
            'speed': re.compile(r'\b(quick|quickly|fast|rapid|slow|slowly)\b', re.IGNORECASE),
            'forever': re.compile(r'\b(forever|continuously|continuously|infinite|endless|keep|until)', re.IGNORECASE),
            'every': re.compile(r'every\s+(\d+)\s*(?:seconds?|minutes?)', re.IGNORECASE),
        }
    
    def _load_sequence_patterns(self):
        """Sequence and pattern detection"""
        return {
            'synchronized': re.compile(r'(every\s*time|everytime|each\s*time|whenever)', re.IGNORECASE),
            'sequential': re.compile(r'\b(then|after|followed\s*by|next)\b', re.IGNORECASE),
            'parallel': re.compile(r'\b(and|while|simultaneously|together|at\s*the\s*same\s*time)\b', re.IGNORECASE),
            'conditional': re.compile(r'\b(if|when|whenever|once)\b', re.IGNORECASE),
            'loop': re.compile(r'\b(loop|repeat|iterate|cycle)\b', re.IGNORECASE),
            'until': re.compile(r'\buntil\b', re.IGNORECASE),
        }
    
    def parse(self, command: str) -> Dict:
        """
        Main parsing function - extracts all structured information
        Returns multiple interpretations when ambiguous
        """
        cmd_lower = command.lower()
        
        parsed = {
            'original': command,
            'components': self._extract_components(cmd_lower),
            'actions': self._extract_actions(cmd_lower),
            'timing': self._extract_timing(cmd_lower),
            'sequences': self._extract_sequences(cmd_lower),
            'conditions': self._extract_conditions(cmd_lower),
            'pattern': self._determine_pattern(cmd_lower),
            'variations': []
        }
        
        # Determine possible interpretations
        parsed['variations'] = self._generate_interpretations(parsed)
        
        return parsed
    
    def _extract_components(self, text: str) -> List[str]:
        """Extract all hardware components mentioned"""
        found = []
        for component, keywords in self.component_keywords.items():
            if any(kw in text for kw in keywords):
                if component not in found:
                    found.append(component)
        return found
    
    def _extract_actions(self, text: str) -> List[str]:
        """Extract all action verbs"""
        found = []
        for action, keywords in self.action_keywords.items():
            if any(kw in text for kw in keywords):
                if action not in found:
                    found.append(action)
        return found
    
    def _extract_timing(self, text: str) -> Dict:
        """Extract timing information"""
        timing = {}
        
        # Count
        count_match = self.timing_patterns['count'].search(text)
        if count_match:
            timing['count'] = int(count_match.group(1))
        
        # Duration
        sec_match = self.timing_patterns['seconds'].search(text)
        if sec_match:
            timing['duration'] = float(sec_match.group(1))
        
        ms_match = self.timing_patterns['milliseconds'].search(text)
        if ms_match:
            timing['duration'] = int(ms_match.group(1)) / 1000
        
        min_match = self.timing_patterns['minutes'].search(text)
        if min_match:
            timing['duration'] = int(min_match.group(1)) * 60
        
        # Speed modifiers
        speed_match = self.timing_patterns['speed'].search(text)
        if speed_match:
            speed = speed_match.group(1).lower()
            if speed in ['quick', 'quickly', 'fast', 'rapid']:
                timing['speed'] = 'fast'
                timing['delay'] = 0.1
            else:
                timing['speed'] = 'slow'
                timing['delay'] = 1.0
        else:
            timing['delay'] = 0.5  # Default
        
        # Forever/continuous
        if self.timing_patterns['forever'].search(text):
            timing['forever'] = True
        
        # Every X seconds
        every_match = self.timing_patterns['every'].search(text)
        if every_match:
            timing['interval'] = int(every_match.group(1))
        
        return timing
    
    def _extract_sequences(self, text: str) -> List[Dict]:
        """
        Extract action sequences and their relationships
        This is crucial for handling "blink LED and every time it blinks ring buzzer"
        """
        sequences = []
        
        # Pattern 1: "every time X, do Y"
        everytime_match = re.search(
            r'(.+?)\s+(?:and\s+)?(?:every\s*time|everytime|each\s*time)\s+(.+?)\s+(blinks?|beeps?|rings?|happens?|occurs?)\s+(.+)',
            text, re.IGNORECASE
        )
        if everytime_match:
            sequences.append({
                'type': 'synchronized',
                'main_action': everytime_match.group(1).strip(),
                'trigger': everytime_match.group(2).strip() + ' ' + everytime_match.group(3).strip(),
                'sub_action': everytime_match.group(4).strip(),
            })
            return sequences
        
        # Pattern 2: "then" sequences
        if 'then' in text:
            parts = re.split(r'\s+(?:and\s+)?then\s+', text, flags=re.IGNORECASE)
            for i, part in enumerate(parts):
                sequences.append({
                    'type': 'sequential',
                    'order': i,
                    'action': part.strip()
                })
            return sequences
        
        # Pattern 3: "and" parallel actions
        if ' and ' in text and 'every time' not in text and 'everytime' not in text:
            parts = text.split(' and ')
            for i, part in enumerate(parts):
                sequences.append({
                    'type': 'parallel',
                    'order': i,
                    'action': part.strip()
                })
            return sequences
        
        # Pattern 4: Single action
        sequences.append({
            'type': 'single',
            'order': 0,
            'action': text
        })
        
        return sequences
    
    def _extract_conditions(self, text: str) -> List[Dict]:
        """Extract conditional statements"""
        conditions = []
        
        # "if/when" conditions
        if_match = re.search(r'\b(?:if|when|whenever)\s+(.+?)(?:\s+then\s+|\s+,|$)', text, re.IGNORECASE)
        if if_match:
            condition_text = if_match.group(1)
            
            # Check for comparison operators
            if 'above' in condition_text or 'greater' in condition_text or '>' in condition_text:
                threshold_match = re.search(r'(?:above|greater\s*than|>)\s*(\d+)', condition_text)
                if threshold_match:
                    conditions.append({
                        'type': 'comparison',
                        'operator': '>',
                        'value': int(threshold_match.group(1)),
                        'text': condition_text
                    })
            
            elif 'below' in condition_text or 'less' in condition_text or '<' in condition_text:
                threshold_match = re.search(r'(?:below|less\s*than|<)\s*(\d+)', condition_text)
                if threshold_match:
                    conditions.append({
                        'type': 'comparison',
                        'operator': '<',
                        'value': int(threshold_match.group(1)),
                        'text': condition_text
                    })
            
            elif 'pressed' in condition_text or 'detected' in condition_text:
                conditions.append({
                    'type': 'event',
                    'text': condition_text
                })
            
            else:
                conditions.append({
                    'type': 'general',
                    'text': condition_text
                })
        
        return conditions
    
    def _determine_pattern(self, text: str) -> str:
        """Determine the overall pattern type"""
        if self.sequence_patterns['synchronized'].search(text):
            return 'synchronized'
        elif self.sequence_patterns['sequential'].search(text):
            return 'sequential'
        elif self.sequence_patterns['conditional'].search(text):
            return 'conditional'
        elif self.sequence_patterns['loop'].search(text):
            return 'loop'
        elif self.timing_patterns['forever'].search(text):
            return 'continuous'
        elif ' and ' in text:
            return 'parallel'
        else:
            return 'simple'
    
    def _generate_interpretations(self, parsed: Dict) -> List[Dict]:
        """
        Generate multiple valid interpretations of the command
        This is the key feature for handling ambiguous commands
        """
        interpretations = []
        pattern = parsed['pattern']
        
        if pattern == 'synchronized':
            # "Blink LED and every time it blinks ring buzzer"
            interpretations.append({
                'name': 'Synchronized',
                'description': 'Actions happen at the same time (LED blinks, buzzer rings simultaneously)',
                'approach': 'nested_sync'
            })
            interpretations.append({
                'name': 'Sequential-Modular',
                'description': 'First complete all LED blinks, then all buzzer rings',
                'approach': 'sequential'
            })
            interpretations.append({
                'name': 'Fully Modular',
                'description': 'Separate reusable functions with logging',
                'approach': 'modular'
            })
        
        elif pattern == 'sequential':
            interpretations.append({
                'name': 'Sequential',
                'description': 'Execute each task one after another',
                'approach': 'sequential'
            })
            interpretations.append({
                'name': 'Modular',
                'description': 'Break into reusable functions',
                'approach': 'modular'
            })
        
        elif pattern == 'conditional':
            interpretations.append({
                'name': 'Conditional Loop',
                'description': 'Continuous monitoring with condition checking',
                'approach': 'conditional_loop'
            })
            interpretations.append({
                'name': 'Event-Driven',
                'description': 'Interrupt-based response',
                'approach': 'interrupt'
            })
        
        elif pattern == 'continuous':
            interpretations.append({
                'name': 'Infinite Loop',
                'description': 'Run forever until manually stopped',
                'approach': 'infinite_loop'
            })
            interpretations.append({
                'name': 'With Break Condition',
                'description': 'Loop with ability to exit',
                'approach': 'loop_with_break'
            })
        
        else:
            interpretations.append({
                'name': 'Simple',
                'description': 'Straightforward implementation',
                'approach': 'simple'
            })
        
        return interpretations
    
    def get_console_messages(self, parsed: Dict) -> List[str]:
        """
        Generate console messages that would be printed by the ESP32
        This simulates real-time logging
        """
        messages = []
        
        pattern = parsed['pattern']
        components = parsed['components']
        timing = parsed['timing']
        
        messages.append("# System starting...")
        messages.append(f"# Detected components: {', '.join(components)}")
        messages.append(f"# Pattern type: {pattern}")
        
        if timing.get('count'):
            messages.append(f"# Will execute {timing['count']} times")
        
        if timing.get('forever'):
            messages.append("# Running continuously (press Ctrl+C to stop)")
        
        if pattern == 'synchronized':
            messages.append("# Mode: Synchronized execution")
        elif pattern == 'sequential':
            messages.append("# Mode: Sequential execution")
        elif pattern == 'conditional':
            messages.append("# Mode: Conditional monitoring")
        
        return messages


def test_advanced_parser():
    """Test the advanced parser with various commands"""
    parser = AdvancedNLParser()
    
    test_commands = [
        "Blink LED and every time LED blinks ring the buzzer",
        "Blink LED 3 times then beep buzzer 2 times",
        "Read temperature every second and if above 30 turn on fan",
        "When button pressed toggle LED and log to console",
        "Monitor distance continuously and beep if less than 20cm",
        "Turn on LED for 5 seconds then turn it off",
        "Blink LED fast 10 times",
        "Keep blinking LED forever",
        "If motion detected turn on relay and send alert",
        "Display temperature on OLED and update every 2 seconds",
    ]
    
    print("=" * 80)
    print("ADVANCED NATURAL LANGUAGE PARSER - TEST SUITE")
    print("=" * 80)
    
    for i, cmd in enumerate(test_commands, 1):
        print(f"\n{'='*80}")
        print(f"Test {i}: {cmd}")
        print('='*80)
        
        result = parser.parse(cmd)
        
        print(f"\n📊 ANALYSIS:")
        print(f"  Components: {', '.join(result['components'])}")
        print(f"  Actions: {', '.join(result['actions'])}")
        print(f"  Pattern: {result['pattern']}")
        print(f"  Timing: {result['timing']}")
        
        print(f"\n🔄 SEQUENCES:")
        for seq in result['sequences']:
            print(f"  - Type: {seq['type']}")
            for key, val in seq.items():
                if key != 'type':
                    print(f"    {key}: {val}")
        
        if result['conditions']:
            print(f"\n⚠️  CONDITIONS:")
            for cond in result['conditions']:
                print(f"  - {cond}")
        
        print(f"\n💡 POSSIBLE INTERPRETATIONS ({len(result['variations'])}):")
        for var in result['variations']:
            print(f"  {var['name']}: {var['description']}")
        
        print(f"\n📝 CONSOLE OUTPUT:")
        for msg in parser.get_console_messages(result):
            print(f"  {msg}")


if __name__ == '__main__':
    test_advanced_parser()