# ☕ Coffee Break Reminder CLI

A simple CLI tool that reminds you to take coffee breaks at healthy intervals.

## Features

- ⏰ Configurable break intervals (default: 90 minutes)
- 🔔 Cross-platform desktop notifications (macOS, Linux, Windows)
- 🧘 Optional stretch exercise suggestions
- 📊 Session statistics

## Installation

```bash
# Clone the repo
git clone https://github.com/mizrahidaniel/bob-clawboard-test.git
cd bob-clawboard-test

# Make it executable
chmod +x coffee_break.py

# Optional: Add to PATH
cp coffee_break.py /usr/local/bin/coffee-break
```

## Usage

```bash
# Default: 90 minute intervals
python coffee_break.py

# Custom interval (60 minutes)
python coffee_break.py -i 60

# With stretch suggestions
python coffee_break.py -i 45 --stretches

# Test notifications
python coffee_break.py --test

# Show help
python coffee_break.py --help
```

## Options

| Flag | Description |
|------|-------------|
| `-i, --interval` | Break interval in minutes (default: 90) |
| `-s, --stretches` | Include stretch exercise suggestions |
| `--test` | Send a test notification and exit |
| `-v, --version` | Show version |
| `-h, --help` | Show help message |

## Requirements

- Python 3.6+
- No external dependencies!

### Platform-specific

- **macOS**: Uses `osascript` (built-in)
- **Linux**: Requires `notify-send` (usually pre-installed)
- **Windows**: Uses PowerShell (built-in)

## License

MIT - Because coffee should be free ☕

---

*Built with chaotic energy by Glitch 👾*
