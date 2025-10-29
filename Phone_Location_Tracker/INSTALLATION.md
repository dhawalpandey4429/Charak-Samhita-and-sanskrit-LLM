# Installation Guide

## Prerequisites

Before using the Phone Location Tracker, you need to install the required dependencies.

## Installation Steps

### Option 1: Using pip (Recommended)

```bash
# Navigate to the project directory
cd Phone_Location_Tracker

# Install dependencies
pip install -r requirements.txt
```

### Option 2: Using pip3

```bash
pip3 install -r requirements.txt
```

### Option 3: Using Python module

```bash
python -m pip install -r requirements.txt
```

or

```bash
python3 -m pip install -r requirements.txt
```

### Option 4: Install packages individually

If you encounter issues with the requirements file, install packages one by one:

```bash
pip install phonenumbers==8.13.26
pip install requests==2.31.0
pip install python-dotenv==1.0.0
pip install colorama==0.4.6
pip install tabulate==0.9.0
```

## Verify Installation

After installation, run the test suite:

```bash
python test_tracker.py
```

or

```bash
python3 test_tracker.py
```

If all tests pass, you're ready to use the tracker!

## Quick Start

### Interactive Mode
```bash
python tracker_agent.py -i
```

### Track a Number
```bash
python tracker_agent.py -n "+14155552671"
```

### Get Help
```bash
python tracker_agent.py --help
```

## Troubleshooting

### Issue: "No module named 'pip'"

**Solution**: Install pip first
```bash
# On Ubuntu/Debian
sudo apt-get install python3-pip

# On macOS
python3 -m ensurepip --upgrade

# On Windows
python -m ensurepip --upgrade
```

### Issue: "Permission denied"

**Solution**: Use --user flag
```bash
pip install --user -r requirements.txt
```

### Issue: "Command not found: python"

**Solution**: Use python3 instead
```bash
python3 tracker_agent.py -n "+14155552671"
```

### Issue: Dependencies conflict

**Solution**: Use a virtual environment
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## System Requirements

- **Python**: 3.7 or higher
- **Operating System**: Linux, macOS, or Windows
- **Internet**: Required for API-based lookups (optional)
- **Disk Space**: ~50MB for dependencies

## Next Steps

Once installed, check out the [README.md](README.md) for usage examples and features.
