# xaniyse 🔐

A fast, lightweight CLI-based **Hash Cracker** and **Multi-Encoder/Decoder** tool written in Python with zero external dependencies.

## ✨ Features
* **Hash Cracking (Dictionary Attack):** MD5, SHA1, SHA256, SHA512
* **Encoding & Decoding:** Base32, Base64, Base85, Hex, URL, ROT13, Binary
* **Fast & Memory-Efficient:** Reads large wordlists (like `rockyou.txt`) line-by-line without high RAM usage.

## 🚀 Installation
```bash
git clone https://github.com/mcahtyt/xaniyse-crypto-tool
cd xaniyse-crypto-tool
```

## 🛠️ Usage

### 1. Crack a Hash
```bash
python3 xaniyse.py -m crack -t md5 -d 5f4dcc3b5aa765d61d8327deb882cf99 -w rockyou.txt
```

### 2. Encode Text
```bash
python3 xaniyse.py -m encode -t base32 -d "Hello World"
```

### 3. Decode Text
```bash
python3 xaniyse.py -m decode -t base32 -d "JBSWY3DPEBLW64TMMQ======"
```

## ⚠️ Disclaimer
This tool is intended for educational purposes and authorized security testing only.
