# 📞 VoIP Synthetic Communication Data Generator using SimPy

A **Python-based synthetic VoIP communication session generator** built using the **SimPy discrete-event simulation framework**. The simulator models realistic SIP-based communication sessions, generates protocol-aware synthetic datasets, and exports communication records and event logs in CSV format.

The project simulates end-to-end VoIP call scenarios, including user registration, SIP signaling, RTP/SRTP media exchange, multiple codecs, encryption, and diverse call outcomes while maintaining protocol consistency through dependency validation.

---

## 📌 Features

- SimPy-based discrete event simulation
- Realistic SIP signaling workflow
- Synthetic VoIP communication session generation
- Multiple signaling and media protocols
- Multiple voice codecs with codec metadata
- RTP/SRTP media simulation
- Encrypted and non-encrypted sessions
- Multiple communication scenarios
- Dependency validation engine
- Packet count estimation
- Voice Activity Detection (VAD)
- Comfort Noise (RFC 3389) support
- Human-readable timestamps
- Event logging
- CSV dataset generation
- Statistical summary generation

---

# Installation

Clone the repository

```bash
git clone https://github.com/anya-yaya/VoIP-Synthetic-Data-Generator.git
```

Move into the project

```bash
cd VoIP-Synthetic-Data-Generator
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

Windows

```bash
venv\Scripts\activate
```
Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Simulator

```bash
python main.py
```

The simulator will

- Register users
- Generate communication sessions
- Execute SimPy events
- Validate dependencies
- Generate datasets
- Export event logs
- Print summary statistics

---
