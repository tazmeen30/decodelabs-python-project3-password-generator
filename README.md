# Project 3 — Random Password Generator
### DecodeLabs Internship | Batch 2026

## Developer
**Name:** Tazmeen
**Batch:** 2026
**Internship:** DecodeLabs Python Developer Track

## Project Overview
A cryptographically secure password generator
using Python's built-in secrets and string
modules. Generates completely unpredictable
passwords of any user-specified length with
full input validation.

## Key Skills Demonstrated
- import string and secrets modules
- Character pool building and combination
- secrets.choice() for cryptographic security
- ''.join() for memory efficient string building
- try/except for robust error handling
- Minimum length security enforcement
- return statement in functions

## Features
- Generates truly random secure passwords
- User chooses custom length
- Minimum 8 character security enforcement
- Handles invalid text input gracefully
- Handles negative and zero length input
- Menu driven interface
- Uses secrets module (not random) for
  cryptographic unpredictability

## Why secrets Not random?
random module uses Mersenne Twister algorithm
seeded by system time — predictable by hackers.
secrets module uses hardware level OS entropy
— completely impossible to predict or crack.

## Code Structure
- pool → combined character pool
- generate_password() → core generation logic
- main() → controls menu flow

## How To Run
python password_generator.py

## Sample Output
===================================
  DECODELABS PASSWORD GENERATOR
===================================
What do you want to do?
1. Generate password
2. Exit
