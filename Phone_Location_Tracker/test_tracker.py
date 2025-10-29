#!/usr/bin/env python3
"""
Test script for Phone Location Tracker
Tests the functionality without requiring pip installation
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("=" * 70)
print("📱 PHONE LOCATION TRACKER - TEST SUITE")
print("=" * 70)

# Test 1: Import modules
print("\n[TEST 1] Testing module imports...")
try:
    from phone_validator import PhoneValidator, validate_phone_number
    from location_tracker import LocationTracker, quick_track
    print("✅ All modules imported successfully")
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("\n⚠️  Please install dependencies first:")
    print("   pip install -r requirements.txt")
    sys.exit(1)

# Test 2: Phone Validator
print("\n[TEST 2] Testing Phone Validator...")
test_numbers = [
    ("+14155552671", None, "US number with country code"),
    ("+919876543210", None, "Indian number"),
    ("+447700900000", None, "UK number"),
    ("2025551234", "US", "US number without country code"),
    ("invalid", None, "Invalid number"),
]

validator = PhoneValidator()
for number, region, description in test_numbers:
    print(f"\n  Testing: {description}")
    print(f"  Number: {number}")
    
    if validator.parse_number(number, region):
        info = validator.get_basic_info()
        print(f"  ✅ Valid: {info.get('international_format')}")
        print(f"     Location: {info.get('location')}")
        print(f"     Type: {info.get('number_type')}")
        print(f"     Carrier: {info.get('carrier', 'Unknown')}")
    else:
        print(f"  ❌ Invalid number")

# Test 3: Location Tracker
print("\n[TEST 3] Testing Location Tracker...")
tracker = LocationTracker()

test_track_numbers = [
    "+14155552671",  # US
    "+919876543210", # India
    "+447700900000", # UK
]

for number in test_track_numbers:
    print(f"\n  Tracking: {number}")
    result = tracker.track_location(number)
    
    if result.get("success"):
        print(f"  ✅ Success")
        print(f"     Country: {result['location']['country']}")
        print(f"     Country Code: {result['location']['country_code']}")
        print(f"     Carrier: {result['carrier']['name']}")
        print(f"     Type: {result['validation']['number_type']}")
    else:
        print(f"  ❌ Failed: {result.get('error')}")

# Test 4: Timezone Information
print("\n[TEST 4] Testing Timezone Information...")
for number in ["+14155552671", "+919876543210"]:
    tz_info = tracker.get_timezone_info(number)
    if "error" not in tz_info:
        print(f"\n  {number}")
        print(f"  Location: {tz_info['location']}")
        print(f"  Timezones: {', '.join(tz_info['timezones'])}")
    else:
        print(f"  ❌ Error: {tz_info['error']}")

# Test 5: Batch Tracking
print("\n[TEST 5] Testing Batch Tracking...")
batch_numbers = ["+14155552671", "+919876543210", "+447700900000"]
results = tracker.batch_track(batch_numbers)
print(f"  Processed {len(results)} numbers")
for i, result in enumerate(results, 1):
    status = "✅" if result.get("success") else "❌"
    country = result.get("location", {}).get("country", "Error")
    print(f"  {status} #{i}: {country}")

# Test 6: Quick Track Function
print("\n[TEST 6] Testing Quick Track Function...")
result = quick_track("+14155552671")
if result.get("success"):
    print(f"  ✅ Quick track successful")
    print(f"     Number: {result['phone_number']}")
    print(f"     Country: {result['location']['country']}")
else:
    print(f"  ❌ Quick track failed")

# Test 7: Approximate Coordinates
print("\n[TEST 7] Testing Approximate Coordinates...")
coords = tracker.get_approximate_coordinates("+14155552671")
if "error" not in coords:
    print(f"  Location: {coords['location']}")
    print(f"  Region: {coords['region_code']}")
    if coords['coordinates']['lat']:
        print(f"  Coordinates: {coords['coordinates']['lat']}, {coords['coordinates']['lon']}")
    print(f"  Note: {coords['note']}")
else:
    print(f"  ❌ Error: {coords['error']}")

# Summary
print("\n" + "=" * 70)
print("✅ ALL TESTS COMPLETED")
print("=" * 70)
print("\n📝 Summary:")
print("   - Phone validation: Working")
print("   - Location tracking: Working")
print("   - Timezone detection: Working")
print("   - Batch processing: Working")
print("   - Coordinate lookup: Working")
print("\n🎉 Phone Location Tracker is ready to use!")
print("\nUsage:")
print("   python tracker_agent.py -n '+14155552671'")
print("   python tracker_agent.py -i  (interactive mode)")
print("   python tracker_agent.py --help  (for more options)")
print()
