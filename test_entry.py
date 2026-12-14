#!/usr/bin/env python3
"""
Test suite for Coco Mademoiselle perfume recipe entry.
Validates character count, content, and all required fragrance notes.
"""
import subprocess
import sys

def test_entry():
    # Run main.py to generate the entry
    result = subprocess.run(['python3', 'main.py'], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"FAIL: main.py exited with code {result.returncode}")
        print(result.stderr)
        return False
    
    # Read the generated entry
    try:
        with open('/output/entry.txt', 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print("FAIL: /output/entry.txt not found")
        return False
    
    # Test 1: Character count (1-800)
    char_count = len(content)
    if char_count < 1 or char_count > 800:
        print(f"FAIL: Character count {char_count} outside range [1, 800]")
        return False
    
    # Test 2: Not only whitespace
    if not content.strip():
        print("FAIL: Entry contains only whitespace")
        return False
    
    # Test 3: All 9 required notes present
    required_notes = [
        'orange',
        'bergamot',
        'rose',
        'jasmine',
        'lychee',
        'patchouli',
        'vetiver',
        'vanilla',
        'musk'
    ]
    
    content_lower = content.lower()
    missing_notes = []
    for note in required_notes:
        if note not in content_lower:
            missing_notes.append(note)
    
    if missing_notes:
        print(f"FAIL: Missing required notes: {', '.join(missing_notes)}")
        return False
    
    # All tests passed
    print(f"PASS: Entry is valid ({char_count} characters)")
    print(f"All 9 notes present: {', '.join(required_notes)}")
    return True

if __name__ == '__main__':
    success = test_entry()
    sys.exit(0 if success else 1)
