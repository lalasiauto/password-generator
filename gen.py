#!/usr/bin/env python3
"""
Password Generator
"""

import random
import string

def generate_password(length=16):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(chars) for _ in range(length))

def main():
    print("🔐 PASSWORD GENERATOR 🔐")
    print("=" * 40)
    
    try:
        length = int(input("Password length (default 16): ") or 16)
    except ValueError:
        length = 16
    
    password = generate_password(length)
    print(f"\n🔑 Your password:")
    print(f"   {password}")
    print("\n🦞 Thanks for using!")

if __name__ == "__main__":
    main()
