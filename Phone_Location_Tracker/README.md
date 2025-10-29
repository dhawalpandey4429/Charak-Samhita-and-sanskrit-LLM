# 📱 Phone Location Tracker Agent 📍

A powerful Python-based agent that tracks location information from phone numbers. This tool validates phone numbers, extracts carrier information, determines geographic location, and provides timezone data.

## ✨ Features

- **Phone Number Validation**: Validates phone numbers using international standards
- **Location Tracking**: Determines country, region, and approximate location
- **Carrier Detection**: Identifies the carrier/operator for mobile numbers
- **Timezone Information**: Provides timezone data for the phone number's location
- **Multiple Formats**: Displays phone numbers in international, national, and E164 formats
- **Batch Processing**: Track multiple phone numbers at once
- **Interactive Mode**: User-friendly CLI interface
- **API Integration**: Optional integration with premium APIs for enhanced data
- **Export Results**: Save tracking results to JSON files

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. **Clone or navigate to the project directory**:
```bash
cd Phone_Location_Tracker
```

2. **Install required dependencies**:
```bash
pip install -r requirements.txt
```

3. **Configure API keys (Optional)**:
```bash
cp .env.example .env
# Edit .env and add your API key if you have one
```

## 📖 Usage

### Command Line Interface

#### Track a Single Phone Number
```bash
python tracker_agent.py -n "+1234567890"
```

#### Track with Region Code
If the number doesn't include a country code:
```bash
python tracker_agent.py -n "1234567890" -r US
```

#### Track Multiple Numbers
```bash
python tracker_agent.py -n "+1234567890" "+919876543210" "+447700900000"
```

#### Interactive Mode
```bash
python tracker_agent.py -i
```

#### Verbose Output
Get detailed information including all number formats:
```bash
python tracker_agent.py -n "+1234567890" -v
```

#### Save Results to File
```bash
python tracker_agent.py -n "+1234567890" -o results.json
```

#### Batch Processing with Output
```bash
python tracker_agent.py -n "+1234567890" "+919876543210" -o batch_results.json
```

### Python API

You can also use the tracker programmatically in your Python code:

```python
from location_tracker import LocationTracker, quick_track
from phone_validator import validate_phone_number

# Quick tracking
result = quick_track("+1234567890")
print(result)

# Using the tracker class
tracker = LocationTracker()
location_data = tracker.track_location("+1234567890")
print(location_data)

# Get timezone information
timezone_info = tracker.get_timezone_info("+1234567890")
print(timezone_info)

# Batch tracking
numbers = ["+1234567890", "+919876543210", "+447700900000"]
results = tracker.batch_track(numbers)
for result in results:
    print(result)

# Simple validation
info = validate_phone_number("+1234567890")
print(info)
```

## 📊 Output Format

The tracker provides comprehensive information:

### Validation Status
- ✓ Valid Number
- ✓ Possible Number
- Number Type (Mobile, Fixed Line, etc.)

### Location Information
- Country name
- Country code (+1, +91, etc.)
- Region code (US, IN, GB, etc.)
- Timezones

### Carrier Information
- Carrier/Operator name
- Line type

### Number Formats
- International format: +1 234-567-8900
- National format: (234) 567-8900
- E164 format: +11234567890

## 🔧 Configuration

### API Keys (Optional)

For enhanced location data, you can use premium APIs like NumVerify:

1. Sign up at [NumVerify](https://numverify.com/) or similar service
2. Get your API key
3. Add it to `.env` file:
```
PHONE_API_KEY=your_actual_api_key_here
```

Or pass it via command line:
```bash
python tracker_agent.py -n "+1234567890" --api-key YOUR_API_KEY
```

**Note**: The basic functionality works perfectly without an API key using the phonenumbers library.

## 📝 Examples

### Example 1: US Number
```bash
python tracker_agent.py -n "+12025551234" -v
```

Output:
```
✅ VALIDATION STATUS
Valid Number      ✓
Possible Number   ✓
Number Type       Mobile

📍 LOCATION INFORMATION
Country           United States
Country Code      +1
Region Code       US
Timezones         America/New_York

📡 CARRIER INFORMATION
Carrier Name      Verizon
Line Type         Mobile
```

### Example 2: Indian Number
```bash
python tracker_agent.py -n "+919876543210"
```

### Example 3: Batch Processing
```bash
python tracker_agent.py -n "+12025551234" "+919876543210" "+447700900000" -o results.json
```

## 🛠️ Module Structure

```
Phone_Location_Tracker/
├── tracker_agent.py          # Main CLI application
├── location_tracker.py       # Location tracking logic
├── phone_validator.py        # Phone number validation
├── requirements.txt          # Python dependencies
├── .env.example             # Environment configuration template
└── README.md                # This file
```

## 🔒 Privacy & Legal Notice

**Important**: This tool is designed for legitimate purposes only:

- ✅ Validating phone numbers for business applications
- ✅ Identifying country/region for international calling
- ✅ Detecting carrier information for SMS routing
- ✅ Educational and research purposes

**This tool does NOT**:
- ❌ Provide real-time GPS tracking
- ❌ Access private user data
- ❌ Violate privacy laws
- ❌ Track individuals without consent

The location information provided is based on:
- Country code analysis
- Carrier database lookups
- Public telecommunications data
- Geographic region associated with the number

**Always comply with local laws and regulations regarding phone number lookup and data privacy.**

## 🐛 Troubleshooting

### Common Issues

1. **"Invalid phone number format"**
   - Ensure you include the country code (e.g., +1 for US)
   - Use the `-r` flag to specify region if country code is missing

2. **"Module not found"**
   - Run `pip install -r requirements.txt`
   - Ensure you're in the correct directory

3. **API errors**
   - Check your API key in `.env` file
   - Verify your API subscription is active
   - The tool works without API keys for basic functionality

## 📚 Dependencies

- **phonenumbers**: Phone number parsing and validation
- **requests**: HTTP requests for API calls
- **python-dotenv**: Environment variable management
- **colorama**: Cross-platform colored terminal output
- **tabulate**: Pretty table formatting

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is provided as-is for educational and legitimate business purposes.

## 🔗 Resources

- [libphonenumber](https://github.com/google/libphonenumber) - Google's phone number library
- [NumVerify API](https://numverify.com/) - Phone number validation API
- [OpenCelliD](https://opencellid.org/) - Cell tower database

## 💡 Tips

1. **Always include country codes** for best results (+1, +91, +44, etc.)
2. **Use quotes** around phone numbers in the command line
3. **Interactive mode** is great for testing multiple numbers
4. **Batch processing** is efficient for large datasets
5. **Verbose mode** provides maximum detail

## 📞 Support

For issues, questions, or suggestions, please create an issue in the project repository.

---

**Made with ❤️ for legitimate phone number validation and location tracking**
