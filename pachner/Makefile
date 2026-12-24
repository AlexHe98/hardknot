# Compile C++ programs that use Regina.
# This uses the installation of Regina beneath /usr/local/.

% : %.cc
	c++ -O3 '$<' `/usr/local/bin/regina-engine-config --cflags --libs`  -o '$@'

% : %.cpp
	c++ -O3 '$<' `/usr/local/bin/regina-engine-config --cflags --libs`  -o '$@'
