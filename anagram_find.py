#!/usr/bin/env python3
"""anagram_find - Find anagrams of words."""
import sys, itertools

def sorted_key(word): return ''.join(sorted(word.lower()))

def find_anagrams(word, wordlist=None):
    key = sorted_key(word)
    if wordlist:
        return [w for w in wordlist if sorted_key(w) == key and w.lower() != word.lower()]
    # Generate permutations for short words
    if len(word) > 8: return ['(too long for brute force, provide --dict)']
    perms = set(''.join(p) for p in itertools.permutations(word.lower()))
    perms.discard(word.lower())
    return sorted(perms)

def is_anagram(a, b):
    return sorted_key(a) == sorted_key(b)

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage:\n  anagram_find.py WORD [--dict FILE]\n  anagram_find.py check WORD1 WORD2"); return
    if args[0] == 'check':
        r = is_anagram(args[1], args[2])
        print(f"{'✅ Anagram' if r else '❌ Not anagram'}"); return
    word = args[0]
    dictfile = args[args.index('--dict')+1] if '--dict' in args else None
    wordlist = None
    if dictfile:
        wordlist = [w.strip() for w in open(dictfile) if w.strip()]
    elif sys.platform == 'darwin' or sys.platform.startswith('linux'):
        try: wordlist = [w.strip() for w in open('/usr/share/dict/words')]
        except: pass
    results = find_anagrams(word, wordlist)
    if results:
        print(f"Anagrams of '{word}':")
        for r in results[:50]: print(f"  {r}")
        if len(results) > 50: print(f"  ...and {len(results)-50} more")
    else: print("No anagrams found")

if __name__ == '__main__': main()
