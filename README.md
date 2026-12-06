# test_blueline

MicroPython firmware for the Raspberry Pi Pico 2 (RP2350).
Functionality is implemented as asyncio tasks.

## Tasks

| Task           | File      | Function                               |
|----------------|-----------|----------------------------------------|
| `blinking_led` | `main.py` | Toggles the on-board LED every 1 s     |

## Hardware

- User LED: on-board (`Pin("LED")`, GPIO25)
- Debug UART0: GPIO0 = TX, GPIO1 = RX, 115200 8N1 (debug probe serial)

## Setup

1. Flash MicroPython for **RPI_PICO2** (hold BOOTSEL, plug in, copy the `.uf2`
   from https://micropython.org/download/RPI_PICO2/ onto the `RP2350` drive).
2. Host tools:
   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements-dev.txt
   ```

## Run / deploy

```sh
mpremote connect auto run main.py                   # test run from RAM
mpremote connect auto cp main.py :main.py + reset   # install permanently
```

Debug output on the probe's serial port (macOS):
```sh
screen /dev/tty.usbmodemXXXX 115200    # exit with Ctrl-A, K
```

Note: if the debug probe is also plugged in via USB, `connect auto` may pick
the probe instead of the Pico. Use `mpremote devs` to list ports and replace
`auto` with the Pico's port (e.g. `connect /dev/tty.usbmodem1101`).
