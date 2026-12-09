#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")/.."

if [ -f tls/localhost.crt ] && [ -f tls/localhost.key ] && [ -f tls/localhost-ca.crt ]; then
    echo "Local TLS certificates already exist in tls/."
    exit 0
fi

tmp_dir=$(mktemp -d)
trap 'rm -rf "$tmp_dir"' EXIT
mkdir -p tls

openssl req -x509 -newkey rsa:2048 -nodes -sha256 -days 365 \
    -subj '/CN=Kursi Local Development CA' \
    -addext 'basicConstraints=critical,CA:TRUE,pathlen:0' \
    -addext 'keyUsage=critical,keyCertSign,cRLSign' \
    -keyout "$tmp_dir/ca.key" -out "$tmp_dir/localhost-ca.crt"

openssl req -new -newkey rsa:2048 -nodes -subj '/CN=localhost' \
    -keyout "$tmp_dir/localhost.key" -out "$tmp_dir/localhost.csr"

cat > "$tmp_dir/server.ext" <<'EXT'
basicConstraints=critical,CA:FALSE
keyUsage=critical,digitalSignature,keyEncipherment
extendedKeyUsage=serverAuth
subjectAltName=DNS:localhost,IP:127.0.0.1
EXT

openssl x509 -req -sha256 -days 365 -in "$tmp_dir/localhost.csr" \
    -CA "$tmp_dir/localhost-ca.crt" -CAkey "$tmp_dir/ca.key" \
    -CAserial "$tmp_dir/ca.srl" -CAcreateserial \
    -extfile "$tmp_dir/server.ext" -out "$tmp_dir/localhost.crt"

mv "$tmp_dir/localhost.crt" "$tmp_dir/localhost.key" "$tmp_dir/localhost-ca.crt" tls/
