"""
test_blueline - MicroPython firmware for Raspberry Pi Pico 2 (RP2350)

Application entry point. MicroPython runs main.py automatically after boot.

Architecture
------------
Every piece of functionality is an asyncio task (cooperative multitasking).
main() creates all tasks and runs them concurrently. Later the tasks will move
into their own modules; for now the only task, blinking_led, lives here.

Hardware
--------
- On-board user LED   : Pin "LED" (GPIO25 on Pico 2)
- Debug UART (UART0)  : GPIO0 = TX, GPIO1 = RX, 115200 8N1
                        -> connected to the debug probe's serial line
"""

import asyncio
import time

from machine import UART, Pin

# --------------------------------------------------------------------------
# Configuration
# --------------------------------------------------------------------------
LED_PIN = "LED"            # on-board user LED of the Pico 2
BLINK_INTERVAL_MS = 1000   # LED toggles every 1 s (1 s on, 1 s off)

DEBUG_UART_ID = 0
DEBUG_UART_BAUD = 115200
DEBUG_UART_TX = 0          # GPIO0
DEBUG_UART_RX = 1          # GPIO1

# --------------------------------------------------------------------------
# Debug logging via UART0 (GPIO0/GPIO1) and USB REPL
# --------------------------------------------------------------------------
debug_uart = UART(
    DEBUG_UART_ID,
    baudrate=DEBUG_UART_BAUD,
    tx=Pin(DEBUG_UART_TX),
    rx=Pin(DEBUG_UART_RX),
)


def log(msg):
    """Write a timestamped line to the debug UART and the USB console."""
    line = "[{:>10} ms] {}".format(time.ticks_ms(), msg)
    debug_uart.write(line + "\r\n")
    print(line)


# --------------------------------------------------------------------------
# Tasks
# --------------------------------------------------------------------------
async def blinking_led(interval_ms=BLINK_INTERVAL_MS):
    """Task: toggle the on-board user LED every interval_ms milliseconds."""
    led = Pin(LED_PIN, Pin.OUT, value=0)
    log("blinking_led: started, interval {} ms".format(interval_ms))
    while True:
        led.toggle()
        log("blinking_led: LED {}".format("on" if led.value() else "off"))
        await asyncio.sleep_ms(interval_ms)


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
async def main():
    log("test_blueline: starting tasks")
    tasks = [
        asyncio.create_task(blinking_led()),
        # further tasks are added here
    ]
    await asyncio.gather(*tasks)


try:
    asyncio.run(main())
except KeyboardInterrupt:
    log("test_blueline: stopped (Ctrl-C)")
finally:
    # Reset the event loop so a re-run from the REPL starts cleanly
    asyncio.new_event_loop()
