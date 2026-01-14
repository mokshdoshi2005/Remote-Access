# Factory PC Boot Agent 🏭💻

A lightweight, automated Python utility designed for remote business owners. This script automatically retrieves the **AnyDesk ID** of a workstation upon boot and sends it to the owner via **Email**.

It is specifically engineered to be resilient on legacy systems (Windows 7) and unstable factory internet connections.

## 🚀 Features

* **Auto-Discovery:** Automatically extracts the AnyDesk ID using the CLI interface.
* **Smart Wait:** Detects internet connectivity before attempting to send the email (handling router boot delays).
* **Legacy Support:** Uses only standard Python libraries (`smtplib`, `subprocess`)—no `pip install` required. Perfect for Windows 7.
* **Stealth Mode:** Can be configured to run silently in the background without pop-ups.

## 📋 Prerequisites

* **OS:** Windows 7, 10, or 11.
* **Software:**
    * [Python 3.x](https://www.python.org/downloads/) installed.
    * [AnyDesk](https://anydesk.com/) installed.
* **Email:** A Gmail account (sender) with 2-Factor Authentication enabled.

## 🛠️ Installation & Setup

### 1. Configure Gmail
To send emails programmatically, you need an **App Password** (do not use your real password).
1.  Go to [Google Account Security](https://myaccount.google.com/security).
2.  Enable **2-Step Verification** if not already on.
3.  Search for **"App passwords"**.
4.  Create a new app named `FactoryPC` and copy the 16-character password.

### 2. Get the Code
Clone this repository or download the script.
```bash
git clone [https://github.com/yourusername/factory-boot-agent.git](https://github.com/yourusername/factory-boot-agent.git)
cd factory-boot-agent
