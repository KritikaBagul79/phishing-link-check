import re
from urllib.parse import urlparse
import streamlit as st

st.set_page_config(page_title="Phishing Link Checker", page_icon="🛡️")

st.title("🛡️ Phishing & Suspicious Link Checker")
st.write(
    "Paste any URL below to check for common phishing red flags. *(Built for"
    " educational purposes)*"
)

url = st.text_input("Enter a URL to scan:", placeholder="https://example.com")


def check_url(input_url):
  score = 0
  reasons = []

  # Make sure it has a scheme so urlparse works properly
  test_url = (
      input_url
      if input_url.startswith(("http://", "https://"))
      else "http://" + input_url
  )
  parsed = urlparse(test_url)
  domain = parsed.netloc.lower()
  full_url = input_url.lower()

  # 1. Check HTTPS
  if not input_url.startswith("https://"):
    score += 2
    reasons.append("Missing HTTPS (connection is not encrypted).")

  # 2. Check if URL uses an IP address instead of a domain name
  if re.match(r"^\d{1,3}(\.\d{1,3}){3}", domain):
    score += 3
    reasons.append("Uses a raw IP address instead of a website name.")

  # 3. Check for suspicious '@' symbol
  if "@" in input_url:
    score += 3
    reasons.append(
        "Contains an '@' symbol, often used to hide the real destination."
    )

  # 4. Check for too many hyphens or dots in domain
  if domain.count("-") >= 3 or domain.count(".") >= 4:
    score += 2
    reasons.append(
        "Unusually many hyphens or subdomains (common in fake sites)."
    )

  # 5. Check for URL length
  if len(input_url) > 75:
    score += 1
    reasons.append("Very long URL (sometimes used to hide the real domain).")

  # 6. Check for urgent/phishing keywords
  keywords = [
      "login",
      "verify",
      "update",
      "secure",
      "bank",
      "account",
      "free",
      "gift",
      "claim",
      "kyc",
  ]
  found_words = [w for w in keywords if w in full_url]
  if len(found_words) >= 2:
    score += 2
    reasons.append(
        f"Contains multiple suspicious keywords: {', '.join(found_words)}."
    )

  return score, reasons


if st.button("Scan Link"):
  if not url.strip():
    st.warning("Please enter a URL first.")
  else:
    score, reasons = check_url(url.strip())

    if score == 0:
      st.success("✅ **Looks Safe** — No obvious red flags detected.")
    elif score <= 2:
      st.warning(
          "⚠️ **Caution** — Some minor warning signs found. Double-check the"
          " domain."
      )
    else:
      st.error("🚨 **High Risk / Suspicious** — Do not click or enter details!")

    if reasons:
      st.subheader("Red Flags Found:")
      for r in reasons:
        st.write(f"- {r}")

st.markdown("---")
st.caption("Always verify links manually before entering passwords or OTPs.")
