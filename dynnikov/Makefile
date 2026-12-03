cflags = -Wall -Wextra $(shell sdl-config --cflags --libs) #-g

dyn : dynnikov clean

samp : sample clean

dynnikov : base.o gen.o affichage.o noeud.o knot.o deplacement.o simplification.c dynnikov.o
	gcc -o $@  $^  $(cflags)

sample : base.o gen.o affichage.o noeud.o knot.o deplacement.o simplification.c sample.o
	gcc -o $@  $^  $(cflags)

%.o : %.c
	gcc -c -o $@ $< $(cflags)

clean :
	rm -fr *.o
