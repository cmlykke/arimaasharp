This repo is a public archive of the source code for bot_sharp, a project that was started all the way back in 2007, and which by 2015 became the strongest available bot for the game Arimaa: [http://arimaa.com/arimaa/](http://arimaa.com/arimaa/). Since then, Sharp has been superseded by much stronger and more advanced bots written by others based on deep learning and/or AlphaZero-style methods.

Compiled binaries can be found here: http://arimaa.com/arimaa/forum/cgi/YaBB.cgi?board=devTalk;action=display;num=1526353703

The release of this code is mostly to make it available out of historical interest. No further development is planned, and no support is being provided to users wishing to run the above binaries or wishing to compile and run it from source.

See LICENSE file for license.


- cmlykke run guide:

- install scoop

- open powershell as administrator:
- Set-ExecutionPolicy RemoteSigned

- then close Powershell as administrator and open a normal powershell

  irm get.scoop.sh | iex

- scoop install cmake

- run this in Windows Powershell:
- PS C:\Users\hjlyk\CLionProjects\arimaasharp\build> cmake -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release ..; nmake


Build and run (community instructions)
-------------------------------------
While no official support is provided, the repository now includes a minimal CMake build file so you can compile and run locally on Windows, Linux, or macOS.

Prerequisites
- A C++ compiler with C++11 support (MSVC 2019+/2022, clang++, or g++).
- CMake 3.10+ (or use CLion which bundles CMake).

Quick start with CMake (all platforms)
1) Open a terminal in the project root.
2) Configure and build in Release mode:
   - Windows (PowerShell):
     mkdir build; cd build; cmake -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release ..; nmake
     or with Visual Studio generator: cmake -G "Visual Studio 17 2022" -A x64 ..; cmake --build . --config Release
   - Linux/macOS:
     mkdir build && cd build && cmake -DCMAKE_BUILD_TYPE=Release .. && cmake --build . --config Release -- -j

This produces an executable named "sharp2015" (or sharp2015.exe on Windows) in the build directory.

Building with CLion (no PowerShell) — step by step
- Open CLion and choose File → Open… → select the project root folder (the one containing CMakeLists.txt). CLion will automatically run CMake.
- Configure a Toolchain (first time only):
  - Windows (recommended): Visual Studio toolchain (MSVC). Install “Visual Studio 2022 Build Tools” or full VS with the C++ workload. Then in CLion: File → Settings → Build, Execution, Deployment → Toolchains → Add “Visual Studio” and pick VS 2022 x64. Alternatively, you can use MinGW if you already have it installed.
  - macOS: use the default Xcode/Command Line Tools toolchain.
  - Linux: use the default system GCC/Clang toolchain.
- Profiles (Debug/Release):
  - Go to File → Settings → Build, Execution, Deployment → CMake.
  - Ensure you have a “Release” profile. If not, click “+” and create one with CMake options: -DCMAKE_BUILD_TYPE=Release
  - Keep the default “Debug” profile for debugging; use “Release” for best performance.
- Select the “Release” profile from the top‑right CMake profile selector in CLion.
- Build the target:
  - From the top target dropdown, choose “sharp2015”.
  - Click Build → Build ‘sharp2015’ (or press Ctrl+F9). CLion will compile everything without any external terminal.
- Run from CLion:
  - Go to Run → Edit Configurations… → + → CMake Application.
  - Target: sharp2015
  - Program arguments: enter what you want to run, for example:
    - aei
    - version
    - analyze -b "rrrddrrr/r.c.mc.r/.h*..*h./...eE.../......../..*..*H./RMCH.C.R/RRRDDRRR" -p 1 -t 10 -threads 4
  - Working directory: leave default (the build dir) unless you need files from the project root.
  - Choose the Release profile for the configuration if you want maximum speed.
  - Click Run/Debug.

Where CLion puts the binary
- CLion uses per‑profile build folders under the project root:
  - Windows: cmake-build-release\sharp2015.exe (Release) or cmake-build-debug\sharp2015.exe (Debug)
  - Linux/macOS: cmake-build-release/sharp2015 (Release) or cmake-build-debug/sharp2015 (Debug)

Where is the binary?
- After building with CMake, the executable appears in your build directory (e.g., build/sharp2015 on Linux/macOS, build\sharp2015.exe on Windows). You can run it from there.

How to run
The program supports several subcommands. If you run without arguments, it prints usage for the legacy getMove UI. Typical usage:

1) AEI engine mode (recommended for GUI integration)
   - Run: ./sharp2015 aei
   - Implements the Arimaa Engine Interface (AEI). See: http://arimaa.janzert.com/aei/aei-protocol.html

2) Analyze a position from the command line
   - Run (Linux/macOS): ./sharp2015 analyze -b <POSITION_STRING> -p <PLAYER> -t <SECONDS> -threads <N>
   - Run (Windows PowerShell): .\sharp2015.exe analyze -b "<POSITION_STRING>" -p <PLAYER> -t <SECONDS> -threads <N>
   - "analyze" is an alias of the internal searchMoves command.

3) Legacy getMove-style interface
   Usage: sharp2015 <posFile> <moveFile> <stateFile> <-flags>
          sharp2015 <-flags>
   Common flags:
   - -b B: override the board position string
   - -p P: set current player (1 for Gold, 0 for Silver)
   - -d D: set maximum nominal search depth (in steps)
   - -t T: set maximum search time in seconds (0 = unbounded)
   - -threads N: number of parallel threads
   - -seed S: fixed RNG seed
   - -hashmem H: main hashtable memory limit (e.g., 512MB)
   - -movefile F: infer board from a move file

Examples
- Print version
  - Linux/macOS: ./sharp2015 version
  - Windows: .\sharp2015.exe version
- AEI mode
  - Linux/macOS: ./sharp2015 aei
  - Windows: .\sharp2015.exe aei
- Analyze a position (Gold to move, 10 seconds, 4 threads)
  - Linux/macOS:
    ./sharp2015 analyze -b "rrrddrrr/r.c.mc.r/.h*..*h./...eE.../......../..*..*H./RMCH.C.R/RRRDDRRR" -p 1 -t 10 -threads 4
  - Windows (PowerShell):
    .\sharp2015.exe analyze -b "rrrddrrr/r.c.mc.r/.h*..*h./...eE.../......../..*..*H./RMCH.C.R/RRRDDRRR" -p 1 -t 10 -threads 4
- Legacy getMove with only flags (no files)
  - Linux/macOS: ./sharp2015 -b "rrrddrrr/..." -p 1 -t 5 -threads 2
  - Windows: .\sharp2015.exe -b "rrrddrrr/..." -p 1 -t 5 -threads 2

Running from CLion
- Open Run | Edit Configurations…
- Select target: sharp2015
- Set Program arguments for the command you want, for example:
  - aei
  - analyze -b "rrrddrrr/r.c.mc.r/.h*..*h./...eE.../......../..*..*H./RMCH.C.R/RRRDDRRR" -p 1 -t 10 -threads 4
- Choose Release configuration for best performance, then click Run.

CLion troubleshooting
- CLion shows “No C compiler found” or can’t detect VS:
  - Install “Visual Studio 2022 Build Tools” (Desktop development with C++) or full Visual Studio with C++ workload. Restart CLion and select the Visual Studio toolchain (x64).
- linker error for threads on Linux/macOS:
  - Ensure system pthreads are available. Our CMake already links Threads::Threads; install developer toolchains (build‑essential on Debian/Ubuntu, Xcode CLT on macOS).
- Want MinGW instead of MSVC on Windows:
  - Install MinGW‑w64, then in CLion Toolchains select “MinGW”. Consider the bundled Ninja generator (CLion can auto‑use Ninja) for faster builds.
- Need to switch Debug/Release:
  - Use the profile selector at the top right of CLion, or edit profiles under Settings → CMake. Make sure Release profile has -DCMAKE_BUILD_TYPE=Release.
- CMake cache issues after changing toolchain:
  - Click “Reload CMake Project” or delete the cmake-build-* folders and let CLion regenerate.

Notes
- Some test or developer-only commands exist; the primary supported ones are aei, analyze, and getMove.
- If you get linker errors about threads on Linux/macOS, ensure pthreads is available (CMake links Threads::Threads).
- Performance: building in Release mode is strongly recommended.

FAQ
- Q: In PowerShell, is this command sufficient to build the project?
  
  cmake -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release
  
  A: Not by itself. You need to:
  - run it from a separate build directory and point CMake at the source with ".."
  - invoke the build tool (nmake) after configuration
  - make sure you are in a Visual Studio Developer Command Prompt (or have run vcvars) so MSVC tools are on PATH.
  
  Example (PowerShell):
  - mkdir build; cd build; cmake -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release ..; nmake
  
  Alternatives:
  - Visual Studio generator (no nmake needed):
    cmake -G "Visual Studio 17 2022" -A x64 ..; cmake --build . --config Release
  - Ninja (if you have Ninja installed):
    cmake -G "Ninja" -DCMAKE_BUILD_TYPE=Release ..; ninja

Troubleshooting (Windows): "cmake/nmake is not recognized"
-----------------------------------------------------------
If you see errors like "cmake is not recognized" or "nmake is not recognized", your tools are not on PATH. Here are fixes you can copy-paste:

1) Install CMake (and add to PATH)
- Using winget (Windows 10/11):
  - winget install --id Kitware.CMake -e
- Using Chocolatey:
  - choco install cmake --installargs 'ADD_CMAKE_TO_PATH=System' -y
- Verify:
  - where cmake
  - cmake --version

2) Use a Visual Studio Developer Command Prompt for MSVC tools
- Open: Start Menu → "x64 Native Tools Command Prompt for VS 2022".
- From there, cd to your project build folder and run the commands:
  - cmake -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release ..
  - nmake
- Verify tools are available:
  - where nmake
  - cl

3) Avoid NMake by using the Visual Studio generator (works in a normal PowerShell once CMake is installed)
- mkdir build; cd build; cmake -G "Visual Studio 17 2022" -A x64 ..; cmake --build . --config Release

4) Alternative: Ninja generator (if Ninja is installed)
- winget install Ninja-build.Ninja  (or choco install ninja -y)
- mkdir build; cd build; cmake -G "Ninja" -DCMAKE_BUILD_TYPE=Release ..; ninja

5) CLion
- CLion bundles CMake. Configure a Toolchain that points to your MSVC or MinGW toolset, open the project, select Release, and build the sharp2015 target.

Notes
- In PowerShell, a semicolon (;) separates commands. If the first command (cmake …) fails, the second (nmake) will still run and also fail. Fix the first error (usually PATH or missing install) before re-running.

Windows specifics (clarification of "..; nmake")
- What does ".." mean? When you are inside the build directory, ".." points CMake to the parent folder, which is the project source directory containing CMakeLists.txt. Without it, CMake won’t know where your sources are.
- What does "nmake" do? After CMake generates NMake makefiles, the command "nmake" actually compiles the code using those files. Think of it as the build step.
- Do I need a special prompt? Yes. For MSVC + NMake you must use a "x64 Native Tools Command Prompt for VS" (or run vcvarsall.bat) so that cl.exe and nmake are on PATH.

If you are already in this folder:
  C:\Users\hjlyk\CLionProjects\arimaasharp\build

Run exactly these commands (PowerShell or the VS Developer Command Prompt):
- cmake -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release ..
- nmake

After this finishes, you should have:
- C:\Users\hjlyk\CLionProjects\arimaasharp\build\sharp2015.exe

You can then run commands like:
- .\sharp2015.exe version
- .\sharp2015.exe aei
- .\sharp2015.exe analyze -b "rrrddrrr/r.c.mc.r/.h*..*h./...eE.../......../..*..*H./RMCH.C.R/RRRDDRRR" -p 1 -t 10 -threads 4

Common PowerShell mistakes (and fixes)
- Incorrect: NMake Makefiles" -DCMAKE_BUILD_TYPE=Release ..; nmake
  - Why wrong: it’s missing the leading "cmake -G " part. PowerShell treats the semicolon as a command separator, but the first command must be the full CMake configure command.
  - Correct: cmake -G "NMake Makefiles" -DCMAKE_BUILD_TYPE=Release ..; nmake
- Running CMake from the project root without specifying a separate build directory. Prefer building in a "build" subfolder and pass ".." to point at the sources.
- Not using a VS Developer Command Prompt (or not having vcvars set), causing "cl.exe" or "nmake" not found errors. Open the "x64 Native Tools Command Prompt for VS" and then run the commands above.

Issuing commands cheat sheet
- aei — speaks the Arimaa Engine Interface over stdin/stdout for use with GUIs or scripts. You typically integrate it with an AEI-compatible GUI rather than typing manually.
- analyze — search the given position and report the best line(s). Key flags:
  - -b <pos>   Position string (8 ranks separated by '/', or any non-whitespace delimiters)
  - -p <0|1>   Side to move (1 = Gold, 0 = Silver)
  - -t <sec>   Time limit in seconds (0 = no limit)
  - -threads N Number of search threads
- getMove (legacy) — same flags as above; when no files are given it behaves like a flag-only mode.




