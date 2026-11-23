# Compile C++ programs that use Regina.

CXXFLAGS = -std=c++20 -I. -O3
BASE =
LDLIBS =

# This uses the installation of Regina beneath the following directory.
# When changing this to a different directory, make sure to omit the trailing '/'
REGINA_DIR = /usr/local

all: group meridian randomise updown

# Target-specific variables
group: BASE += groupbase.cpp
meridian: BASE += groupbase.cpp updownbase.cpp
randomise updown: BASE += updownbase.cpp
meridian: LDLIBS += -lgap

% : %.cpp $(BASE)
	c++ $(CXXFLAGS) $(BASE) '$<' `$(REGINA_DIR)/bin/regina-engine-config --cflags --libs` $(LDLIBS) -o '$@'
