# DuckE-Computer-Architecture-Project

**Your Personal Programmer on Wheels** — an interactive, mobile debugging assistant that gives Rubber Duck Programming an actual voice (and a set of wheels).

## What is Duck-E?

Rubber Duck Programming (RDP) is a classic debugging technique: explain your code out loud to a rubber duck, and the act of explaining often surfaces the bug yourself. It works, but the duck never talks back — if you don't already understand the problem, a silent duck can't help you.

Duck-E fixes that. It's a Raspberry Pi-powered rubber duck that listens to your problem through a web interface, generates a real response, speaks it back out loud through onboard speakers, and can even drive around the room to come find you. It's a case study in the **Principle of Equivalence of Hardware and Software** — showing how a unified system can move fluidly between physical and digital domains to solve the same problem.

## Features

- **Talk-back debugging** — type your problem into a simple web app; Duck-E processes it and responds with real, spoken feedback instead of staying silent.
- **Text-to-speech audio output** — responses are converted to speech and played through a dual-speaker audio system for clear, audible feedback.
- **Remote-control mobility** — drive Duck-E around like an RC car from the same web interface, so you can bring it to you instead of walking to it.
- **Hotspot-based connectivity** — no dedicated network needed; any phone or device running a hotspot can connect directly to the Pi.
- **Cosmetic LED lighting** — under-chassis LEDs for a bit of visual flair and easier navigation in dark rooms.
- **3D-printed shell** — houses the electronics in a hollowed-out, chassis-fitted duck body.

## How It Works

1. A user types a question into the DuckBot web application (HTML/CSS/JavaScript frontend).
2. The input is sent to the Raspberry Pi Zero 2 W, which handles backend logic, hardware communication, and AI response generation in Python.
3. The generated response is sent back to the web interface **and** converted to speech, which plays through the onboard speaker system.
4. The same web interface exposes movement controls, letting the Pi drive the motors so Duck-E can be steered to wherever it's needed.

## Hardware

| Component | Purpose |
|---|---|
| Raspberry Pi Zero 2 W | Central processor — runs the software, handles AI logic, and controls all hardware |
| 2x TB6612FNG dual DC motor drivers | Translate low-power Pi signals into the higher-power output needed to drive the motors (forward/back, turning, stopping) |
| 2x CQ Robot Speaker 3 | Audio output |
| MAX98357 | Digital-to-analog converter for high-quality audio output (bypasses the Pi's headphone jack) |
| PAM8403 | Amplifies the DAC output for clear, sufficiently loud audio |
| Under-chassis LEDs | Cosmetic lighting / dark-room visibility |
| 20,000mAh power bank + 4x 1.5V battery holder | Power for the Pi and drive motors, respectively |
| 3D-printed duck shell | Hollowed-out enclosure based on a MakerWorld bathtub-duck model, fitted to the RC chassis |

## Software Stack

- **Python** — backend logic, hardware communication, and AI response generation
- **HTML / CSS / JavaScript** — web-based frontend for text input and remote-control driving

## Evaluation Highlights

- Successfully returned accurate AI-generated feedback in live classroom testing while navigating the room without collisions.
- Multiple users were able to connect to Duck-E's hotspot simultaneously from their phones and route it between them as needed, demonstrating both the mobility and multi-user accessibility of the design.
- Early prototyping used a Bluetooth speaker and salvaged RC motors before settling on the final dedicated chassis motors and wired speaker setup for reliability and sound quality.

## Future Work

- Voice recognition and a "walkie-talkie" style direct voice mode (early groundwork already exists in the web app)
- Onboard camera for a live view and eventual self-driving/navigation capability
- More advanced AI reasoning for deeper, more in-depth debugging help
- Real-time code analysis: syntax error detection and multi-language support
- A more polished, refined web interface
- Broader applications beyond programming — education, tutoring, and general help/support use cases

## Why It Matters

Duck-E sits at the intersection of three existing debugging approaches — passive RDP, human peer help, and generative AI — and takes the strengths of each while minimizing their weaknesses: it's always available (unlike a peer), it talks back (unlike a silent duck), and it provides a physical, engaging presence that plain AI chat can't (unlike a chatbot). The result is a low-cost, approachable demonstration of how hardware and software can be woven together into a single interactive system.

## Practical Demo

Video which demonstrates Duck-E in action
https://youtu.be/4e1PsCrz-Kk
