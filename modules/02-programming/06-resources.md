# 2.6 · Documentation and independent exercises

Choose the question you need to answer. Before opening the link, write down the term you would search for. Record the section that helped you and one observation from your test. Keep practice projects under `$LAB/examples/programming/` and generated files under `$LAB/runs/programming/`.

## C++ and build tools

1. [GCC support for C++17](https://gcc.gnu.org/projects/cxx-status.html#cxx17) — Compile a short program that prints `__cplusplus` with `g++ -std=c++14` and `g++ -std=c++17`. Compare the values.
2. [C++ Core Guidelines, C.121](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rh-abstract) — Implement two simulated sensors derived from `Sensor`. Use one function taking `Sensor&` to read both.
3. [Getting started with CMake](https://cmake.org/cmake/help/latest/guide/tutorial/Getting%20Started%20with%20CMake.html) — Move the sensor code into a `sensor` library. Identify the line that links it to a `demo` executable.
4. [CMake add_library](https://cmake.org/cmake/help/latest/command/add_library.html) — Build the sensor target as `STATIC` and `SHARED` in separate Linux build directories. Locate the `.a` and `.so` files.
5. [Installing and exporting CMake targets](https://cmake.org/cmake/help/latest/guide/importing-exporting/index.html) — Trace `install(TARGETS)` and `install(EXPORT)` in the guide. Install its `MathFunctions` example locally and locate both the library and `MathFunctionsConfig.cmake`.
6. [Finding CMake dependencies](https://cmake.org/cmake/help/latest/guide/using-dependencies/index.html) — Use `find_package` in a second project. Compare the supplied `CMAKE_PREFIX_PATH` with the resulting `MathFunctions_DIR`.

## Python objects and packages

7. [Class and instance variables](https://docs.python.org/3.12/tutorial/classes.html#class-and-instance-variables) — Give two encoders separate measurement histories. Add a reading to the left encoder and verify that the right history remains empty.
8. [PyPA packaging tutorial](https://packaging.python.org/en/latest/tutorials/packaging-projects/) — Use the setuptools option to create a practice package in `src/robot_lab`. Build it locally with `python -m build` and identify both distribution formats in `dist/`. Skip the publishing steps.
9. [Setuptools package discovery](https://setuptools.pypa.io/en/latest/userguide/package_discovery.html) — Add a second package under `src/`. Configure `include` to select only `robot_lab` and its subpackages. Inspect the rebuilt wheel.
10. [Python module search path](https://docs.python.org/3.12/tutorial/modules.html#the-module-search-path) — Install that wheel in a fresh virtual environment. Import it outside the project and use `robot_lab.__file__` and `sys.path` to identify which copy was loaded.

## Threads and synchronization

11. [Bjarne Stroustrup on threads](https://www.stroustrup.com/C++11FAQ.html#threads) — Have two C++ threads write 100 wheel samples each into separate arrays. Print the sizes after both `join()` calls.
12. [C++ Core Guidelines, CP.20](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconc-raii) — Protect a shared sample counter with one `std::mutex` and a named `std::lock_guard`. Check for 200 updates and mark where the guard releases the lock.
13. [Python threading](https://docs.python.org/3.12/library/threading.html) — Repeat the counter exercise using `Thread` and `Lock`. Identify which operations belong inside `with lock` and when the lock is released.

## Numerical methods and plotting

14. [NumPy arrays](https://numpy.org/doc/stable/user/absolute_beginners.html) — Explain why 101 equally spaced samples including both endpoints span 100 intervals.
15. [SciPy solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) — Compare runs with and without `t_eval`. Distinguish requested output times from steps chosen by the integrator.
16. [Matplotlib quick start](https://matplotlib.org/stable/users/explain/quick_start.html) — Plot the two time constants on one set of axes. Add units and label each curve so a reader can identify the slower response.

---

[Module contents](README.md) · [Course overview](../../README.md)
