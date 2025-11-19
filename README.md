This repo is a public archive of the source code for bot_sharp, a project that was started all the way back in 2007, and which by 2015 became the strongest available bot for the game Arimaa: [http://arimaa.com/arimaa/](http://arimaa.com/arimaa/). Since then, Sharp has been superseded by much stronger and more advanced bots written by others based on deep learning and/or AlphaZero-style methods.

Compiled binaries can be found here: http://arimaa.com/arimaa/forum/cgi/YaBB.cgi?board=devTalk;action=display;num=1526353703

The release of this code is mostly to make it available out of historical interest. No further development is planned, and no support is being provided to users wishing to run the above binaries or wishing to compile and run it from source.

See LICENSE file for license.


- cmlykke install and run guide:

- install scoop

- open powershell as administrator:
- Set-ExecutionPolicy RemoteSigned

- then close Powershell as administrator and open a normal powershell

  irm get.scoop.sh | iex

- scoop install cmake

- run this in Windows Powershell:
  scoop install gcc
  scoop install ninja
  cmake -G "Ninja" -DCMAKE_BUILD_TYPE=Release ..
  ninja

After this finishes, you should have:
- C:\Users\hjlyk\CLionProjects\arimaasharp\build\sharp2015.exe

In the build 

- Reopen powershell as administrator, and set execution policy to 
- Set-ExecutionPolicy Restricted -Scope LocalMachine
- Set-ExecutionPolicy Restricted -Scope CurrentUser


Why we changed book.cpp, featuremove.cpp, and featuremovelite.cpp
-----------------------------------------------------------------
These edits were necessary for cross-compiler portability (not to change behavior):

- book/book.cpp
  - Problem: GCC reported an overload ambiguity involving std::abs when a local abs(double) existed, e.g. errors like “candidate: long long int std::abs(long long int) … candidate: double abs(double)”.
  - Cause: Defining a global abs(double) shadows/competes with the std::abs overload set, confusing overload resolution on some compilers.
  - Fix: Removed the custom abs usage, included <cmath>, and used:
    - std::fabs for floating-point magnitudes
    - std::abs for integer magnitudes
    This eliminates the ambiguity while keeping the numeric logic identical.

- learning/featuremove.cpp and learning/featuremovelite.cpp
  - Problem: With GCC/Ninja, the build failed because math functions were used without including <cmath> and without the std:: qualifier (unqualified log/exp). GCC is stricter than MSVC/Clang in this case.
  - Fix: Included <cmath> and changed uses to std::log and std::exp. This is the standard‑conformant way and works across compilers.
  - Additionally in featuremovelite.cpp: removed an unused Boost include (#include <boost/static_assert.hpp>) to avoid a needless dependency and simplify setup.

Impact
- Purely build/portability fixes; there is no intended functional change to the engine’s behavior or evaluation. The changes simply allow the project to compile cleanly with GCC (e.g., via Ninja on Windows or typical Linux setups) in addition to MSVC/Clang.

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


