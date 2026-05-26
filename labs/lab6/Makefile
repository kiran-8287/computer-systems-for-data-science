# Makefile for Linking and Libraries Lab (STUB)
# Structure is correct, but contains intentional mistakes.

CC = gcc
CFLAGS = -Wall -Wextra
PICFLAGS = -fPIC

all: app app_static app_shared

# -------------------------
# Object files
# -------------------------

main.o: main.c
	$(CC) $(CFLAGS) -c main.c

libcsv.o: libcsv.c
	$(CC) $(CFLAGS) -c libcsv.c

# ❌ Missing PIC flags
libcsv_pic.o: libcsv.c
	$(CC) $(CFLAGS) $(PICFLAGS) -c libcsv.c -o libcsv_pic.o

# -------------------------
# Part 1 — Direct linking
# -------------------------

# ❌ Missing libcsv.o
app: main.o libcsv.o
	$(CC) main.o libcsv.o -o app

# -------------------------
# Part 2 — Static library
# -------------------------

libcsv.a: libcsv.o
	ar rcs libcsv.a libcsv.o

# ❌ Missing -L.
app_static: main.o libcsv.a
	$(CC) main.o -L. -lcsv -o app_static

# -------------------------
# Part 3 — Shared library
# -------------------------

libcsv.so: libcsv_pic.o
	$(CC) -shared -o libcsv.so libcsv_pic.o

# ❌ Missing -L.
app_shared: main.o libcsv.so
	$(CC) main.o -L. -lcsv -o app_shared

# -------------------------
# Utility
# -------------------------

run_static: app_static
	./app_static

# ❌ Will fail until fixed
run_shared: app_shared
	LD_LIBRARY_PATH=. ./app_shared

clean:
	rm -f *.o *.a *.so app app_static app_shared