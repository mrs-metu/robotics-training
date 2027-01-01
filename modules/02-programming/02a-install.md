# 2.2a · Find an installed library

Why can a working program stop working when you move it? In this experiment you will install your encoder **inside your course folder**, then help Linux find the file it needs. You will deliberately encounter one error.

## Find the working copy

Open a fresh terminal and go to the output directory from [Lesson 2.2](02-cpp-build.md).

```console
$ cd ~/git/robotics-training/runs/programming
(no output)
```

The `ldd` tool lists the shared libraries an executable needs and the paths Linux would use. Inspect your own compiled program. Find the line containing `libencoder.so`. Your username and the address in parentheses will vary.

```console
$ ldd build/read_encoder
…
libencoder.so => /home/ada/git/robotics-training/runs/programming/build/libencoder.so (0x00007f9853b1e000)
```

Here the executable can find its library in `build`. The letters `so` stand for **shared object**. Several programs can load the same file when they start.

## Install into a folder you own

The instructions beginning with `install` in [CMakeLists.txt](../../examples/programming/cpp/CMakeLists.txt) say which finished files to copy and where to place them. `--prefix` sets the top of the installation folder. `$PWD` is the path Bash remembers for the current directory. Check this path before you install.

```console
$ pwd
/home/ada/git/robotics-training/runs/programming
```

Use your own installation folder. You do not need administrator privileges. Look for these three lines among the installation messages. A later run may say `Up-to-date`.

```console
$ cmake --install build --prefix "$PWD/install"
…
-- Installing: /home/ada/git/robotics-training/runs/programming/install/lib/libencoder.so
-- Installing: /home/ada/git/robotics-training/runs/programming/install/bin/read_encoder
…
-- Installing: /home/ada/git/robotics-training/runs/programming/install/include/encoder.hpp
```

Look at the three folders. Which holds the program?

```console
$ ls -1 install
bin
include
lib
```

- `bin` holds the executable a user can start.
- `include` holds the header another C++ program can read while compiling.
- `lib` holds the encoder library the executable needs when it runs.

## Diagnose the missing file

Try the installed copy. A fresh terminal with the default settings should produce the following error.

```console
$ ./install/bin/read_encoder
./install/bin/read_encoder: error while loading shared libraries: libencoder.so: cannot open shared object file: No such file or directory
```

Read the filename in the middle. Linux found the executable. It then looked for `libencoder.so` in its search locations. Compare this line with the one in your first test.

```console
$ ldd install/bin/read_encoder
…
libencoder.so => not found
```

If a path already appears, record it. It tells you which library your system would use. Now verify that the copy you installed really exists.

```console
$ ls install/lib
libencoder.so
```

Tell Linux to look in this folder when running the program. A variable assignment immediately before a command applies just to that invocation. This keeps the experiment local to the program you are testing.

```console
$ LD_LIBRARY_PATH="$PWD/install/lib" ./install/bin/read_encoder
1.5708 rad
```

## Look up an Ubuntu library

The same question arises with libraries provided by Ubuntu. For example, a C++ program that uses the Python C interface needs a file called `Python.h`. Module 1 installed the development package. Ask the Ubuntu package database which installed package owns this file. The architecture label may differ.

```console
$ dpkg -S /usr/include/python3.12/Python.h
libpython3.12-dev:amd64: /usr/include/python3.12/Python.h
```

Some libraries supply a small description for the `pkg-config` tool. Ask which options a compiler can use to find the Python headers. An option beginning with `-I` adds a folder for header searches. Your machine may report more than one folder.

```console
$ pkg-config --cflags python3
-I/usr/include/python3.12
```

**Checkpoint.** A compiler reports that `encoder.hpp` is missing. Another student has a finished program that fails to load `libencoder.so`. Point to the different folders you would inspect and explain at which stage each problem occurs.

---

[Module contents](README.md) · [Course overview](../../README.md)
