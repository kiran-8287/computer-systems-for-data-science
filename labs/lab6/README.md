# Lab: Linking, Loading, and Libraries in C

---

## Files Provided

* `main.c` → Application using a CSV parser
* `libcsv.c`, `csv.h` → Library implementation and interface
* `Makefile` → Build script (intentionally contains errors)

---

## Expected Outputs

By the end of the lab, you should generate:

* `app` → directly linked executable
* `libcsv.a` → static library
* `app_static` → executable using static library
* `libcsv.so` → shared library
* `app_shared` → executable using shared library

---

## Tasks

### Part 1 — Fix Direct Compilation

Run:

```
make
```

* The build will fail or produce an incomplete result
* Modify the Makefile so that:

  ```
  app
  ```

  builds and runs correctly

---

### Part 2 — Create Static Library

Update the build process to:

1. Compile `libcsv.c` into an object file
2. Create a static library:

   ```
   libcsv.a
   ```
3. Link it with `main.c` to produce:

   ```
   app_static
   ```

---

### Part 3 — Create Shared Library

Extend the Makefile to:

1. Compile position-independent code
2. Create:

   ```
   libcsv.so
   ```
3. Link dynamically to produce:

   ```
   app_shared
   ```

---

### Part 4 — Fix Runtime Issue

Run:

```
./app_shared
```

* If it fails, fix the issue **without modifying source code**

### Part 5 — Binary Inspection

Run:

```
nm libcsv.a | grep csv_init
ldd app_shared
```

Explain what each command reveals.

---

## Rules

* Do NOT modify:

  * `libcsv.c`
  * `csv.h`
* Modify only:

  * `Makefile`
* Do NOT use external libraries or package managers

---

## Hints (Use only if needed)

* Static libraries use `ar`
* Shared libraries require:

  * `-fPIC`
  * `-shared`
* Library naming convention:

  * `libxyz.a` → `-lxyz`
* The linker searches in specific directories (`-L`)
* The runtime loader uses environment variables


