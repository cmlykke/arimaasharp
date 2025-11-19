cmake_minimum_required(VERSION 3.10)

# Project
project(sharp2015 LANGUAGES CXX)

# Require C++11 (the code uses <thread> and other C++11 features)
set(CMAKE_CXX_STANDARD 11)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Collect sources from all subdirectories
file(GLOB_RECURSE SHARP_SOURCES
  board/*.cpp
  book/*.cpp
  core/*.cpp
  eval/*.cpp
  learning/*.cpp
  main/*.cpp
  pattern/*.cpp
  program/*.cpp
  search/*.cpp
  setups/*.cpp
  test/*.cpp
)

add_executable(sharp2015 ${SHARP_SOURCES})

# Threads are used by the engine
find_package(Threads REQUIRED)
target_link_libraries(sharp2015 PRIVATE Threads::Threads)

# Reasonable defaults for Release builds
if(MSVC)
  target_compile_options(sharp2015 PRIVATE /O2)
else()
  target_compile_options(sharp2015 PRIVATE -O3)
endif()
