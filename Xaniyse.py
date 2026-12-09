#!/usr/bin/env python3
import argparse
import hashlib
import base64
import codecs
import urllib.parse
import sys
import time
from pathlib import Path

# Terminal renkleri
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    CYAN = '\033[96m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

BANNER = f"""{Colors.CYAN}{Colors.BOLD}
 __  __                _                 
 \\ \\/ /__ _ _ __  _ __(_)_   _ ___  ___  
  \\  // _` | '_ \\| '__| | | | / __|/ _ \\ 
  /  \\ (_| | | | | |  | | |_| \\__ \\  __/ 
 /_/\\_\\__,_|_| |_|_|  |_|\\__, |___/\\___| 
                         |___/  v2.1 - Hash & Çözücü Aracı
{Colors.RESET}"""

SUPPORTED_HASHES = ['md5', 'sha1', 'sha256', 'sha512']
SUPPORTED_ENCODINGS = ['base32', 'base64', 'base85', 'hex', 'url', 'rot13', 'binary']

def crack_hash(target_hash: str, hash_type: str, wordlist_path: str):
    target_hash = target_hash.lower().strip()
    path = Path(wordlist_path)

    if not path.is_file():
        print(f"{Colors.RED}[!] Hata: Wordlist dosyası bulunamadı -> {wordlist_path}{Colors.RESET}")
        sys.exit(1)

    print(f"{Colors.YELLOW}[*] Hedef Hash : {target_hash}{Colors.RESET}")
    print(f"{Colors.YELLOW}[*] Algoritma  : {hash_type.upper()}{Colors.RESET}")
    print(f"{Colors.YELLOW}[*] Wordlist   : {wordlist_path}{Colors.RESET}\n")

    start_time = time.time()
    attempts = 0

    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                word = line.strip()
                attempts += 1
                
                hasher = hashlib.new(hash_type)
                hasher.update(word.encode('utf-8'))
                hashed_word = hasher.hexdigest()

                if hashed_word == target_hash:
                    elapsed = round(time.time() - start_time, 4)
                    print(f"{Colors.GREEN}[+] ŞİFRE BULUNDU! -> {Colors.BOLD}{word}{Colors.RESET}")
                    print(f"{Colors.CYAN}[i] Deneme sayısı: {attempts} | Süre: {elapsed} saniye{Colors.RESET}")
                    return

        elapsed = round(time.time() - start_time, 4)
        print(f"{Colors.RED}[-] Eşleşme bulunamadı. ({attempts} kelime {elapsed} saniyede tarandı){Colors.RESET}")

    except KeyboardInterrupt:
        print(f"\n{Colors.RED}[!] İşlem kullanıcı tarafından durduruldu.{Colors.RESET}")
        sys.exit(0)

def handle_encoding(data: str, enc_type: str, mode: str):
    try:
        data_bytes = data.encode('utf-8')
        
        if enc_type == 'base32':
            result = base64.b32decode(data_bytes).decode('utf-8') if mode == 'decode' else base64.b32encode(data_bytes).decode('utf-8')
        elif enc_type == 'base64':
            result = base64.b64decode(data_bytes).decode('utf-8') if mode == 'decode' else base64.b64encode(data_bytes).decode('utf-8')
        elif enc_type == 'base85':
            result = base64.b85decode(data_bytes).decode('utf-8') if mode == 'decode' else base64.b85encode(data_bytes).decode('utf-8')
        elif enc_type == 'hex':
            result = bytes.fromhex(data).decode('utf-8') if mode == 'decode' else data_bytes.hex()
        elif enc_type == 'url':
            result = urllib.parse.unquote(data) if mode == 'decode' else urllib.parse.quote(data)
        elif enc_type == 'rot13':
            result = codecs.decode(data, 'rot_13')
        elif enc_type == 'binary':
            if mode == 'encode':
                result = ' '.join(format(b, '08b') for b in data_bytes)
            else:
                clean_bin = data.replace(" ", "")
                result = bytes(int(clean_bin[i:i+8], 2) for i in range(0, len(clean_bin), 8)).decode('utf-8')
            
        print(f"{Colors.GREEN}[+] İşlem Başarılı ({enc_type.upper()} - {mode}):{Colors.RESET}")
        print(f"    {Colors.BOLD}{result}{Colors.RESET}")
        
    except Exception as e:
        print(f"{Colors.RED}[!] Dönüştürme hatası: Geçersiz format veya bozuk veri. ({e}){Colors.RESET}")

def main():
    print(BANNER)
    parser = argparse.ArgumentParser(
        description="xaniyse - CLI Hash Kırıcı ve Çoklu Çözücü Aracı",
        epilog="Örnek: python3 xaniyse.py -m crack -t md5 -d <hash> -w wordlist.txt"
    )

    parser.add_argument("-m", "--mode", required=True, choices=['crack', 'encode', 'decode'],
                        help="Çalışma modu: 'crack', 'encode', 'decode'")
    parser.add_argument("-t", "--type", required=True, choices=SUPPORTED_HASHES + SUPPORTED_ENCODINGS,
                        help=f"Algoritma: {', '.join(SUPPORTED_HASHES + SUPPORTED_ENCODINGS)}")
    parser.add_argument("-d", "--data", required=True,
                        help="Kırılacak hash veya işlenecek metin")
    parser.add_argument("-w", "--wordlist",
                        help="Hash kırma modu için wordlist dosya yolu")

    args = parser.parse_args()

    if args.mode == 'crack':
        if args.type not in SUPPORTED_HASHES:
            print(f"{Colors.RED}[!] Hata: 'crack' modu sadece hash türlerini destekler: {', '.join(SUPPORTED_HASHES)}{Colors.RESET}")
            sys.exit(1)
        if not args.wordlist:
            print(f"{Colors.RED}[!] Hata: 'crack' modu için -w / --wordlist parametresi zorunludur.{Colors.RESET}")
            sys.exit(1)
        crack_hash(args.data, args.type, args.wordlist)

    elif args.mode in ['encode', 'decode']:
        if args.type in SUPPORTED_HASHES:
            print(f"{Colors.RED}[!] Hata: Hash algoritmaları geri döndürülemez. 'crack' modunu kullanın.{Colors.RESET}")
            sys.exit(1)
        handle_encoding(args.data, args.type, args.mode)

if __name__ == "__main__":
    main()
