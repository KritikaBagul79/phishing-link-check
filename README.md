# 🛡️ Phishing & Suspicious Link Checker

A lightweight, interactive web app built with **Python** and **Streamlit** that scans any pasted URL for common phishing and social engineering red flags. Built as a beginner-friendly cybersecurity mini-project.

## ✨ What It Checks
- **Missing HTTPS:** Flags unencrypted (`http://`) connections.
- **Raw IP Addresses:** Detects URLs using IP addresses instead of proper domain names.
- **`@` Symbol Trick:** Flags URLs using `@` to obscure the real destination.
- **Excessive Subdomains / Hyphens:** Catches unusually complex domains often used in spoofed sites.
- **URL Length:** Flags abnormally long URLs (over 75 characters).
- **Suspicious Keywords:** Looks for combinations of urgent words like `login`, `verify`, `update`, `bank`, `kyc`, `claim`, and `account`.

## 🛠️ Tech Stack
- **Python**
- **Streamlit** (web interface & deployment)
- **Regex (`re`)** & **`urllib.parse`** (URL parsing & pattern matching)

## 🚀 Live Demo
Try it here: [Add your Streamlit live link here]

## ⚠️ Disclaimer
This tool is built for **educational and awareness purposes only**. It checks basic heuristic red flags and cannot guarantee a link is 100% safe. Always verify URLs manually before entering passwords, banking details, or OTPs.
