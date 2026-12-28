#!/bin/sh
# Minimal single-node Cassandra server with client TLS enabled on 9042.
# The official image has keytool but not openssl, so generate the test
# keystore inside the container with the bundled JDK.
set -eu
keytool -genkeypair \
  -alias server \
  -keyalg RSA -keysize 2048 -validity 1 \
  -dname "CN=localhost" \
  -ext "SAN=dns:localhost,ip:127.0.0.1" \
  -keystore /tmp/cassandra-server.p12 \
  -storetype PKCS12 \
  -storepass changeit -keypass changeit >/dev/null 2>&1
awk '
/^client_encryption_options:/ { inblock=1; print; next }
inblock && /^[^ #]/ { inblock=0 }
inblock && /^  enabled:/ { print "  enabled: true"; next }
inblock && /^  #?keystore:/ { print "  keystore: /tmp/cassandra-server.p12"; next }
inblock && /^  #?keystore_password:/ { print "  keystore_password: changeit"; next }
inblock && /^  #?store_type:/ { print "  store_type: PKCS12"; next }
{ print }
' /etc/cassandra/cassandra.yaml > /tmp/cassandra.yaml
cp /tmp/cassandra.yaml /etc/cassandra/cassandra.yaml
exec docker-entrypoint.sh cassandra -f
