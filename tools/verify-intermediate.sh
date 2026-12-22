#!/bin/sh
# Check the bundled intermediate: fingerprint, system root, and the server's leaf.
usage() {
    cat <<'HELP'
Usage: verify-intermediate.sh [--offline]
       verify-intermediate.sh -h | --help

Checks the DigiCert intermediate in this repository: its fingerprint, its link to
a root in the system trust store, and whether it completes the server's chain.
--offline skips the last check and makes no connection.
Requires OpenSSL 1.1.1+. TIMEOUT sets the network limit in seconds (default 15).

Exit status:
  0  all checks passed
  1  a check failed
  2  could not test, or invalid arguments
HELP
}
bad() { echo "$1" >&2; echo "Try: verify-intermediate.sh --help" >&2; exit 2; }
offline=
[ $# -le 1 ] || bad "too many arguments"
if [ $# -eq 1 ]; then
    case $1 in
        -h|--help) usage; exit 0 ;;
        --offline) offline=yes ;;
        *) bad "unknown argument: $1" ;;
    esac
fi
limit=${TIMEOUT:-15}
case $limit in ''|*[!0-9]*) bad "TIMEOUT must be a number of seconds" ;; esac
command -v openssl >/dev/null 2>&1 || { echo "openssl not found" >&2; exit 2; }

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd) || exit 2
crt=$root/certificates/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt
want=C8:02:5F:9F:C6:5F:DF:C9:5B:3C:A8:CC:78:67:B9:A5:87:B5:27:79:73:95:79:17:46:3F:C8:13:D0:B6:25:A9
host=ses.videotron.com
[ -r "$crt" ] || { echo "cannot read $crt" >&2; exit 2; }

tmp=
client=
cleanup() {
    if [ -n "$client" ]; then kill "$client" 2>/dev/null; wait "$client" 2>/dev/null; fi
    if [ -n "$tmp" ]; then rm -rf "$tmp"; fi
}
trap cleanup EXIT
trap 'exit 129' HUP
trap 'exit 130' INT
trap 'exit 143' TERM
tmp=$(mktemp -d) || exit 2

# Hash the file itself, so the result does not depend on certificate parsing.
got=$(openssl dgst -sha256 -r "$crt" | cut -d' ' -f1 | tr 'a-f' 'A-F' | sed 's/../&:/g; s/:$//')
if [ "$got" != "$want" ]; then echo "FAIL fingerprint: $got"; exit 1; fi
echo "OK   fingerprint matches"
openssl x509 -inform DER -in "$crt" -out "$tmp/int.pem" || exit 2
openssl verify "$tmp/int.pem" >/dev/null 2>&1 || { echo "FAIL intermediate does not chain to a system root"; exit 1; }
echo "OK   intermediate chains to a root in the system trust store"
[ -z "$offline" ] || exit 0

# The file size limit (512-byte or 1024-byte blocks) stops a server that never ends its reply.
( ulimit -f 2048; exec openssl s_client -connect "$host:443" -servername "$host" ) \
    </dev/null >"$tmp/out" 2>/dev/null &
client=$!
waited=0
while kill -0 "$client" 2>/dev/null; do
    if [ "$waited" -ge "$limit" ]; then
        echo "$host: no answer within $limit seconds" >&2
        exit 2
    fi
    sleep 1
    waited=$((waited + 1))
done
wait "$client" 2>/dev/null
client=
openssl x509 -in "$tmp/out" -out "$tmp/leaf.pem" 2>/dev/null || { echo "could not fetch the leaf from $host" >&2; exit 2; }
openssl verify -purpose sslserver -verify_hostname "$host" -untrusted "$tmp/int.pem" "$tmp/leaf.pem" >/dev/null 2>&1 ||
    { echo "FAIL leaf does not verify with this intermediate"; exit 1; }
echo "OK   leaf from $host verifies with this intermediate"
