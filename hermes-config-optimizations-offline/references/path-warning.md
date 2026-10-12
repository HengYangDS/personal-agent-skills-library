# PATH warning resolution (brew doctor)

## Problem
`brew doctor` reported:
```
Warning: The PATH environment variable is modified by a script that comes after Homebrew's own PATH adjustment.
Suggested fix: Ensure `/opt/homebrew/bin` is the first entry in $PATH.
```
The user had duplicate PATH entries in both `~/.zprofile` and `~/.zshrc`, causing the warning.

## Fix applied in this session
1. **Ensured a single authoritative PATH export** in `~/.zprofile`:
```bash
export PATH="/opt/homebrew/bin:$PATH"
```
2. **Commented out duplicate entries** in `~/.zshrc` and ensured they do not prepend `/opt/homebrew/bin` again.
3. **Reloaded the profile** and verified:
```bash
source ~/.zprofile && echo $PATH
```
Result shows `/opt/homebrew/bin` at the very beginning.
4. **Re‑ran `brew doctor`** – returned "Your system is ready to brew." with no PATH warnings.

## Verification steps (captured output)
```
$ source ~/.zprofile && echo "PATH now: $PATH"
PATH now: /opt/homebrew/bin:/Users/yheng/.local/bin:... (rest of PATH)
$ brew doctor
Your system is ready to brew.
```

The issue is resolved and future shells will start with the correct PATH order.
