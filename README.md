Enumparse
===

Enumparse is designed to take outputs from kerbrute and output valid usernames. Output is deduplicated case-insensitively and lowercased.


Why it exists
----------

Kerbrute logs are noisy. I made this tool to simplify extracting important info, turning it into a clean wordlist

Requirements
----------

Python 3.9+, standard library only, no dependencies, pipx for installation

Install
----------

```
pipx install git+https://github.com/Civilianjelly/enumparse
```

Usage
----------

To use it just run ```enumparse -f kerbrute.log``` and it will print the valid usernames.
Use the ```-o users.txt``` flag to output to a file instead of printing then prints confirmation

Example
----------

**Input** 
```
2026/12/03 19:12:40 >  Using KDC(s):
2026/12/03 19:12:40 >   dc01.contoso.local:88
2026/12/03 19:12:43 >  [+] VALID USERNAME:	 administrator@contoso.local
2026/12/03 19:12:44 >  [+] VALID USERNAME:	 svc-backup@contoso.local
2026/12/03 19:12:45 >  [+] VALID USERNAME:	 j.smith@contoso.local
2026/12/03 19:12:46 >  [+] VALID USERNAME:	 Administrator@contoso.local
2026/12/03 19:12:48 >  Done! Tested 500 usernames (4 valid) in 2.104 seconds
```

**Command** ```enumparse -f kerbrute.log```

**Output**

```
administrator
svc-backup
j.smith
```

Supported formats
----------

Works only on kerbrute output for now but planning more in future.

Notes
----------

Locked out accounts appear only as [!] lines in verbose output and so aren't extracted.

Running tests
----------

1. First clone the repo using ```git clone https://github.com/Civilianjelly/enumparse```

2. Then ```cd enumparse```

3. To create the virtual environment ```python3 -m venv .venv``` 

4. To activate the virtual environment ```source .venv/bin/activate```

5. ```pip install pytest``` 

6. ```pytest```

Intended use
----------

Intended for processing output from authorised security assessments.

License
----------

[MIT License](LICENSE)
