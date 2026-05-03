from voice.listener import listen
from voice.speaker import speak
from core.command_engine import process_command
from core.logger import log


def main():
    speak("Secure Jarvis Activated")
    log("SYSTEM STARTED")

    running = True

    while running:
        command = listen()

        if command:
            running = process_command(command)

    speak("System shutdown complete")
    log("SYSTEM STOPPED")


if __name__ == "__main__":
    main()