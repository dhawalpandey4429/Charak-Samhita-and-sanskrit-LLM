#!/usr/bin/env python3
"""
Simple script to track a phone number without external dependencies
"""

import sys
sys.path.insert(0, '/vercel/sandbox/Phone_Location_Tracker')

from location_tracker import quick_track
import json

# Track the phone number
phone_number = "+17078564063"
print(f"Tracking phone number: {phone_number}\n")

result = quick_track(phone_number)

if result.get("success"):
    print("=" * 70)
    print("PHONE LOCATION TRACKING RESULTS")
    print("=" * 70)
    
    print(f"\nPhone Number: {result['phone_number']}")
    
    print("\n--- VALIDATION ---")
    validation = result['validation']
    print(f"Valid: {validation['is_valid']}")
    print(f"Possible: {validation['is_possible']}")
    print(f"Number Type: {validation['number_type']}")
    
    print("\n--- LOCATION ---")
    location = result['location']
    print(f"Country: {location['country']}")
    print(f"Country Code: {location['country_code']}")
    print(f"Region Code: {location['region_code']}")
    print(f"Timezones: {', '.join(location['timezones'])}")
    
    print("\n--- CARRIER ---")
    carrier = result['carrier']
    print(f"Carrier Name: {carrier['name']}")
    print(f"Line Type: {carrier['type']}")
    
    print("\n--- FORMATS ---")
    formats = result['formats']
    print(f"International: {formats['international']}")
    print(f"National: {formats['national']}")
    print(f"E164: {formats['e164']}")
    
    print("\n" + "=" * 70)
    
    # Also print as JSON
    print("\nJSON Output:")
    print(json.dumps(result, indent=2))
else:
    print(f"Error: {result.get('error')}")
