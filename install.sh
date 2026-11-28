
#!/data/data/com.termux/files/usr/bin/bash

clear

echo "=================================="
echo "       CYBERFXA INSTALLER"
echo "=================================="

pkg update -y || exit 1
pkg install python -y || exit 1

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
BIN_DIR="$HOME/.local/bin"

mkdir -p "$BIN_DIR"

chmod +x "$PROJECT_DIR/cyberfxa.py"

cat > "$BIN_DIR/cyberfxa" <<EOF
#!/data/data/com.termux/files/usr/bin/bash
exec python "$PROJECT_DIR/cyberfxa.py" "\$@"
EOF

chmod +x "$BIN_DIR/cyberfxa"

touch "$HOME/.bashrc"

if ! grep -qF 'export PATH="$HOME/.local/bin:$PATH"' "$HOME/.bashrc"; then
    echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$HOME/.bashrc"
fi

export PATH="$BIN_DIR:$PATH"

echo ""
echo "CYBERFXA INSTALLATION COMPLETE"
echo ""
echo "Run: cyberfxa -u username"
echo "=================================="
