#!/bin/sh
# Report whether a TLS server sends the intermediate certificates a client needs.
usage() {
    cat <<'HELP'
Usage: check-tls-chain.sh [host] [port]
       check-tls-chain.sh -h | --help

Reports whether a TLS server sends the intermediate certificates a client needs.
Default: ses.videotron.com 443. Requires OpenSSL 1.1.1+ and awk.
TIMEOUT sets the network limit in seconds (default 15).

Exit status:
  0  the certificates sent by the server link its leaf to a trusted root
  1  verification failed
  2  could not test, or invalid arguments
  3  verification passed only because this computer already has an intermediate
     that the server did not send
HELP
}
# Verification stays enabled, uses the system trust store, and requires the
# certificate to be valid for a TLS server and for the host name.

case ${1-} in -h|--help) usage; exit 0 ;; esac
bad() { echo "$1" >&2; echo "Try: check-tls-chain.sh --help" >&2; exit 2; }
[ $# -le 2 ] || bad "too many arguments"
host=${1-ses.videotron.com}
port=${2-443}
limit=${TIMEOUT:-15}
case $host in -*) bad "unknown option: $host" ;; ''|*[!A-Za-z0-9._-]*) bad "invalid host name: $host" ;; esac
case $port in ''|*[!0-9]*|??????*) bad "invalid port: $port" ;; esac
case $limit in ''|*[!0-9]*) bad "TIMEOUT must be a number of seconds" ;; esac
command -v openssl >/dev/null 2>&1 || { echo "openssl not found" >&2; exit 2; }

dir=
client=
cleanup() {
    if [ -n "$client" ]; then kill "$client" 2>/dev/null; wait "$client" 2>/dev/null; fi
    if [ -n "$dir" ]; then rm -rf "$dir"; fi
}
trap cleanup EXIT
trap 'exit 129' HUP
trap 'exit 130' INT
trap 'exit 143' TERM
dir=$(mktemp -d) || exit 2

# The file size limit (512-byte or 1024-byte blocks) stops a server that never ends its reply.
( ulimit -f 2048; exec openssl s_client -connect "$host:$port" -servername "$host" -showcerts ) \
    </dev/null >"$dir/out" 2>&1 &
client=$!
waited=0
while kill -0 "$client" 2>/dev/null; do
    if [ "$waited" -ge "$limit" ]; then
        echo "$host:$port: no answer within $limit seconds" >&2
        exit 2
    fi
    sleep 1
    waited=$((waited + 1))
done
wait "$client" 2>/dev/null
client=

awk -v dir="$dir" '
    /-----BEGIN CERTIFICATE-----/ { n++; copy = 1 }
    copy { print > (dir "/cert" n ".pem") }
    /-----END CERTIFICATE-----/ { copy = 0 }
' "$dir/out"
[ -f "$dir/cert1.pem" ] || { echo "$host:$port: no certificate received" >&2; exit 2; }

date -u '+Checked: %Y-%m-%dT%H:%M:%SZ'
echo "Server: $host:$port"
: >"$dir/sent"
: >"$dir/rest.pem"
total=0
while [ -f "$dir/cert$((total + 1)).pem" ]; do
    total=$((total + 1))
    openssl x509 -in "$dir/cert$total.pem" -noout -subject -issuer >"$dir/names" 2>/dev/null ||
        { echo "could not read certificate $total" >&2; exit 2; }
    sed -n 's/^subject= *//p' "$dir/names" >"$dir/subject"
    echo "Sent $total: $(cat "$dir/subject")"
    sed -n 's/^issuer= */        issued by: /p' "$dir/names"
    cat "$dir/subject" >>"$dir/sent"
    [ "$total" -eq 1 ] || cat "$dir/cert$total.pem" >>"$dir/rest.pem"
done
echo "Certificates sent: $total"

set -- -show_chain -purpose sslserver -verify_hostname "$host"
[ -s "$dir/rest.pem" ] && set -- "$@" -untrusted "$dir/rest.pem"
if ! openssl verify "$@" "$dir/cert1.pem" >"$dir/verify" 2>&1; then
    grep -q '^error [0-9][0-9]* at ' "$dir/verify" ||
        { echo "openssl verify did not give a result; OpenSSL 1.1.1+ is required" >&2; exit 2; }
    sed -n 's/^error \([0-9]* at .*\)/Verification error: \1/p' "$dir/verify"
    if grep -Eq '^error (20|21) ' "$dir/verify"; then
        echo "Result: issuer certificate missing (incomplete chain or untrusted issuer)"
    else
        echo "Result: verification failed for another reason"
    fi
    exit 1
fi
sed -n 's/^depth=[0-9]*: *//p' "$dir/verify" | sed 's/ *(untrusted)$//' >"$dir/chain"
[ -s "$dir/chain" ] || { echo "could not read the verified chain" >&2; exit 2; }

# The chain is complete if some certificate that was sent is a trusted root, or was
# issued directly by one, and the leaf links to it through sent certificates only.
# Neither the position of a certificate nor the presence of the root is assumed.
reaches_root() {
    openssl verify -show_chain "$1" >"$dir/top" 2>/dev/null || return 1
    depth=$(grep -c '^depth=' "$dir/top")
    [ "$depth" -ge 1 ] && [ "$depth" -le 2 ]
}
linked() {
    openssl verify -partial_chain -trusted "$1" -untrusted "$dir/rest.pem" "$dir/cert1.pem" >/dev/null 2>&1
}
n=1
while [ "$n" -le "$total" ]; do
    if reaches_root "$dir/cert$n.pem" && { [ "$n" -eq 1 ] || linked "$dir/cert$n.pem"; }; then
        echo "Result: the server that answered sent a complete chain"
        exit 0
    fi
    n=$((n + 1))
done

# Name what is between the leaf and the root but was not sent.
awk '
    function key(name) { gsub(/ /, "", name); return name }
    NR == FNR { sent[key($0)] = 1; next }
    FNR > 2 && !(key(previous) in sent) { print "Not sent by the server: " previous }
    { previous = $0 }
' "$dir/sent" "$dir/chain"
echo "Result: verifies here only because a local copy fills the gap; the server chain is incomplete"
exit 3
