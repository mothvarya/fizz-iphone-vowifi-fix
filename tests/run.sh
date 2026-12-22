#!/bin/sh
# Offline tests. Requires openssl 1.1.1+ and python3. Uses a throwaway local CA.
# TEST_SH runs the shell tools with another shell, for example: TEST_SH="busybox sh" tests/run.sh
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd) || exit 2
tmp=
pids=
# shellcheck disable=SC2086 # pids is a list
cleanup() { [ -z "$pids" ] || { kill $pids; wait $pids; } 2>/dev/null; [ -z "$tmp" ] || rm -rf "$tmp"; }
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
tmp=$(mktemp -d) || exit 2
cd "$tmp" || exit 2
fail=0
check() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1 (expected $2, got $3)"; fail=1; fi; }

authority() { # name, subject, issuer
    openssl req -newkey rsa:2048 -nodes -keyout "$1.key" -out "$1.csr" -subj "/CN=$2"
    printf 'basicConstraints=critical,CA:TRUE\nkeyUsage=critical,keyCertSign\n' >"$1.ext"
    openssl x509 -req -in "$1.csr" -CA "$3.pem" -CAkey "$3.key" -CAcreateserial -out "$1.pem" -days 2 -extfile "$1.ext"
}
leaf() { # name, extended key usage, issuer
    openssl req -newkey rsa:2048 -nodes -keyout "$1.key" -out "$1.csr" -subj "/CN=localhost"
    printf 'subjectAltName=DNS:localhost\nextendedKeyUsage=%s\n' "$2" >"$1.ext"
    openssl x509 -req -in "$1.csr" -CA "$3.pem" -CAkey "$3.key" -CAcreateserial -out "$1.pem" -days 2 -extfile "$1.ext"
}
{
openssl req -x509 -newkey rsa:2048 -nodes -keyout r.key -out r.pem -subj "/CN=Test Root" -days 2 \
    -addext basicConstraints=critical,CA:TRUE -addext keyUsage=critical,keyCertSign
authority i "Test Intermediate" r
authority j "Second Intermediate" i
authority other "Test Intermediate" r
leaf server serverAuth i
leaf client clientAuth i
leaf direct serverAuth r
leaf deep serverAuth j
} >/dev/null 2>&1
cat i.pem r.pem >store.pem
cat i.pem j.pem r.pem >deepstore.pem
cat j.pem i.pem >both.pem
cat i.pem j.pem >reversed.pem
cat i.pem r.pem >withroot.pem

# Find a block of free ports, so that two runs do not disturb each other.
port=$(python3 -I -c 'import random, socket
while True:
    base = random.randrange(20000, 32000)
    held = []
    try:
        for offset in range(13):
            held.append(socket.create_server(("localhost", base + offset)))
    except OSError:
        continue
    finally:
        for item in held:
            item.close()
    print(base)
    break') || exit 2
serve() { openssl s_server -accept "$@" -www </dev/null >/dev/null 2>&1 & pids="$pids $!"; }
serve $port -cert server.pem -key server.key -cert_chain i.pem
serve $((port + 1)) -cert server.pem -key server.key
serve $((port + 2)) -cert client.pem -key client.key -cert_chain i.pem
serve $((port + 5)) -cert direct.pem -key direct.key
serve $((port + 6)) -cert server.pem -key server.key -cert_chain withroot.pem
serve $((port + 7)) -cert server.pem -key server.key -cert_chain r.pem
serve $((port + 8)) -cert server.pem -key server.key -cert_chain other.pem
serve $((port + 9)) -cert deep.pem -key deep.key -cert_chain both.pem
serve $((port + 10)) -cert deep.pem -key deep.key -cert_chain j.pem
serve $((port + 11)) -cert deep.pem -key deep.key -cert_chain i.pem
serve $((port + 12)) -cert deep.pem -key deep.key -cert_chain reversed.pem
python3 -I -c 'import socket, sys, time
silent = socket.create_server(("localhost", int(sys.argv[1])))
plain = socket.create_server(("localhost", int(sys.argv[1]) + 1))
while True:
    client, _ = plain.accept()
    client.sendall(b"not TLS\n")
    client.close()' $((port + 3)) &
pids="$pids $!"
# Wait until every server accepts connections instead of guessing how long that takes.
python3 -I -c 'import socket, sys, time
limit = time.monotonic() + 20
for offset in range(13):
    while True:
        try:
            socket.create_connection(("localhost", int(sys.argv[1]) + offset), 1).close()
            break
        except OSError:
            if time.monotonic() > limit:
                sys.exit("test server %d did not start" % offset)
            time.sleep(0.05)' $port || exit 2

# Cases run side by side. Each has its own folder with its output, exit status and temporary files.
# shellcheck disable=SC2086 # TEST_SH may hold a shell and its option
tool() { name=$1; shift; ${TEST_SH:-} "$root/tools/$name" "$@"; }
cases=
begin() { mkdir -p "$1/scratch"; : >"$1/calls"; }
chain() { # case, trust store, port, time limit
    begin "$1"
    ( SSL_CERT_FILE=$tmp/$2 TIMEOUT=${4:-15} TMPDIR=$tmp/$1/scratch
      export SSL_CERT_FILE TIMEOUT TMPDIR
      tool check-tls-chain.sh localhost "$3" >"$1/out" 2>&1; echo $? >"$1/code" ) &
    cases="$cases $!"
}
code() { cat "$1/code"; }
says() { grep -c "$2" "$1/out"; }
calls() { wc -l <"$1/calls" | tr -d ' '; }
left() { ls "$1/scratch" | wc -l | tr -d ' '; }

chain two r.pem $port
chain twostored store.pem $port
chain rootsent r.pem $((port + 6))
chain one r.pem $((port + 5))
chain three r.pem $((port + 9))
chain threestored deepstore.pem $((port + 9))
chain unordered r.pem $((port + 12))
chain missing r.pem $((port + 1))
chain hidden store.pem $((port + 1))
chain onlyroot r.pem $((port + 7))
chain onlyrootstored store.pem $((port + 7))
chain noupper r.pem $((port + 10))
chain noupperstored deepstore.pem $((port + 10))
chain nolower deepstore.pem $((port + 11))
chain samename store.pem $((port + 8))
chain purpose r.pem $((port + 2))
chain refused r.pem 1
chain silent r.pem $((port + 3)) 2
chain plain r.pem $((port + 4))

# A stand-in for openssl: MODE selects one broken answer, everything else is real.
mkdir bin
real=$(command -v openssl)
cat >bin/openssl <<STUB
#!/bin/sh
echo "\$1" >>"\$CALLS"
case "\$MODE:\$1" in
    empty:verify) exit 0 ;;
    noise:verify) echo "verify: unknown option" >&2; exit 1 ;;
    noise:x509) exit 1 ;;
    slow:s_client) exec sleep 30 ;;
    wrong:s_client) exec cat "$tmp/server.pem" ;;
    none:s_client) exit 1 ;;
    flood:s_client) cat "$tmp/server.pem" "$tmp/i.pem"; exec cat /dev/zero ;;
esac
exec "$real" "\$@"
STUB
chmod +x bin/openssl
stub() { # case, mode, time limit, trust store or "system", command
    begin "$1"
    ( id=$1; MODE=$2; TIMEOUT=$3; CALLS=$tmp/$1/calls; TMPDIR=$tmp/$1/scratch; PATH=$tmp/bin:$PATH
      [ "$4" = system ] || { SSL_CERT_FILE=$tmp/$4; export SSL_CERT_FILE; }
      export MODE TIMEOUT CALLS TMPDIR PATH
      shift 4
      "$@" >"$id/out" 2>&1; echo $? >"$id/code" ) &
    cases="$cases $!"
}
stub empty empty 15 r.pem tool check-tls-chain.sh localhost $port
stub noise noise 15 r.pem tool check-tls-chain.sh localhost $port
stub flood flood 5 r.pem tool check-tls-chain.sh localhost $port
stub verifyflood flood 5 system tool verify-intermediate.sh
stub badport slow 15 system tool check-tls-chain.sh localhost 44x
for name in check-tls-chain.sh verify-intermediate.sh; do
    stub "$name-h" slow 15 system tool $name -h
    stub "$name-help" slow 15 system tool $name --help
    stub "$name-bogus" slow 15 system tool $name --bogus
    stub "$name-extra" slow 15 system tool $name a b c
    stub "$name-limit" slow soon system tool $name
done
stub offline slow 15 system tool verify-intermediate.sh --offline
stub timeout slow 1 system tool verify-intermediate.sh
stub noleaf none 15 system tool verify-intermediate.sh
stub wrongleaf wrong 15 system tool verify-intermediate.sh

# Interrupted tools must stop at once and leave no files or processes.
cat >interrupt.py <<'PY'
import os, signal, subprocess, sys, time
name, command = sys.argv[1], sys.argv[2:]
signal.signal(signal.SIGINT, signal.default_int_handler)
tool = subprocess.Popen(command, start_new_session=True)
time.sleep(3)
tool.send_signal(getattr(signal, name))
try:
    code = tool.wait(5)
except subprocess.TimeoutExpired:
    code = 1
try:
    os.killpg(tool.pid, signal.SIGKILL)
    print("process left behind")
except ProcessLookupError:
    print("nothing left behind")
sys.exit(code)
PY
for signal in SIGINT SIGTERM; do
    # shellcheck disable=SC2086 # TEST_SH may hold a shell and its option
    stub "check-$signal" slow 15 system python3 -I interrupt.py $signal ${TEST_SH:-} "$root/tools/check-tls-chain.sh" localhost $port
    # shellcheck disable=SC2086
    stub "verify-$signal" slow 15 system python3 -I interrupt.py $signal ${TEST_SH:-} "$root/tools/verify-intermediate.sh"
done

for t in test_ike_probe test_filter test_docs; do
    begin $t
    ( python3 -I -B "$root/tests/$t.py" >"$t/out" 2>&1; echo $? >"$t/code" ) &
    cases="$cases $!"
done
# shellcheck disable=SC2086 # cases is a list
wait $cases

check "leaf and intermediate, root not sent: complete" 0 "$(code two)"
check "two certificates counted" 1 "$(says two '^Certificates sent: 2$')"
check "complete chain accepted with a local copy of the intermediate" 0 "$(code twostored)"
check "root also sent: complete" 0 "$(code rootsent)"
check "one certificate issued directly by a root: complete" 0 "$(code one)"
check "two intermediates sent: complete" 0 "$(code three)"
check "two intermediates sent and stored: complete" 0 "$(code threestored)"
check "intermediates sent out of order: still linked" 0 "$(code unordered)"
check "missing intermediate detected" 1 "$(code missing)"
check "missing intermediate explained" 1 "$(says missing 'issuer certificate missing')"
check "local copy does not hide a missing intermediate" 3 "$(code hidden)"
check "missing intermediate named" 1 "$(says hidden 'Not sent by the server: CN *= *Test Intermediate$')"
check "leaf and root without the intermediate: incomplete" 1 "$(code onlyroot)"
check "second certificate is not assumed to be the intermediate" 3 "$(code onlyrootstored)"
check "upper of two intermediates missing" 1 "$(code noupper)"
check "upper intermediate only stored locally" 3 "$(code noupperstored)"
check "lower intermediate only stored locally" 3 "$(code nolower)"
check "only the missing one is named" "1 1" "$(says nolower '^Not sent') $(says nolower 'Not sent by the server: CN *= *Second')"
check "same name with another key does not complete the chain" 3 "$(code samename)"
check "certificate not valid for a server rejected" 1 "$(code purpose)"
check "unreachable server is not a verdict" 2 "$(code refused)"
check "silent server times out and leaves no files" "2 1 0" "$(code silent) $(says silent 'no answer within 2 seconds') $(left silent)"
check "no certificate received is not a verdict" 2 "$(code plain)"
check "openssl verify without a chain is not a verdict" 2 "$(code empty)"
check "unreadable openssl output is not a verdict" 2 "$(code noise)"
check "endless reply is cut off and still read" "0 0" "$(code flood) $(left flood)"
check "endless reply is cut off by verify-intermediate.sh" "1 0" "$(code verifyflood) $(left verifyflood)"
check "check-tls-chain.sh rejects a bad port" "2 0" "$(code badport) $(calls badport)"
for name in check-tls-chain.sh verify-intermediate.sh; do
    check "$name -h shows help only" "0 1 0" "$(code $name-h) $(says $name-h '^Usage:') $(calls $name-h)"
    check "$name --help shows help only" "0 1 0" "$(code $name-help) $(says $name-help '^Usage:') $(calls $name-help)"
    check "$name rejects an unknown option" "2 0" "$(code $name-bogus) $(calls $name-bogus)"
    check "$name rejects extra arguments" "2 0" "$(code $name-extra) $(calls $name-extra)"
    check "$name rejects a bad TIMEOUT" "2 0" "$(code $name-limit) $(calls $name-limit)"
done
check "bundled intermediate verifies, and --offline makes no connection" "0 0" "$(code offline) $(grep -c s_client offline/calls)"
check "verify-intermediate.sh times out and leaves no files" "2 1 0" "$(code timeout) $(says timeout 'no answer within 1 seconds') $(left timeout)"
check "no leaf received is not a verdict" "2 0" "$(code noleaf) $(left noleaf)"
check "unrelated leaf rejected" "1 0" "$(code wrongleaf) $(left wrongleaf)"
for name in check verify; do
    check "$name tool stops and cleans up on SIGINT" "130 1 0" "$(code $name-SIGINT) $(says $name-SIGINT '^nothing left behind$') $(left $name-SIGINT)"
    check "$name tool stops and cleans up on SIGTERM" "143 1 0" "$(code $name-SIGTERM) $(says $name-SIGTERM '^nothing left behind$') $(left $name-SIGTERM)"
done

crt=$root/certificates/DigiCertGlobalG2TLSRSASHA2562020CA1-1.crt
hash=$(openssl dgst -sha256 -r "$crt" | cut -d' ' -f1)
plain() { sed -n 's/^sha256 Fingerprint=//p' "$1" | tr -d ':' | tr 'A-F' 'a-f'; }
check "evidence file states the certificate's real fingerprint" "$hash" "$(plain "$root/evidence/tls/intermediate-certificate.txt")"
check "guide states the certificate's real fingerprint" 1 "$(tr -d ':' <"$root/docs/certificate-verification.md" | tr 'A-F' 'a-f' | grep -c "^$hash$")"

for t in test_ike_probe test_filter test_docs; do
    check "$t: $(sed -n 's/^Ran \([0-9]* tests*\).*/\1/p' "$t/out")" 0 "$(code $t)"
    [ "$(code $t)" -eq 0 ] || cat "$t/out"
done
exit $fail
