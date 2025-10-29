#!/usr/bin/env python3
"""
Example Usage of Phone Location Tracker
Demonstrates various ways to use the tracker programmatically
"""

# Import the tracker modules
from phone_validator import PhoneValidator, validate_phone_number
from location_tracker import LocationTracker, quick_track

print("=" * 70)
print("📱 PHONE LOCATION TRACKER - USAGE EXAMPLES")
print("=" * 70)

# Example 1: Quick validation
print("\n[EXAMPLE 1] Quick Phone Number Validation")
print("-" * 70)
result = validate_phone_number("+14155552671")
print(f"Number: {result.get('international_format')}")
print(f"Valid: {result.get('valid')}")
print(f"Location: {result.get('location')}")
print(f"Carrier: {result.get('carrier')}")
print(f"Type: {result.get('number_type')}")

# Example 2: Using PhoneValidator class
print("\n[EXAMPLE 2] Using PhoneValidator Class")
print("-" * 70)
validator = PhoneValidator()

# Parse and validate
if validator.parse_number("+919876543210"):
    info = validator.get_basic_info()
    print(f"International: {info['international_format']}")
    print(f"National: {info['national_format']}")
    print(f"E164: {info['e164_format']}")
    print(f"Country Code: +{info['country_code']}")
    print(f"Location: {info['location']}")
    print(f"Timezones: {', '.join(info['timezones'])}")

# Example 3: Quick location tracking
print("\n[EXAMPLE 3] Quick Location Tracking")
print("-" * 70)
result = quick_track("+447700900000")
if result.get("success"):
    print(f"Phone: {result['phone_number']}")
    print(f"Country: {result['location']['country']}")
    print(f"Country Code: {result['location']['country_code']}")
    print(f"Region: {result['location']['region_code']}")
    print(f"Carrier: {result['carrier']['name']}")
    print(f"Type: {result['validation']['number_type']}")

# Example 4: Using LocationTracker class
print("\n[EXAMPLE 4] Using LocationTracker Class")
print("-" * 70)
tracker = LocationTracker()

# Track a single number
location_data = tracker.track_location("+14155552671")
if location_data.get("success"):
    print(f"✅ Tracking successful")
    print(f"   Country: {location_data['location']['country']}")
    print(f"   Carrier: {location_data['carrier']['name']}")
    print(f"   Valid: {location_data['validation']['is_valid']}")

# Example 5: Batch tracking
print("\n[EXAMPLE 5] Batch Tracking Multiple Numbers")
print("-" * 70)
numbers_to_track = [
    "+14155552671",   # US
    "+919876543210",  # India
    "+447700900000",  # UK
    "+33123456789",   # France
    "+61234567890"    # Australia
]

results = tracker.batch_track(numbers_to_track)
print(f"Tracked {len(results)} numbers:\n")

for i, result in enumerate(results, 1):
    if result.get("success"):
        country = result['location']['country']
        carrier = result['carrier']['name']
        print(f"{i}. {result['phone_number']}")
        print(f"   └─ {country} | {carrier}")
    else:
        print(f"{i}. Error: {result.get('error')}")

# Example 6: Get timezone information
print("\n[EXAMPLE 6] Timezone Information")
print("-" * 70)
tz_info = tracker.get_timezone_info("+14155552671")
if "error" not in tz_info:
    print(f"Phone: {tz_info['phone_number']}")
    print(f"Location: {tz_info['location']}")
    print(f"Primary Timezone: {tz_info['primary_timezone']}")
    print(f"All Timezones: {', '.join(tz_info['timezones'])}")

# Example 7: Get approximate coordinates
print("\n[EXAMPLE 7] Approximate Geographic Coordinates")
print("-" * 70)
coords = tracker.get_approximate_coordinates("+919876543210")
if "error" not in coords:
    print(f"Location: {coords['location']}")
    print(f"Region Code: {coords['region_code']}")
    if coords['coordinates']['lat']:
        print(f"Latitude: {coords['coordinates']['lat']}")
        print(f"Longitude: {coords['coordinates']['lon']}")
        print(f"Country: {coords['coordinates']['name']}")
    print(f"\nNote: {coords['note']}")

# Example 8: Format phone numbers
print("\n[EXAMPLE 8] Phone Number Formatting")
print("-" * 70)
validator = PhoneValidator()
if validator.parse_number("+14155552671"):
    print(f"International: {validator.format_number('international')}")
    print(f"National: {validator.format_number('national')}")
    print(f"E164: {validator.format_number('e164')}")

# Example 9: Validate without country code
print("\n[EXAMPLE 9] Validation with Region Code")
print("-" * 70)
validator = PhoneValidator()
if validator.parse_number("2025551234", region="US"):
    info = validator.get_basic_info()
    print(f"Input: 2025551234 (with region=US)")
    print(f"International: {info['international_format']}")
    print(f"Location: {info['location']}")

# Example 10: Error handling
print("\n[EXAMPLE 10] Error Handling")
print("-" * 70)
invalid_numbers = ["invalid", "123", "abcdefg"]
for num in invalid_numbers:
    result = quick_track(num)
    if not result.get("success"):
        print(f"❌ {num}: {result.get('error')}")

print("\n" + "=" * 70)
print("✅ All examples completed!")
print("=" * 70)
print("\nFor more information, see README.md")
