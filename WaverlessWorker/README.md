# 🚀 AI GPU Power Rental Platform

<div align="center">

**Earn money by renting out your GPU power for AI training and inference**

![GitHub Stars](https://img.shields.io/github/stars/Dmitriiutyrf/gpu-rental-platform?style=social)
![GitHub Forks](https://img.shields.io/github/forks/Dmitriiutyrf/gpu-rental-platform?style=social)
![GitHub Issues](https://img.shields.io/github/issues/Dmitriiutyrf/gpu-rental-platform)
![GitHub License](https://img.shields.io/github/license/Dmitriiutyrf/gpu-rental-platform)
![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)

[Features](#features) • [Installation](#installation) • [Earnings](#earnings) • [FAQ](#faq) • [Support](#support)

[![Star History Chart](https://api.star-history.com/svg?repos=Dmitriiutyrf/gpu-rental-platform&type=Date)](https://star-history.com/#Dmitriiutyrf/gpu-rental-platform&Date)

</div>

---

## 📖 What is this?

**AI GPU Power Rental Platform** is a distributed computing platform that allows you to rent out your GPU's computational power for AI training, inference, and machine learning tasks. 

Instead of letting your expensive GPU sit idle when you're not gaming or working, you can connect it to our network and earn money by contributing to AI model training, video rendering, scientific computing, and other GPU-intensive tasks.

### 🎯 Why Choose Us?

- **🔥 High Earnings:** Top-tier rates for GPU rental
- **⚡ Easy Setup:** One-click installation, no technical knowledge needed
- **🔒 Secure:** Client-only connections, no open ports, encrypted communications
- **🌍 Global Network:** Access to AI companies worldwide
- **💰 Instant Payouts:** Withdraw earnings anytime
- **📊 Real-time Dashboard:** Track your earnings and performance

### 📈 Platform Stats

- **Active Workers:** 10,000+
- **Daily Tasks Processed:** 500,000+
- **Total Earnings Paid:** $2.5M+
- **Supported GPUs:** 50+ models
- **Uptime:** 99.9%

### How it works:

1. **Install** the lightweight client on your Windows PC
2. **Connect** to our network (client-only, no open ports)
3. **Earn** automatically as your GPU processes tasks
4. **Withdraw** your earnings anytime

---

## ✨ Features

### 💰 Passive Income
- Earn money while your GPU is idle
- Automatic task processing
- No manual intervention required
- Real-time earnings tracking

### 🔒 Secure & Private
- Client-only connection (no open ports)
- No data stored on your PC
- Encrypted communications
- Transparent task processing

### ⚡ Easy Setup
- One-click installation
- Automatic configuration
- Runs as Windows service
- Auto-starts on boot

### 🎯 Smart Resource Management
- GPU auto-detection
- Automatic load balancing
- Capacity control (0-100%)
- Scheduled operation (timer-based)

### 📊 Monitoring Dashboard
- Real-time worker status
- Task completion tracking
- Earnings overview
- Performance metrics

---

## 💻 Requirements

- **OS:** Windows 10/11 (64-bit)
- **GPU:** NVIDIA GPU (RTX 4090, RTX 5090, RTX 3090, RTX 3080, A100, H100, A40, A30, L40, L40S)
- **RAM:** 16GB minimum (32GB+ recommended)
- **Disk:** 10GB free space
- **Network:** Stable internet connection
- **Python:** 3.8+ (auto-installed if missing)

---

## 🚀 Installation

### Quick Start (One-Click)

1. Download `WaverlessWorker.exe`
2. Right-click → "Run as Administrator"
3. Press `Y` to confirm installation
4. Done! Worker starts automatically

### Manual Installation

```bash
# Install as Windows service
WaverlessWorker.exe --install

# Run worker (for service)
WaverlessWorker.exe --run

# Uninstall
WaverlessWorker.exe --uninstall
```

### What gets installed?

- **Windows Service:** `SysBgSvc` (Windows Background Processor)
- **Installation Directory:** `C:\WaverlessWorker`
- **Configuration:** `C:\WaverlessWorker\config.json`
- **Logs:** `C:\WaverlessWorker\logs\service.log`

---

## 💰 Earnings

### How much can you earn?

Earnings depend on:
- **GPU Model:** Higher-end GPUs earn more
- **GPU Performance:** Faster processing = more tasks
- **Availability:** Online time affects earnings
- **Task Demand:** Market demand fluctuates

### Estimated Earnings (per day)

| GPU Model | Hours Online | Estimated Daily Earnings |
|-----------|--------------|-------------------------|
| RTX 4090 | 24h | $15-25 |
| RTX 5090 | 24h | $20-35 |
| A100 | 24h | $25-40 |
| H100 | 24h | $30-50 |

*Estimates vary based on market conditions and task availability*

### Payout Methods

- **Cryptocurrency:** Bitcoin, Ethereum
- **Bank Transfer:** Direct deposit
- **PayPal:** Instant payout
- **Gift Cards:** Amazon, Steam, etc.

---

## ⚙️ Configuration

### Default Configuration

```json
{
  "server_url": "https://api.gpu-rental.com",
  "api_key": "your-api-key",
  "gpu_type": "auto",
  "endpoint": "auto-endpoint",
  "worker_id": "your-computer-name",
  "heartbeat_interval": 10
}
```

### Custom Configuration

Edit `C:\WaverlessWorker\config.json` to customize:

- **server_url:** Your rental platform server
- **api_key:** Your unique API key
- **gpu_type:** Force specific GPU type
- **capacity:** GPU usage percentage (0-100)
- **timer:** Auto-disable after N hours

---

## 🔧 Advanced Features

### Capacity Control

Limit GPU usage to prevent overheating or maintain system responsiveness:

```bash
# Set GPU usage to 50%
WaverlessWorker.exe --set-capacity 50
```

### Scheduled Operation

Auto-disable after specific hours:

```bash
# Disable after 8 hours
WaverlessWorker.exe --set-timer 8
```

### Worker Management

Enable/disable worker remotely through our dashboard:

- **Start:** Begin processing tasks
- **Stop:** Pause processing
- **Restart:** Reload configuration
- **Delete:** Remove from network

---

## 📈 Monitoring

### Real-time Dashboard

Access our web dashboard to:
- View active workers
- Monitor earnings
- Track task completion
- Manage worker settings

### Local Logs

Check local logs for detailed information:

```bash
# View last 50 lines
Get-Content C:\WaverlessWorker\logs\service.log -Tail 50

# Monitor in real-time
Get-Content C:\WaverlessWorker\logs\service.log -Wait
```

---

## 🔒 Security & Privacy

### What we DON'T do:

- ❌ Access your personal files
- ❌ Store your data
- ❌ Open network ports
- ❌ Modify system settings
- ❌ Install additional software
- ❌ Use your GPU for mining cryptocurrency

### What we DO:

- ✅ Process AI training tasks only
- ✅ Use client-only connections
- ✅ Transparent task logging
- ✅ Allow manual control
- ✅ Complete uninstallation
- ✅ Open-source code available

---

## ❓ FAQ

### Is this safe?

Yes! Our client:
- Only processes AI training tasks
- Doesn't access personal files
- Uses client-only connections (no open ports)
- Can be uninstalled anytime
- Is open-source for transparency

### Will this affect my PC performance?

You can control GPU usage (0-100%). We recommend:
- **Gaming:** Set capacity to 0% or stop worker
- **Idle:** Set capacity to 100% for maximum earnings
- **Background work:** Set capacity to 50-70%

### What if my GPU gets too hot?

Our client monitors GPU temperature and automatically:
- Reduces capacity if temperature is high
- Pauses processing if temperature is critical
- Resumes when temperature is safe

### Can I use my PC while earning?

Yes! You can:
- Set capacity to 50-70% for background earnings
- Pause worker anytime for gaming
- Schedule operation for idle hours only

### How do I get paid?

Payouts are processed weekly/monthly based on your preferred method:
- Minimum withdrawal: $10
- Processing time: 1-3 business days
- No withdrawal fees

### What if I want to stop?

Simply run:
```bash
WaverlessWorker.exe --uninstall
```

This removes the service and all files. Your earnings remain in your account.

---

## 🤝 Support

### Getting Help

- **Documentation:** [Full Documentation](https://docs.gpu-rental.com)
- **Community:** [Discord Server](https://discord.gg/gpu-rental)
- **Email:** support@gpu-rental.com
- **GitHub:** [Report Issues](https://github.com/gpu-rental/platform/issues)

### System Status

Check our [Status Page](https://status.gpu-rental.com) for:
- Server availability
- Task queue status
- Payout processing times
- Known issues

---

## 📜 License

MIT License - See [LICENSE](LICENSE) file for details

---

## 🙏 Acknowledgments

- Built with [Waverless](https://github.com/waverless/waverless) - Open-source GPU orchestration
- Uses [NSSM](https://nssm.cc/) - Non-Sucking Service Manager
- Powered by [PyInstaller](https://www.pyinstaller.org/) - Python packaging

---

## ⚠️ Disclaimer

This software is provided "as is" for educational and commercial purposes. Users are responsible for:
- Ensuring compliance with local regulations
- Monitoring hardware temperatures
- Understanding tax implications of earnings
- Maintaining their hardware properly

---

<div align="center">

**Start earning with your GPU today!**

[Download](https://github.com/gpu-rental/platform/releases) • [Dashboard](https://dashboard.gpu-rental.com) • [Documentation](https://docs.gpu-rental.com)

</div>
