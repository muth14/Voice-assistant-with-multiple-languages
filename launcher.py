#!/usr/bin/env python3
"""
Launcher for the Multilingual NLP Assistant
Choose between GUI (tkinter) and CLI modes
"""

import sys
import argparse
from pathlib import Path


def print_banner():
    """Print welcome banner"""
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║     🌐 Multilingual NLP Assistant - Launcher 🌐           ║
    ║                                                           ║
    ║  Supported Languages: English, Tamil, Hindi, French      ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def run_gui():
    """Launch the tkinter GUI"""
    try:
        from gui import main
        print("Starting GUI interface...")
        main()
    except ImportError as e:
        print(f"❌ Error: Could not import GUI module: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error starting GUI: {e}")
        sys.exit(1)


def run_cli(cycles=3):
    """Launch the CLI interface"""
    try:
        from main import run_session
        print(f"Starting CLI interface ({cycles} interaction cycle(s))...\n")
        
        for cycle in range(cycles):
            print(f"\n{'='*60}")
            print(f"Cycle {cycle + 1}/{cycles}")
            print(f"{'='*60}\n")
            run_session()
            
        print(f"\n{'='*60}")
        print(f"✓ Completed {cycles} interaction cycle(s)!")
        print(f"{'='*60}\n")
        
    except ImportError as e:
        print(f"❌ Error: Could not import CLI module: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error running CLI: {e}")
        sys.exit(1)


def interactive_menu():
    """Interactive menu for choosing mode"""
    print("\nChoose your interface:")
    print("  1. 🖥️  GUI Mode (Tkinter)")
    print("  2. 💻 CLI Mode (Command Line)")
    print("  3. ❌ Exit")
    
    while True:
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            return "gui"
        elif choice == "2":
            return "cli"
        elif choice == "3":
            print("Goodbye! 👋")
            sys.exit(0)
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")


def main():
    """Main launcher function"""
    print_banner()
    
    parser = argparse.ArgumentParser(
        description="Multilingual NLP Assistant Launcher",
        epilog="Examples:\n"
               "  python launcher.py --gui\n"
               "  python launcher.py --cli --cycles 5\n"
               "  python launcher.py",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        "--gui",
        action="store_true",
        help="Launch GUI mode (tkinter)"
    )
    parser.add_argument(
        "--cli",
        action="store_true",
        help="Launch CLI mode"
    )
    parser.add_argument(
        "--cycles",
        type=int,
        default=3,
        help="Number of interaction cycles for CLI mode (default: 3)"
    )
    parser.add_argument(
        "--test-text",
        type=str,
        help="Use this text as input instead of microphone (CLI testing)"
    )
    
    args = parser.parse_args()
    
    # Determine mode
    if args.gui and args.cli:
        print("❌ Error: Cannot use both --gui and --cli flags")
        sys.exit(1)
    elif args.gui:
        mode = "gui"
    elif args.cli:
        mode = "cli"
    else:
        mode = interactive_menu()
    
    # Run selected mode
    if mode == "gui":
        print("\n" + "="*60)
        run_gui()
    elif mode == "cli":
        print("\n" + "="*60)
        if args.test_text:
            print(f"Testing with text: '{args.test_text}'\n")
            from main import run_session
            run_session(fallback_text=args.test_text)
        else:
            run_cli(args.cycles)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️  Interrupted by user. Goodbye! 👋")
        sys.exit(0)
