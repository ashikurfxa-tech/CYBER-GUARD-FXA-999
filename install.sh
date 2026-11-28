
#!/data/data/com.termux/files/usr/bin/bash

# CYBERFXA INSTALLER

clear

echo "=================================="
echo "       CYBERFXA INSTALLER"
echo "=================================="

if ! command -v python >/dev/null 2>&1; then
    echo "[+] Installing Python..."
    pkg install python -y || exit 1
fi

echo "[+] Updating packages..."
pkg update -y

echo "[+] Installing dependencies..."
python -m pip install --upgrade pip

echo "[+] Setting permissions..."
chmod +x cyberfxa.py

echo "[+] Creating launcher..."

mkdir -p "$HOME/.local/bin"

cat > "$HOME/.local/bin/cyberfxa" <<'EOF'
#!/data/data/com.termux/files/usr/bin/bash
python "$HOME/Cyberfxa/cyberfxa.py" "$@"
EOF

chmod +x "$HOME/.local/bin/cyberfxa"

if ! grep -q 'HOME/.local/bin' "$HOME/.bashrc" 2>/dev/null; then
    echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$HOME/.bashrc"
fi

echo ""
echo "=================================="
echo "      INSTALLATION COMPLETE"
echo "=================================="
echo "Restart Termux or run:"
echo 'source ~/.bashrc'
echo ""
echo "Usage:"
echo "cyberfxa -u username"
echo "cyberfxa --help"
echo "=================================="
