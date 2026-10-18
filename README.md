<h1 align="center">LogGrabber</h1>

<p align="center">Captures filtered device logs to a timestamped file, ready to attach to a GH/Linear issue</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

> ⚠️ **v1.0 — written but not yet verified on-device.** Test on your machine before relying on it.

Captures filtered device logs to a timestamped file, ready to attach to a GH/Linear issue. Android via adb logcat; iOS via simctl spawn log. Stdlib only.

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="LogGrabber screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/LogGrabber.git
cd LogGrabber
```

## Usage

```bash
python3 log_grabber.py android [--filter "MyTag|Exception"] [--seconds 20] [--clear]
python3 log_grabber.py ios [--filter "myapp"] [--seconds 20]
python3 log_grabber.py --about
```

## Requirements

- Xcode command-line tools (`xcrun simctl`)
- Android platform-tools (`adb`)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**LogGrabber** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
