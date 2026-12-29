# ML-DSA test certificates

Test-only ML-DSA-65 CA and leaf certificate used by the client and server TLS harnesses to measure post-quantum certificate and signature support. The private keys are stored in seed-only PKCS#8 form so TLS stacks that reject keys carrying both seed and expanded key, such as Go crypto/x509, can load them. These files are not secrets and are never used outside the local test container.
