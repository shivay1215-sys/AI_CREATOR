from datetime import datetime

PROJECT_NAME = "AI_CREATOR"

def show_status():
    print("\n===== AI_CREATOR STATUS =====")
    print("Project:", PROJECT_NAME)
    print("Status: Initial setup complete")
    print("Time:", datetime.now().strftime("%d-%m-%Y %H:%M"))
    print("Modules:")
    print("  [1] Trend Research - Pending")
    print("  [2] Content Writer - Pending")
    print("  [3] Video Creator - Pending")
    print("  [4] Auto Editor - Pending")
    print("  [5] Approval System - Pending")
    print("  [6] Upload System - Pending")
    print("============================\n")

def main():
    print("AI_CREATOR Brain started.")
    show_status()
    print("Brain is ready for future modules.")

if __name__ == "__main__":
    main()
