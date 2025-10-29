"""
Phone Number Validator Module
Handles phone number parsing, validation, and basic information extraction
"""

import phonenumbers
from phonenumbers import geocoder, carrier, timezone
from typing import Dict, Optional, List


class PhoneValidator:
    """Validates and extracts basic information from phone numbers"""
    
    def __init__(self):
        self.valid = False
        self.phone_number = None
        
    def parse_number(self, number: str, region: Optional[str] = None) -> bool:
        """
        Parse and validate a phone number
        
        Args:
            number: Phone number string (can include country code)
            region: ISO 3166-1 alpha-2 country code (e.g., 'US', 'IN', 'GB')
        
        Returns:
            bool: True if number is valid, False otherwise
        """
        try:
            self.phone_number = phonenumbers.parse(number, region)
            self.valid = phonenumbers.is_valid_number(self.phone_number)
            return self.valid
        except phonenumbers.NumberParseException as e:
            print(f"❌ Error parsing number: {e}")
            self.valid = False
            return False
    
    def get_basic_info(self) -> Dict[str, any]:
        """
        Extract basic information from the parsed phone number
        
        Returns:
            Dictionary containing phone number details
        """
        if not self.valid or not self.phone_number:
            return {"error": "Invalid or unparsed phone number"}
        
        info = {
            "valid": self.valid,
            "international_format": phonenumbers.format_number(
                self.phone_number, 
                phonenumbers.PhoneNumberFormat.INTERNATIONAL
            ),
            "national_format": phonenumbers.format_number(
                self.phone_number, 
                phonenumbers.PhoneNumberFormat.NATIONAL
            ),
            "e164_format": phonenumbers.format_number(
                self.phone_number, 
                phonenumbers.PhoneNumberFormat.E164
            ),
            "country_code": self.phone_number.country_code,
            "national_number": self.phone_number.national_number,
            "location": geocoder.description_for_number(self.phone_number, "en"),
            "carrier": carrier.name_for_number(self.phone_number, "en"),
            "timezones": timezone.time_zones_for_number(self.phone_number),
            "number_type": self._get_number_type(),
            "is_possible": phonenumbers.is_possible_number(self.phone_number)
        }
        
        return info
    
    def _get_number_type(self) -> str:
        """Get the type of phone number (mobile, fixed line, etc.)"""
        if not self.phone_number:
            return "Unknown"
        
        number_type = phonenumbers.number_type(self.phone_number)
        type_mapping = {
            phonenumbers.PhoneNumberType.MOBILE: "Mobile",
            phonenumbers.PhoneNumberType.FIXED_LINE: "Fixed Line",
            phonenumbers.PhoneNumberType.FIXED_LINE_OR_MOBILE: "Fixed Line or Mobile",
            phonenumbers.PhoneNumberType.TOLL_FREE: "Toll Free",
            phonenumbers.PhoneNumberType.PREMIUM_RATE: "Premium Rate",
            phonenumbers.PhoneNumberType.SHARED_COST: "Shared Cost",
            phonenumbers.PhoneNumberType.VOIP: "VoIP",
            phonenumbers.PhoneNumberType.PERSONAL_NUMBER: "Personal Number",
            phonenumbers.PhoneNumberType.PAGER: "Pager",
            phonenumbers.PhoneNumberType.UAN: "UAN",
            phonenumbers.PhoneNumberType.VOICEMAIL: "Voicemail",
            phonenumbers.PhoneNumberType.UNKNOWN: "Unknown"
        }
        
        return type_mapping.get(number_type, "Unknown")
    
    def get_region_code(self) -> Optional[str]:
        """Get the region code for the phone number"""
        if not self.phone_number:
            return None
        return phonenumbers.region_code_for_number(self.phone_number)
    
    def format_number(self, format_type: str = "international") -> str:
        """
        Format the phone number in different styles
        
        Args:
            format_type: 'international', 'national', or 'e164'
        
        Returns:
            Formatted phone number string
        """
        if not self.valid or not self.phone_number:
            return "Invalid number"
        
        format_map = {
            "international": phonenumbers.PhoneNumberFormat.INTERNATIONAL,
            "national": phonenumbers.PhoneNumberFormat.NATIONAL,
            "e164": phonenumbers.PhoneNumberFormat.E164
        }
        
        format_enum = format_map.get(format_type.lower(), phonenumbers.PhoneNumberFormat.INTERNATIONAL)
        return phonenumbers.format_number(self.phone_number, format_enum)


def validate_phone_number(number: str, region: Optional[str] = None) -> Dict[str, any]:
    """
    Convenience function to validate and get info for a phone number
    
    Args:
        number: Phone number string
        region: Optional region code
    
    Returns:
        Dictionary with phone number information
    """
    validator = PhoneValidator()
    if validator.parse_number(number, region):
        return validator.get_basic_info()
    else:
        return {"error": "Invalid phone number", "valid": False}
