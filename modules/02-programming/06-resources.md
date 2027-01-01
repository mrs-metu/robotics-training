# 2.6 · References and independent practice

Pick one task you struggled with. Write down what you expected, the result you obtained and a short phrase you could search for. Open the matching reference below. Use Ctrl+F to find the term in the page. Then close the reference and test what you learned.

## First programs

| Question | Reference | Try it |
|---|---|---|
| What makes a Python script executable? | [Python 3.12, executable scripts](https://docs.python.org/3.12/tutorial/appendix.html#executable-python-scripts) | Run `wheel.py` both ways from [2.1](01-package-types.md). Which command asks Linux to read the shebang? |
| What does division do in Python? | [Python 3.12, numbers](https://docs.python.org/3.12/tutorial/introduction.html#numbers) | Explain the result of dividing 1,024 ticks by 4,096. Compare with the integer-division mistake in [2.1.1](01a-first-cpp.md). |
| How can a function give a result back? | [Python functions](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) | Find `return`. Call your angle function twice and add the answers before displaying anything. |
| What does the compiler do with a source file? | [GCC compilation stages](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) and [C++17 support](https://gcc.gnu.org/projects/cxx-status.html#cxx17) | Identify the input and output in your first C++ build. Create a second executable with a different name. |

## Libraries and packages

| Question | Reference | Try it |
|---|---|---|
| How does the C++ program find the encoder? | [CMake tutorial](https://cmake.org/cmake/help/latest/guide/tutorial/index.html) and [target_link_libraries](https://cmake.org/cmake/help/latest/command/target_link_libraries.html) | Point to the file that defines the library, then the CMake instruction that connects it to the executable. |
| Why are the Python library and import spelled differently? | [Python packaging tutorial](https://packaging.python.org/en/latest/tutorials/packaging-projects/) and [setuptools package discovery](https://setuptools.pypa.io/en/latest/userguide/package_discovery.html) | Find the distribution name in `pyproject.toml` and compare it with the folder under `src`. Skip the publishing steps. |
| Which copy of my module did Python load? | [Python module search path](https://docs.python.org/3.12/tutorial/modules.html#the-module-search-path) and [pip local project installs](https://pip.pypa.io/en/stable/topics/local-project-installs/) | Use the probe from [2.3](03-python-package.md). Show how its first output line changes after an editable install. |

## Objects and threads

Return to one pair in [the OOP examples](../../examples/programming/oop/) and explain both implementations aloud. Follow an object from construction through its last use. Try one of the changes below on your exercise branch.

| Question | Reference | Try it |
|---|---|---|
| Who can change a field? | [C++ classes and member access](https://www.learncpp.com/cpp-tutorial/public-and-private-members-and-access-specifiers/) and [Python properties](https://docs.python.org/3.12/library/functions.html#property) | Find the guard against zero resolution in the two setters. Explain why both constructors use the setter. |
| Who sees a changed calibration? | [Python shallow copies](https://docs.python.org/3.12/library/copy.html) and [C++ pointers](https://en.cppreference.com/w/cpp/language/pointer.html) | Demonstrate the four outcomes in [2.4](04-objects-and-threads.md) from memory. |
| What belongs to each object? | [Python classes](https://docs.python.org/3.12/tutorial/classes.html#class-and-instance-variables) | Give two encoders separate lists of readings. Append one value to the first list. Check that the other stays empty. |
| When does a caller select a different method? | [Python inheritance](https://docs.python.org/3.12/tutorial/classes.html#inheritance) and [C++ interface guidance](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rh-abstract) | Introduce one deliberately faulty sensor in [2.4.1](04a-sensors.md). Can you identify it from its readings? |
| Why should both workers finish before writing the file? | [Python threading](https://docs.python.org/3.12/library/threading.html) and [C++ thread examples](https://www.stroustrup.com/C++11FAQ.html#threads) | Locate the two calls to `join` and the first line that opens the CSV. Explain the order. |
| When does the lock get released? | [C++ lock guards](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rconc-raii) and [Python locks](https://docs.python.org/3.12/library/threading.html#lock-objects) | Mark exactly where the list and the counter are protected in each logger. |

## Plots and numerical checks

Read [NumPy for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) to understand the sample array. In the [SciPy solver reference](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html), look for `t_eval`. These are the times at which we request output. The solver can use other times for its internal calculations. Use the [Matplotlib quick start](https://matplotlib.org/stable/users/explain/quick_start.html) to put the two response curves from [2.5](05-step-response.md) on one set of axes and label both time constants.

## Optional extension after the checkpoints

Try a different way to distribute the C++ code. Read [CMake add_library](https://cmake.org/cmake/help/latest/command/add_library.html). A static library stores compiled code in an archive. The linker can copy the pieces it needs into the finished program. On your exercise branch change `SHARED` to `STATIC` and add `ARCHIVE DESTINATION lib` to the install rule. Use a separate build directory called `static-build`. Explain why the encoder library no longer appears in the executable's list of shared libraries.

For a separate project to locate the library automatically, investigate [installing and exporting targets](https://cmake.org/cmake/help/latest/guide/importing-exporting/index.html) and [finding dependencies](https://cmake.org/cmake/help/latest/guide/using-dependencies/index.html). Compare the installed files with those from [2.2.1](02a-install.md).

**Ready for ROS 2?** From a fresh terminal, produce one angle in each language. Show the file that performs the conversion. Change the resolution for one encoder and verify the other stays unchanged. Finally, point to a shared measurement and the code that protects it. If one part feels unfamiliar, repeat just that experiment with a new input.

---

[Module contents](README.md) · [Course overview](../../README.md)
