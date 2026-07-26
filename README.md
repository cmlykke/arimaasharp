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


================================================================================
Setting search depth (AEI)
================================================================================

The engine supports an AEI option that caps how deep the iterative search may go.
The host can lower (or raise) this independently of time controls.

Option: depth
-------------

Syntax (AEI):

    setoption name depth value <N>

| Field | Description |
|-------|-------------|
| Name | `depth` (lowercase) |
| Value | Integer `N` (engine depth units used by Sharp’s iterative deepening) |
| Default | If never set: effectively uncapped for normal play (`AUTO_DEPTH` = 96); time control usually stops the search first |
| When it applies | Next search after the option is set (via `params.defaultMaxDepth` on the following `go` / ponder) |
| Confirmation | Engine logs: `log Max depth set to N` |

Value handling (release / non-dev build):

| Input | Result |
|-------|--------|
| `N` in 4 … 96 | Used as the max depth |
| `N < 4` | Raised to **4** (engine minimum) |
| `N > 96` | Clamped to **96** (`AUTO_DEPTH`) |
| `N ≤ 0` | Treated as **96** (`AUTO_DEPTH`) — not “search nothing” |

How it interacts with time
~~~~~~~~~~~~~~~~~~~~~~~~~~

- Depth is a **hard cap**, not a substitute for the clock.
- Search ends when **either** the time control expires **or** `defaultMaxDepth` is reached.
- Same thinking time + lower `depth` → shallower, typically weaker play.
- Plenty of time + low `depth` → the bot still stops at that depth.

Examples:

    # Shallow / weaker play under the same clock
    setoption name depth value 4

    # Moderate cap
    setoption name depth value 8

    # Deep cap (time will usually bind first)
    setoption name depth value 16

    # Effectively “no practical depth limit” in release (same as default uncapped behavior)
    setoption name depth value 96

Notes:

- Implemented in `main/mainaei.cpp` (`setoption` handler for `"depth"`).
- In release builds, if the requested max depth is ≤ 8, the engine may internally
  use depth+1 with a “brief last depth” mode; the host-facing option is still `depth`.
- Depth alone does not change eval noise; combine with `randdelta` if you want both
  a shallower tree and noisier evaluation (see below).


================================================================================
Extended AEI API documentation (randdelta)
================================================================================

This build of bot_sharp still speaks the standard Arimaa Engine Interface (AEI).
In addition, it accepts one extra `setoption` that was not part of the original
engine release: `randdelta`. (Search depth is documented separately above.)

Option: randdelta
-----------------

Syntax (AEI):

    setoption name randdelta value <N>

| Field | Description |
|-------|-------------|
| Name | `randdelta` (lowercase, same style as `depth`, `hash`, `threads`) |
| Value | Integer `N` |
| Allowed range | `0` … `16383` (values outside this range are clamped) |
| Default | `20` (`SearchParams::DEFAULT_RANDOM_DELTA`) if the option is never set |
| When it applies | Next `go` or ponder after the option is set |
| Protocol | Unchanged otherwise; all standard AEI commands remain valid |

Behavior:

- With randomization enabled (the normal AEI default), the engine adds eval noise
  at leaf positions. Three independent samples are drawn from the integer range
  `[-N, N]` and added to the static evaluation. That yields a roughly
  bell-shaped noise distribution with standard deviation on the order of `N`.
- Larger `N` makes move choice less consistent and typically weaker, without
  changing time controls, hash size, or depth limits set by the host.
- `N = 0` still allows other randomization behavior (e.g. shuffling equal root
  moves when randomize is on) but adds no eval noise.
- Setting the option logs a confirmation line, e.g. `log Randdelta set to 200`.

Examples:

    # Default strength noise (same as omitting the option)
    setoption name randdelta value 20

    # Mildly weaker / more varied play
    setoption name randdelta value 200

    # Much weaker (large eval noise)
    setoption name randdelta value 2000

Related existing options (unchanged):

- `depth`, `hash`, `threads`, time-control options (`tcmove`, `tcreserve`, …)
- Dev builds only: `randomize` (bool) can turn randomization off entirely

Implementation notes for integrators:

- One executable can host many “strength levels” by sending different
  `randdelta` values before each game or search; separate EXEs are not required.
- The option is implemented in `main/mainaei.cpp` and applied via
  `AsyncBot::setRandDelta` when a search starts.


--------------------------------------------------------------------------------
Rationale (background / design notes — not part of the AEI protocol)
--------------------------------------------------------------------------------

Why expose randdelta at all?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The goal was to offer multiple playing strengths from a single binary that still
follows AEI, without relying on thinking time as the handicap. Host software
already controls the clock; strength differences must come from how the engine
evaluates positions, not from giving weaker engines less time.

Eval noise (`randDelta`) was already built into Sharp’s search. The default
noise half-width was hard-coded to 20 whenever AEI randomization was on. Making
that value settable is the smallest API change that:

- reuses existing search code (no new evaluation or search algorithm),
- keeps time control fully under host control,
- allows a continuous ladder of strengths (e.g. 20 → 100 → 500 → 2000 → …),
- avoids maintaining many separately compiled EXEs.

What the noise actually does
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On each leaf evaluation, if randomization is active and `randDelta > 0`:

    d  = 2 * randDelta + 1          // width of the discrete interval
    d2 = d * d                      // packs two base-d samples

    sample1, sample2 from hash % d2  (two independent values in [0, d))
    sample3 from the upper hash bits  (third independent value in [0, d))

    eval += sample1 - randDelta
    eval += sample2 - randDelta
    eval += sample3 - randDelta

So three samples in `[-Δ, Δ]` are summed (total noise roughly in `[-3Δ, 3Δ]`).
The samples are derived from the position hash and the search’s random seed, so
they are stable for a given position within a search but vary across seeds.

Why the maximum is 16383
~~~~~~~~~~~~~~~~~~~~~~~~

16383 is an implementation safety limit, not a rule of Arimaa.

    16383 = 2^14 − 1

If `Δ = 16383`, then:

    d  = 2×16383 + 1 = 32767 = 2^15 − 1   (max positive 16-bit signed integer)
    d² = 32767² = 1,073,676,289           (still fits in a signed 32-bit int)

The original `SearchParams::setRandomize` rejects any `rDelta` outside
`[0, 16383]` because `d` and `d2` are computed as plain `int`s. Overflowing
`d*d` would break `hash % d2` and corrupt the packed random samples. Cap
16383 keeps `d` at a clean power-of-two-related bound (`2^15 − 1`) and keeps
`d²` safely inside 32-bit signed range.

Even at the maximum, total noise is only on the order of ±3Δ ≈ ±49k eval
points—already enormous compared to the default `Δ = 20`. Strength handicaps
will normally use much smaller values.

What this is not for
~~~~~~~~~~~~~~~~~~~~

- It is not a substitute for depth limits or for disabling quiescence if you need
  true beginner-level tactical blindness; large `randdelta` mainly makes play
  noisy and blunder-prone while still using full search structure.
- It does not change the AEI clock options; the host still owns thinking time.
- Values above 16383 are not supported by this sampling implementation without
  changing the integer math in `search.cpp`.


