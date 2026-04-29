#!/usr/bin/env python
import sys

print("Testing PyAudio installation...\n")

try:
    import pyaudio
    print("✓ PyAudio is installed!")
    print(f"  Version: {pyaudio.__version__ if hasattr(pyaudio, '__version__') else 'N/A'}")
    
    # Test audio devices
    pa = pyaudio.PyAudio()
    device_count = pa.get_device_count()
    print(f"  Audio Devices Found: {device_count}")
    
    if device_count > 0:
        print("\n  Available Devices:")
        for i in range(device_count):
            device_info = pa.get_device_info_by_index(i)
            print(f"    [{i}] {device_info['name']}")
    
    pa.terminate()
    print("\n✓ PyAudio working correctly!")
    sys.exit(0)
    
except ImportError as e:
    print(f"✗ PyAudio NOT installed: {e}")
    sys.exit(1)
except Exception as e:
    print(f"✗ Error testing PyAudio: {e}")
    sys.exit(1)
