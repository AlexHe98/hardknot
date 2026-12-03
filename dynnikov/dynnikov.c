#include "head.h"

int main(int argc, char *argv[])
//Attempt to simplify a knot given in a file as a list of corners as a seqence of (a,b);
//Format ./dynnikov <file> <options>
//Options : 
// -s shows the initial diagram
// -g shows the diagram during the untangling process
// -n <int> runs a version of the simplification with <int> multiplier (incompatible with -g)
// -c prints additional informations, mainly for debugging purpose
// -o output corner list if failed
{
	FILE* file;
	int a,b,i;
	int size = 0;
	noeud* m;
	inter* t;
	m = malloc(sizeof(noeud));
	int opt_visual=0;
	int opt_check=0;
	int opt_start=0;
	int opt_mul=0;
	int opt_output=0;
	
	//Opening input file
	if (argc <= 1)
	{
		printf("No input file");
		return 0;
	}
	file = fopen(argv[1],"r");
	if (file == NULL && errno != EINTR)
	{
		printf("File cannot be open\n");
		printf("%s \n",strerror(errno));
		return (-1);
	}
	else if (file == NULL && errno==EINTR)
	{
		printf("Error while opening, try again\n");
		return (-1);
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
			if (strcmp(argv[i],"-c")==0)
			{
				opt_check = 1;
			}
			if (strcmp(argv[i],"-s")==0)
			{
				opt_start = 1;
			}
			if (strcmp(argv[i],"-n")==0)
			{
				opt_mul = atoi(argv[i+1]);
			}
			if (strcmp(argv[i],"-o")==0)
			{
				opt_output = 1;
			}
		}
	}

	//reading the size of the knot	
    	while (fscanf(file, "(%d,%d);",&a,&b) == 2)
	{
		size++;
	}
	if (opt_check == 1)
	{
		printf("Size of the grid of input knot: %d\n", size/2);
	}
	rewind(file);
	m->list = malloc(sizeof(pair)*size);
	m->size = size/2;
	size = 0; 
	
	//Defining the knot
    	while (fscanf(file, "(%d,%d);",&a,&b) == 2)
	{
		m->list[size] = mk_pair(a,b);
		size++;
	}
	t = corners_to_inter(*m);

	//Simplification attempt
	srand(time(NULL));//for proper randomness
	if (opt_check == 1)
	{
		show_noeud(*m);
		montre_i(*t);
	}
	if (opt_visual == 1)
	{
		t = aff_unknot_i(t);
	}
	else
	{
		if (opt_start == 1)
		{
			affiche_i(*t, 0);
		}
		if (opt_mul == 0)
		{
			t = runknot_i(t);
		}
		else
		{
			t = runknot_i_m(t,opt_mul);
		}
		if (t->size>2)
		{
			affiche_i(*t, 0);
			if (opt_output==1)
			{	
				show_noeud(*inter_to_noeud(*t));
				printf("\n");
			}
		}
	}

	//Clean-up
	fclose(file);
	free_inter(t);
	free_noeud(m);
	return 0;
}
