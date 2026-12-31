# 2.1 · One measurement, three ways to package it

An encoder produces 4,096 counts per revolution. What should the software report after 1,024 counts? One quarter turn is π/2 radians. Reversing the direction changes the sign.

In this module you will turn that calculation into C++ and Python libraries and use them outside their source directories. You should already know basic syntax in both languages. Set `LAB` to the absolute path of this repository as in Module 1.

## Identify the boundaries

Keep the angle calculation separate from file access, communication and plotting. This lets you test the conversion without a sensor or simulator and reuse it when the ROS version changes. A ROS 2 package can contain either kind of library.

| Question | C++ library | Python package | ROS 2 package |
|---|---|---|---|
| What does it provide? | Headers and compiled code, or headers alone | Importable modules and subpackages | Package identity, dependencies, nodes, libraries and shared configuration |
| What describes it here? | `CMakeLists.txt` | `pyproject.toml` | `package.xml` and files for the chosen build type |
| How is it located? | CMake targets, `find_package`, header and linker search paths | The active interpreter’s `sys.path` | The ament index and installation prefixes after sourcing the environment |
| How do you use it? | Include a header and link the target | Import a module | Run or launch a node, or declare a dependency |
| What can you inspect? | Headers, `.a`, `.so` and executables | A wheel, installed modules and command entry points | Package records, executables and resources under `install/`, including `share/` |

## Trace a dependency on Ubuntu 24.04

Find the development package, the installed header and the options a compiler needs. Then locate the Python module imported by the system interpreter.

```bash
apt search '^python3-dev$'
dpkg -L libpython3.12-dev | grep '/Python.h$'
pkg-config --cflags python3
/usr/bin/python3 -c "import sys, numpy; print(sys.path); print(numpy.__file__)"
```

**Check your reasoning.** Which command finds installation candidates? Which one lists files already installed? Compare the directory containing `Python.h` with the compiler’s `-I` paths. A library needs discoverable `.pc` metadata for `pkg-config` to report its flags. A failed lookup alone cannot establish that the library is absent.

**Try independently.** For a 2,048-count encoder, predict the angles at −512 and 2,048 ticks. Save your predictions for the next two lessons.

---

[Module contents](README.md) · [Course overview](../../README.md)
