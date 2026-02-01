#!/usr/bin/env python3
"""
Coffee Break Reminder CLI ☕
Reminds you to take coffee breaks at healthy intervals.
"""

import argparse
import time
import sys
import subprocess
import platform
from datetime import datetime, timedelta


def send_notification(title: str, message: str):
    """Send a desktop notification (cross-platform)."""
    system = platform.system()
    
    if system == "Darwin":  # macOS
        subprocess.run([
            "osascript", "-e",
            f'display notification "{message}" with title "{title}"'
        ], capture_output=True)
    elif system == "Linux":
        subprocess.run(["notify-send", title, message], capture_output=True)
    elif system == "Windows":
        # PowerShell notification
        ps_script = f'''
        [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null
        $template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02)
        $template.SelectSingleNode("//text[@id='1']").InnerText = "{title}"
        $template.SelectSingleNode("//text[@id='2']").InnerText = "{message}"
        '''
        subprocess.run(["powershell", "-Command", ps_script], capture_output=True)
    else:
        print(f"[{title}] {message}")


STRETCHES = [
    "🙆 Stretch your arms above your head",
    "🔄 Roll your shoulders backwards 10 times",
    "👀 Look away from screen, focus on something far away",
    "🚶 Take a short walk around the room",
    "🧘 Do 5 deep breaths",
    "💪 Stretch your wrists and fingers",
    "🦵 Stand up and touch your toes",
]


def get_stretch_suggestion() -> str:
    """Get a random stretch suggestion."""
    import random
    return random.choice(STRETCHES)


def run_reminder(interval_minutes: int, with_stretches: bool):
    """Run the coffee break reminder loop."""
    coffee_count = 0
    
    print(f"☕ Coffee Break Reminder started!")
    print(f"   Interval: {interval_minutes} minutes")
    print(f"   Stretches: {'enabled' if with_stretches else 'disabled'}")
    print(f"   Press Ctrl+C to stop\n")
    
    try:
        while True:
            next_break = datetime.now() + timedelta(minutes=interval_minutes)
            print(f"⏰ Next break at {next_break.strftime('%H:%M:%S')}")
            
            time.sleep(interval_minutes * 60)
            
            coffee_count += 1
            message = f"Time for coffee #{coffee_count}!"
            
            if with_stretches:
                stretch = get_stretch_suggestion()
                message += f"\n{stretch}"
            
            send_notification("☕ Coffee Break!", message)
            print(f"\n☕ BREAK TIME! (Coffee #{coffee_count})")
            if with_stretches:
                print(f"   {get_stretch_suggestion()}")
            print()
            
    except KeyboardInterrupt:
        print(f"\n\n📊 Session Stats:")
        print(f"   Total coffees: {coffee_count}")
        print(f"   Stay caffeinated! ☕")
        sys.exit(0)


def main():
    parser = argparse.ArgumentParser(
        description="☕ Coffee Break Reminder - Stay caffeinated and healthy!",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  coffee_break.py                    # Default: 90 minute intervals
  coffee_break.py -i 60              # 60 minute intervals  
  coffee_break.py -i 45 --stretches  # 45 min with stretch suggestions
  coffee_break.py --stats            # Show session statistics
        """
    )
    
    parser.add_argument(
        "-i", "--interval",
        type=int,
        default=90,
        help="Break interval in minutes (default: 90)"
    )
    
    parser.add_argument(
        "-s", "--stretches",
        action="store_true",
        help="Include stretch exercise suggestions with each break"
    )
    
    parser.add_argument(
        "--test",
        action="store_true", 
        help="Send a test notification and exit"
    )
    
    parser.add_argument(
        "-v", "--version",
        action="version",
        version="☕ Coffee Break Reminder v1.0.0"
    )
    
    args = parser.parse_args()
    
    if args.test:
        print("Sending test notification...")
        send_notification("☕ Test!", "Your notifications are working!")
        print("Done! Check your notifications.")
        return
    
    if args.interval < 1:
        print("Error: Interval must be at least 1 minute")
        sys.exit(1)
    
    run_reminder(args.interval, args.stretches)


if __name__ == "__main__":
    main()


def run_daemon():
    """Run as background daemon (Unix only)."""
    import os
    if platform.system() == "Windows":
        print("Daemon mode not supported on Windows")
        sys.exit(1)
    
    pid = os.fork()
    if pid > 0:
        print(f"☕ Daemon started with PID {pid}")
        sys.exit(0)
    
    os.setsid()
    run_reminder(90, True)
