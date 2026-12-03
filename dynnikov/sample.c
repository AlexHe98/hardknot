#include "head.h"

int main(int argc, char *argv[])
//Write the list of corners of a random trivial grid knot of the given size in the file Test/sample
//Format ./sample <int> <options>
//Options : 
// -g shows the final diagram
// -r generates a random knot instead of one necessarily trivial
// -p prints the knot as well
// -n <int> multiplies the random moves of the generation of trivial knots by <int>
{
	FILE* file = NULL;
	noeud* m;
	int i;
	int opt_visual=0;
	int opt_display=0;
	int opt_random=0;
	int opt_mul=0;
	int size=0;


	if (argc < 1)
	{
		printf("Not enough arguments given, what size should be generated?\n");
		return (-2);
	}
	file = fopen("Test/sample","w");	
	if (file == NULL)
	{
		puts("Erreur à l'ouverture");
		return -1;
	}

	//check options
	if (argc > 1)
	{
		for (i=1; i<argc; i++)
		{
			if (strcmp(argv[i],"-g")==0)
			{
				opt_visual = 1;
			}
			if (strcmp(argv[i],"-r")==0)
			{
				opt_random = 1;
			}
			if (strcmp(argv[i],"-p")==0)
			{
				opt_display = 1;
			}
			if (strcmp(argv[i],"-n")==0)
			{
				opt_mul = atoi(argv[i+1]);
			}
		}
	}

	size = atoi(argv[1]);
	if (opt_random ==1)
	{
		m = alea_noeud(size);
	}
	else if (opt_mul > 0)
	{
		m = nulean_m(size,opt_mul);
	}
	else
	{
		m = nulean(size);
	}
	
	if (opt_display==1)
	{
		show_noeud(*m);
	}
	if (opt_visual==1)
	{
		affiche_n(*m, 0);
	}

	for (i=0; i<2*m->size; i++)
	{	
		fprintf(file,"(%d,%d);",m->list[i].x,m->list[i].y);
	}

	//clean-up
	free_noeud(m);
	fclose(file);
	return 0;
}
