# Compile C++ programs that use Regina.
# This uses the installation of Regina beneath /usr/local/.

CXXFLAGS = -std=c++20 -I. -O3
BASE = updownbase.cpp

% : %.cpp $(BASE)
	c++ $(CXXFLAGS) $(BASE) '$<' `/usr/local/bin/regina-engine-config --cflags --libs`  -o '$@'
