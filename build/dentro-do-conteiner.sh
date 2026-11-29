#!/usr/bin/env bash
# Roda no contêiner: aplica os patches e compila. /src (ro), /kit (ro), /build, /out.
set -euo pipefail
rm -rf /build/src /build/obj /out/*
cp -a /src /build/src
cd /build/src
for p in /kit/patches/*.patch; do
    echo "patch: ${p##*/}"
    patch -p1 -N --quiet < "$p"
done
mkdir -p /build/obj && cd /build/obj
../src/configure --prefix="$RUNTIME_PREFIX" --enable-archs=i386,x86_64 --disable-tests \
    --without-capi --without-gstreamer CPPFLAGS=-I/kit/kernel-headers CXX=g++ \
    i386_CC=i686-w64-mingw32-gcc i386_CXX=i686-w64-mingw32-g++ \
    x86_64_CC=x86_64-w64-mingw32-gcc x86_64_CXX=x86_64-w64-mingw32-g++
# As mesmas exigências do projeto original: sem elas o Rhino não funciona.
grep -q '^#define SONAME_LIBXDAMAGE ' include/config.h || { echo "faltou libXdamage"; exit 1; }
grep -q 'dlls/icu/x86_64-windows/icu.dll' Makefile || { echo "faltou o ICU (icu.dll)"; exit 1; }
grep -q '^#define SONAME_LIBVULKAN ' include/config.h || { echo "faltou Vulkan"; exit 1; }
make -j"$(nproc)"
make install DESTDIR=/out
