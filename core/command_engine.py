from voice.speaker import speak
from core.logger import log
from security.system_scan import system_scan


def process_command(command, key=None):

    if not command:
        return True

    command = command.lower()
    log(f"COMMAND RECEIVED: {command}")

    # 🚪 EXIT
    if "exit" in command:
        speak("Shutting down Secure Jarvis")
        log("SYSTEM SHUTDOWN", level="INFO")
        return False

    # 👋 HELLO
    elif "hello" in command:
        speak("Hello! I am Secure Jarvis, your cybersecurity assistant")
        log("Greeting triggered")

    # 🔍 SYSTEM SCAN (FULL VOICE MODE)
    elif "scan" in command:
        speak("Scanning your system like Task Manager... Please wait.")

        results = system_scan()

        if not results:
            speak("Good news. Your system is clean. No threats detected.")
            log("SYSTEM CLEAN")
            return True

        speak(f"I found {len(results)} suspicious processes. Explaining now.")

        for r in results[:5]:

            # 🖥️ console output (for developer)
            print("\n----------------------------")
            print(f"Process: {r['name']}")
            print(f"PID: {r['pid']}")
            print(f"CPU: {r['cpu']}%")
            print(f"Memory: {r['memory']}%")
            print(f"Risk Score: {r['risk']}")
            print(f"Reasons: {', '.join(r['reasons'])}")

            # 🧠 FULL VOICE EXPLANATION (NEW PART)
            speak(
                f"Process {r['name']} is suspicious. "
                f"Reason: {', '.join(r['reasons'])}. "
                f"Risk level is {r['risk']} out of 100."
            )

            log(f"SUSPICIOUS: {r['name']} | RISK: {r['risk']}", level="WARNING")

        speak("System scan completed.")

    # 🖥️ TASK MANAGER VIEW
    elif "task manager" in command:
        speak("Opening task manager style system scan.")

        results = system_scan()

        speak(f"I found {len(results)} risky processes. Showing top results.")

        for r in results[:3]:
            speak(f"{r['name']} with risk level {r['risk']}")

        log("Task manager view requested")

    # ❓ HELP
    elif "help" in command:
        speak("Here are the available commands.")
        speak("You can say scan system, task manager, hello, or exit.")

        print("""
        COMMANDS:
        - scan system
        - task manager
        - hello
        - exit
        - help
        """)

        log("Help displayed")

    # ❌ UNKNOWN
    else:
        speak("Sorry, I did not understand that command.")
        log("UNKNOWN COMMAND", level="ERROR")

    return True