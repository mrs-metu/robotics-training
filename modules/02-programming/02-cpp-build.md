# 2.2 · Compile, link and install a C++17 library

Follow one measurement from the [public interface](../../examples/programming/cpp/encoder.hpp) through the [implementation](../../examples/programming/cpp/encoder.cpp) to the [calling program](../../examples/programming/cpp/main.cpp). Identify where the resolution is validated and why the conversion uses floating-point arithmetic.

## Compare two builds

Compile the two translation units directly, then inspect the targets in [CMakeLists.txt](../../examples/programming/cpp/CMakeLists.txt). Predict which binary depends on a separate encoder library.

```bash
cd "$LAB/examples/programming/cpp"
out="$LAB/runs/programming"
mkdir -p "$out"
g++ -std=c++17 -Wall -Wextra main.cpp encoder.cpp -o "$out/direct"
"$out/direct"
cmake -S . -B "$out/build"
cmake --build "$out/build"
"$out/build/read_encoder"
ldd "$out/build/read_encoder" | grep encoder
ctest --test-dir "$out/build" --output-on-failure
```

Both programs should print approximately `1.5708 rad`. The CMake build creates a shared library. The [angle tests](../../examples/programming/cpp/check_encoder.cpp) cover zero, signed quarter turns, a full turn, independent calibration and invalid resolutions.

## Test the installed program

```bash
out="$LAB/runs/programming"
cmake --install "$out/build" --prefix "$out/install"
cd "$out"
LD_LIBRARY_PATH="$out/install/lib" "$out/install/bin/read_encoder"
```

| Stage | What must be found? | Evidence |
|---|---|---|
| Compilation | Declarations in `encoder.hpp` | Check the include directory. |
| Linking | Definitions of the encoder methods | Find the library in `target_link_libraries`. |
| Execution | The shared object `libencoder.so` | Inspect the path shown by `ldd`. |

The command sets the library path for one invocation. Installing the header and shared object alone does not provide `find_package(encoder)`. A consumer would also need a package configuration file or a suitable find module.

## Make two independent changes

1. Replace `SHARED` with `STATIC` and add `ARCHIVE DESTINATION lib` to the installation rule. Repeat the CMake commands using `$out/static-build` and `$out/static-install`. Locate the archive and explain why `ldd` no longer lists the encoder. Keep the original build for Lesson 2.4.
2. Change the argument of `read` from a reference to a borrowed `const Encoder*`. Decide how to handle `nullptr` before dereferencing it. Test a null pointer and a valid object. The caller must keep the object alive and retain ownership.

---

[Module contents](README.md) · [Course overview](../../README.md)
