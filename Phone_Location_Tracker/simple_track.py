#!/usr/bin/env python3
"""
Simple phone number tracker using only phonenumbers library
"""

import phonenumbers
from phonenumbers import geocoder, carrier, timezone
import json

def track_phone_number(phone_number_str):
    """Track location information for a phone number"""
    
    try:
        # Parse the phone number
        phone_number = phonenumbers.parse(phone_number_str, None)
        
        # Get various information
        is_valid = phonenumbers.is_valid_number(phone_number)
        is_possible = phonenumbers.is_possible_number(phone_number)
        number_type = phonenumbers.number_type(phone_number)
        
        # Type mapping
        type_map = {
            0: "FIXED_LINE",
            1: "MOBILE",
            2: "FIXED_LINE_OR_MOBILE",
            3: "TOLL_FREE",
            4: "PREMIUM_RATE",
            5: "SHARED_COST",
            6: "VOIP",
            7: "PERSONAL_NUMBER",
            8: "PAGER",
            9: "UAN",
            10: "VOICEMAIL",
            -1: "UNKNOWN"
        }
        
        # Get location and carrier info
        location = geocoder.description_for_number(phone_number, "en")
        carrier_name = carrier.name_for_number(phone_number, "en")
        timezones_list = timezone.time_zones_for_number(phone_number)
        
        # Get region code
        region_code = phonenumbers.region_code_for_number(phone_number)
        country_code = phone_number.country_code
        
        # Format the number in different ways
        international_format = phonenumbers.format_number(phone_number, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
        national_format = phonenumbers.format_number(phone_number, phonenumbers.PhoneNumberFormat.NATIONAL)
        e164_format = phonenumbers.format_number(phone_number, phonenumbers.PhoneNumberFormat.E164)
        
        # Compile results
        result = {
            "success": True,
            "phone_number": international_format,
            "validation": {
                "is_valid": is_valid,
                "is_possible": is_possible,
                "number_type": type_map.get(number_type, "UNKNOWN")
            },
            "location": {
                "country": location if location else "Unknown",
                "country_code": f"+{country_code}",
                "region_code": region_code,
                "timezones": list(timezones_list)
            },
            "carrier": {
                "name": carrier_name if carrier_name else "Unknown",
                "type": type_map.get(number_type, "UNKNOWN")
            },
            "formats": {
                "international": international_format,
                "national": national_format,
                "e164": e164_format
            }
        }
        
        return result
        
    except phonenumbers.NumberParseException as e:
        return {
            "success": False,
            "error": f"Invalid phone number: {str(e)}",
            "phone_number": phone_number_str
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Error: {str(e)}",
            "phone_number": phone_number_str
        }


if __name__ == "__main__":
    # Track the phone number
    phone_number = "+17078564063"
    
    print("=" * 70)
    print("PHONE LOCATION TRACKING RESULTS")
    print("=" * 70)
    print(f"\nTracking: {phone_number}\n")
    
    result = track_phone_number(phone_number)
    
    if result.get("success"):
        print(f"Phone Number: {result['phone_number']}")
        
        print("\n--- VALIDATION ---")
        validation = result['validation']
        print(f"Valid: {'✓' if validation['is_valid'] else '✗'}")
        print(f"Possible: {'✓' if validation['is_possible'] else '✗'}")
        print(f"Number Type: {validation['number_type']}")
        
        print("\n--- LOCATION ---")
        location = result['location']
        print(f"Country: {location['country']}")
        print(f"Country Code: {location['country_code']}")
        print(f"Region Code: {location['region_code']}")
        print(f"Timezones: {', '.join(location['timezones']) if location['timezones'] else 'Unknown'}")
        
        print("\n--- CARRIER ---")
        carrier_info = result['carrier']
        print(f"Carrier Name: {carrier_info['name']}")
        print(f"Line Type: {carrier_info['type']}")
        
        print("\n--- FORMATS ---")
        formats = result['formats']
        print(f"International: {formats['international']}")
        print(f"National: {formats['national']}")
        print(f"E164: {formats['e164']}")
        
        print("\n" + "=" * 70)
        print("\nJSON Output:")
        print(json.dumps(result, indent=2))
        print("=" * 70)
    else:
        print(f"❌ Error: {result.get('error')}")
