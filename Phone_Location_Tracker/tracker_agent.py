#!/usr/bin/env python3
"""
Phone Location Tracker Agent - CLI Interface
Main entry point for the phone location tracking application
"""

import sys
import os
import argparse
import json
from typing import Optional
from colorama import init, Fore, Style
from tabulate import tabulate
from dotenv import load_dotenv

# Initialize colorama for cross-platform colored output
init(autoreset=True)

# Import our modules
from phone_validator import PhoneValidator, validate_phone_number
from location_tracker import LocationTracker, quick_track


class TrackerAgent:
    """Main agent class for phone location tracking"""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the tracker agent"""
        self.tracker = LocationTracker(api_key=api_key)
        self.validator = PhoneValidator()
    
    def display_banner(self):
        """Display application banner"""
        banner = f"""
{Fore.CYAN}╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║        📱 PHONE LOCATION TRACKER AGENT 📍                ║
║                                                           ║
║        Track location information from phone numbers     ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
        print(banner)
    
    def track_single(self, phone_number: str, region: Optional[str] = None, verbose: bool = False):
        """
        Track a single phone number and display results
        
        Args:
            phone_number: Phone number to track
            region: Optional region code
            verbose: Show detailed output
        """
        print(f"\n{Fore.YELLOW}🔍 Tracking phone number: {phone_number}{Style.RESET_ALL}\n")
        
        result = self.tracker.track_location(phone_number, region)
        
        if not result.get("success"):
            print(f"{Fore.RED}❌ Error: {result.get('error')}{Style.RESET_ALL}")
            return
        
        # Display results
        self._display_results(result, verbose)
    
    def _display_results(self, result: dict, verbose: bool = False):
        """Display tracking results in a formatted way"""
        
        # Validation Status
        validation = result.get("validation", {})
        print(f"{Fore.GREEN}✅ VALIDATION STATUS{Style.RESET_ALL}")
        validation_table = [
            ["Valid Number", "✓" if validation.get("is_valid") else "✗"],
            ["Possible Number", "✓" if validation.get("is_possible") else "✗"],
            ["Number Type", validation.get("number_type", "Unknown")]
        ]
        print(tabulate(validation_table, tablefmt="simple"))
        
        # Location Information
        location = result.get("location", {})
        print(f"\n{Fore.CYAN}📍 LOCATION INFORMATION{Style.RESET_ALL}")
        location_table = [
            ["Country", location.get("country", "Unknown")],
            ["Country Code", location.get("country_code", "Unknown")],
            ["Region Code", location.get("region_code", "Unknown")],
            ["Timezones", ", ".join(location.get("timezones", ["Unknown"]))]
        ]
        print(tabulate(location_table, tablefmt="simple"))
        
        # Carrier Information
        carrier = result.get("carrier", {})
        print(f"\n{Fore.MAGENTA}📡 CARRIER INFORMATION{Style.RESET_ALL}")
        carrier_table = [
            ["Carrier Name", carrier.get("name", "Unknown")],
            ["Line Type", carrier.get("type", "Unknown")]
        ]
        print(tabulate(carrier_table, tablefmt="simple"))
        
        # Phone Number Formats
        if verbose:
            formats = result.get("formats", {})
            print(f"\n{Fore.YELLOW}📋 NUMBER FORMATS{Style.RESET_ALL}")
            formats_table = [
                ["International", formats.get("international", "N/A")],
                ["National", formats.get("national", "N/A")],
                ["E164", formats.get("e164", "N/A")]
            ]
            print(tabulate(formats_table, tablefmt="simple"))
        
        # API Data (if available)
        if "api_data" in result and verbose:
            print(f"\n{Fore.BLUE}🌐 ENHANCED API DATA{Style.RESET_ALL}")
            api_data = result.get("api_data", {})
            api_table = [[k, v] for k, v in api_data.items()]
            print(tabulate(api_table, tablefmt="simple"))
    
    def track_batch(self, phone_numbers: list, region: Optional[str] = None, output_file: Optional[str] = None):
        """
        Track multiple phone numbers
        
        Args:
            phone_numbers: List of phone numbers
            region: Optional region code
            output_file: Optional file to save results
        """
        print(f"\n{Fore.YELLOW}🔍 Tracking {len(phone_numbers)} phone numbers...{Style.RESET_ALL}\n")
        
        results = self.tracker.batch_track(phone_numbers, region)
        
        # Display summary
        summary_data = []
        for i, result in enumerate(results, 1):
            if result.get("success"):
                location = result.get("location", {})
                carrier = result.get("carrier", {})
                summary_data.append([
                    i,
                    result.get("phone_number", "N/A"),
                    location.get("country", "Unknown"),
                    carrier.get("name", "Unknown"),
                    "✓" if result.get("validation", {}).get("is_valid") else "✗"
                ])
            else:
                summary_data.append([
                    i,
                    phone_numbers[i-1],
                    "Error",
                    result.get("error", "Unknown"),
                    "✗"
                ])
        
        print(tabulate(summary_data, 
                      headers=["#", "Phone Number", "Country", "Carrier", "Valid"],
                      tablefmt="grid"))
        
        # Save to file if requested
        if output_file:
            self._save_results(results, output_file)
            print(f"\n{Fore.GREEN}💾 Results saved to: {output_file}{Style.RESET_ALL}")
    
    def _save_results(self, results: list, filename: str):
        """Save results to JSON file"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
    
    def interactive_mode(self):
        """Run in interactive mode"""
        self.display_banner()
        print(f"{Fore.GREEN}Interactive Mode - Type 'quit' or 'exit' to stop{Style.RESET_ALL}\n")
        
        while True:
            try:
                phone_number = input(f"{Fore.CYAN}Enter phone number (with country code): {Style.RESET_ALL}").strip()
                
                if phone_number.lower() in ['quit', 'exit', 'q']:
                    print(f"\n{Fore.YELLOW}👋 Goodbye!{Style.RESET_ALL}")
                    break
                
                if not phone_number:
                    continue
                
                self.track_single(phone_number, verbose=True)
                print("\n" + "="*60 + "\n")
                
            except KeyboardInterrupt:
                print(f"\n\n{Fore.YELLOW}👋 Goodbye!{Style.RESET_ALL}")
                break
            except Exception as e:
                print(f"{Fore.RED}❌ Error: {e}{Style.RESET_ALL}")


def main():
    """Main entry point"""
    # Load environment variables
    load_dotenv()
    api_key = os.getenv("PHONE_API_KEY")
    
    parser = argparse.ArgumentParser(
        description="Phone Location Tracker Agent - Track location from phone numbers",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Track a single number
  python tracker_agent.py -n "+1234567890"
  
  # Track with region code
  python tracker_agent.py -n "1234567890" -r US
  
  # Track multiple numbers
  python tracker_agent.py -n "+1234567890" "+9876543210"
  
  # Interactive mode
  python tracker_agent.py -i
  
  # Verbose output
  python tracker_agent.py -n "+1234567890" -v
  
  # Save results to file
  python tracker_agent.py -n "+1234567890" -o results.json
        """
    )
    
    parser.add_argument("-n", "--number", nargs="+", help="Phone number(s) to track")
    parser.add_argument("-r", "--region", help="Region code (e.g., US, IN, GB)")
    parser.add_argument("-i", "--interactive", action="store_true", help="Run in interactive mode")
    parser.add_argument("-v", "--verbose", action="store_true", help="Show detailed output")
    parser.add_argument("-o", "--output", help="Save results to JSON file")
    parser.add_argument("--api-key", help="API key for enhanced location data")
    
    args = parser.parse_args()
    
    # Use API key from args or environment
    api_key = args.api_key or api_key
    
    # Initialize agent
    agent = TrackerAgent(api_key=api_key)
    
    # Interactive mode
    if args.interactive:
        agent.interactive_mode()
        return
    
    # Single or batch tracking
    if args.number:
        if len(args.number) == 1:
            agent.track_single(args.number[0], args.region, args.verbose)
        else:
            agent.track_batch(args.number, args.region, args.output)
    else:
        # No arguments, show banner and help
        agent.display_banner()
        parser.print_help()


if __name__ == "__main__":
    main()
