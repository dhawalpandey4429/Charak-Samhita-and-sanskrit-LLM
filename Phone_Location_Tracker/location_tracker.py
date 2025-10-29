"""
Location Tracker Module
Provides advanced location tracking capabilities using various APIs
"""

import requests
import json
from typing import Dict, Optional
from phone_validator import PhoneValidator


class LocationTracker:
    """Tracks location information for phone numbers using multiple data sources"""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the location tracker
        
        Args:
            api_key: Optional API key for premium services (NumVerify, etc.)
        """
        self.api_key = api_key
        self.validator = PhoneValidator()
    
    def track_location(self, phone_number: str, region: Optional[str] = None) -> Dict[str, any]:
        """
        Track location for a given phone number
        
        Args:
            phone_number: Phone number to track
            region: Optional region code for parsing
        
        Returns:
            Dictionary containing location and phone information
        """
        # First validate the number
        if not self.validator.parse_number(phone_number, region):
            return {
                "success": False,
                "error": "Invalid phone number format",
                "phone_number": phone_number
            }
        
        # Get basic info from phonenumbers library
        basic_info = self.validator.get_basic_info()
        
        # Compile comprehensive location data
        location_data = {
            "success": True,
            "phone_number": basic_info.get("international_format"),
            "validation": {
                "is_valid": basic_info.get("valid"),
                "is_possible": basic_info.get("is_possible"),
                "number_type": basic_info.get("number_type")
            },
            "location": {
                "country": basic_info.get("location", "Unknown"),
                "country_code": f"+{basic_info.get('country_code')}",
                "region_code": self.validator.get_region_code(),
                "timezones": basic_info.get("timezones", [])
            },
            "carrier": {
                "name": basic_info.get("carrier", "Unknown"),
                "type": basic_info.get("number_type")
            },
            "formats": {
                "international": basic_info.get("international_format"),
                "national": basic_info.get("national_format"),
                "e164": basic_info.get("e164_format")
            }
        }
        
        # Try to get additional location data from API if available
        if self.api_key:
            api_data = self._fetch_api_location(basic_info.get("e164_format"))
            if api_data:
                location_data["api_data"] = api_data
        
        return location_data
    
    def _fetch_api_location(self, phone_number: str) -> Optional[Dict]:
        """
        Fetch location data from external API (NumVerify example)
        
        Args:
            phone_number: E164 formatted phone number
        
        Returns:
            API response data or None
        """
        if not self.api_key:
            return None
        
        try:
            # NumVerify API example (requires API key)
            url = f"http://apilayer.net/api/validate"
            params = {
                "access_key": self.api_key,
                "number": phone_number,
                "format": 1
            }
            
            response = requests.get(url, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("valid"):
                    return {
                        "country_name": data.get("country_name"),
                        "country_code": data.get("country_code"),
                        "location": data.get("location"),
                        "carrier": data.get("carrier"),
                        "line_type": data.get("line_type")
                    }
        except requests.RequestException as e:
            print(f"⚠️ API request failed: {e}")
        
        return None
    
    def get_approximate_coordinates(self, phone_number: str, region: Optional[str] = None) -> Dict[str, any]:
        """
        Get approximate geographic coordinates based on country/region
        Note: This provides country-level coordinates, not precise location
        
        Args:
            phone_number: Phone number to lookup
            region: Optional region code
        
        Returns:
            Dictionary with approximate coordinates
        """
        if not self.validator.parse_number(phone_number, region):
            return {"error": "Invalid phone number"}
        
        region_code = self.validator.get_region_code()
        location_name = self.validator.get_basic_info().get("location", "Unknown")
        
        # Country-level approximate coordinates (examples)
        country_coords = {
            "US": {"lat": 37.0902, "lon": -95.7129, "name": "United States"},
            "IN": {"lat": 20.5937, "lon": 78.9629, "name": "India"},
            "GB": {"lat": 55.3781, "lon": -3.4360, "name": "United Kingdom"},
            "CA": {"lat": 56.1304, "lon": -106.3468, "name": "Canada"},
            "AU": {"lat": -25.2744, "lon": 133.7751, "name": "Australia"},
            "DE": {"lat": 51.1657, "lon": 10.4515, "name": "Germany"},
            "FR": {"lat": 46.2276, "lon": 2.2137, "name": "France"},
            "JP": {"lat": 36.2048, "lon": 138.2529, "name": "Japan"},
            "CN": {"lat": 35.8617, "lon": 104.1954, "name": "China"},
            "BR": {"lat": -14.2350, "lon": -51.9253, "name": "Brazil"}
        }
        
        coords = country_coords.get(region_code, {
            "lat": None, 
            "lon": None, 
            "name": location_name
        })
        
        return {
            "region_code": region_code,
            "location": location_name,
            "coordinates": coords,
            "note": "Coordinates are approximate (country-level) for privacy reasons"
        }
    
    def batch_track(self, phone_numbers: list, region: Optional[str] = None) -> list:
        """
        Track multiple phone numbers at once
        
        Args:
            phone_numbers: List of phone numbers
            region: Optional default region code
        
        Returns:
            List of tracking results
        """
        results = []
        for number in phone_numbers:
            result = self.track_location(number, region)
            results.append(result)
        
        return results
    
    def get_timezone_info(self, phone_number: str, region: Optional[str] = None) -> Dict[str, any]:
        """
        Get detailed timezone information for a phone number
        
        Args:
            phone_number: Phone number to lookup
            region: Optional region code
        
        Returns:
            Dictionary with timezone details
        """
        if not self.validator.parse_number(phone_number, region):
            return {"error": "Invalid phone number"}
        
        basic_info = self.validator.get_basic_info()
        timezones = basic_info.get("timezones", [])
        
        return {
            "phone_number": basic_info.get("international_format"),
            "location": basic_info.get("location"),
            "timezones": timezones,
            "primary_timezone": timezones[0] if timezones else "Unknown"
        }


def quick_track(phone_number: str, region: Optional[str] = None, api_key: Optional[str] = None) -> Dict[str, any]:
    """
    Convenience function for quick location tracking
    
    Args:
        phone_number: Phone number to track
        region: Optional region code
        api_key: Optional API key for enhanced data
    
    Returns:
        Location tracking results
    """
    tracker = LocationTracker(api_key=api_key)
    return tracker.track_location(phone_number, region)
