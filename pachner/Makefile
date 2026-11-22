# Compile C++ programs that use Regina.
# This uses the installation of Regina beneath /home/562/ah2202/.local/.

% : %.cc
	c++ -O3 '$<' `/home/562/ah2202/.local/bin/regina-engine-config --cflags --libs`  -o '$@'

% : %.cpp
	c++ -O3 '$<' `/home/562/ah2202/.local/bin/regina-engine-config --cflags --libs`  -o '$@'
