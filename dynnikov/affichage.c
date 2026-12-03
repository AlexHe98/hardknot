#include "head.h"

void pause()
//pauses SDL printing
{
	int boo = 1;
	SDL_Event event;

	while (boo)
	{
		SDL_WaitEvent(&event);
		switch(event.type)
		{
			case SDL_QUIT:
				boo = 0;
		}
	}
}

void print_int( int a)
//prints int a
{
	printf("%d\n", a);
}

void print_list( int* l, int n)
//prints the n first values of the int table l
{
	int i;

	printf("\n[");
	for(i =0; i<n; i++)
	{
		printf("%d, ", l[i]);
	}	
	printf("]\n");
}

void show_noeud (noeud m)
//prints the list of cooridnates of corners of m
{
	int i;

	printf("\n[");
	for(i=0;i<2*m.size; i++)
	{
		printf("(%d,%d); ",m.list[i].x, m.list[i].y);
	}
	printf("]\n");
}

void show_list (pair* l, int n)
//prints the pairs of l, table of pair of size n
{
	int i;

	printf("\n[");
	for(i=0;i<n; i++)
	{
		printf("(%d,%d); ",l[i].x, l[i].y);
	}
	printf("]\n");
}

void montre_k (knot k)
{
	int i;

	printf("\n[");
	for(i=0;i<k.len; i++)
	{
		if (k.list[i].b == 0)
			printf("(%d,%d); ",k.list[i].x, k.list[i].y);
		else
			printf("{{%d,%d}}; ",k.list[i].x, k.list[i].y);
	}
	printf("]\n");
}

void montre_i (inter t)
{
	printf("Table of extreme columns for each line:");
	show_list(t.ili, t.size);
	printf("Table of extreme lines for each column:");
	show_list(t.ico, t.size);
}

void affiche_k (knot k, int grid)
{
	SDL_Surface *screen = NULL;
	SDL_Rect pos;
	int i,t,c,a;
	pair deb,fin;
	
	t = k.size;
	SDL_Init(SDL_INIT_VIDEO);
	screen = SDL_SetVideoMode(t*30+1,t*30+1,32, SDL_HWSURFACE | SDL_RESIZABLE);
	Uint32 white = SDL_MapRGB(screen->format, 255, 255, 255);
	Uint32 couleur = SDL_MapRGB(screen->format, 50, 50, 205);
	
	if (grid ==1)
	{
	/* Draw the grid */
		for (i=0; i<=t; i++)
		{

			/* Column i */
			pos.x = 30 * i;
			pos.y = 0;
			pos.w = 1;
				pos.h = t * 30;
			SDL_FillRect(screen, &pos, white);

			/* Line i */
			pos.x = 0;
			pos.y = 30 * i;
			pos.w = t * 30;
			pos.h = 1;
			SDL_FillRect(screen, &pos, white);
		}
	}

	a = 0;
	c = 0;
	deb.x = k.list[0].x;
	deb.y = k.list[0].y;
	for (i = 1; i < k.len; i++)
	{
		fin.x = k.list[i].x;
		fin.y = k.list[i].y;
		if (c == 0)
		{
			if (k.list[i].b == 0 && a == 0)
			{
				c = 1;
			        pos.y = deb.x*30+12;
			        pos.x = min(deb.y,fin.y)*30+12;
				pos.w = abs_diff(fin.y,deb.y)*30+6;
				pos.h = 6;
				SDL_FillRect(screen, &pos ,couleur); 
			}
			else if (k.list[i].b ==0 && a == 1)
			{
				a = 0;
				c = 1;
			        pos.y = deb.x*30+12;
				if (deb.y < fin.y)
				{
			        	pos.x = deb.y*30+20;
				}
				else
				{
					pos.x = fin.y*30+12;
				}
				pos.w = abs_diff(fin.y,deb.y)*30-2;
				pos.h = 6;
				SDL_FillRect(screen, &pos ,couleur); 
			}
			else if (k.list[i].b ==1 && a == 0)
			{
				a = 1;
			        pos.y = deb.x*30+12;
				if (deb.y < fin.y)
				{
			        	pos.x = deb.y*30+12;
				}
				else
				{
					pos.x = fin.y*30+20;
				}
				pos.w = abs_diff(fin.y,deb.y)*30-2;
				pos.h = 6;
				SDL_FillRect(screen, &pos ,couleur); 
			}
			else
			{
			        pos.y = deb.x*30+12;
			        pos.x = min(deb.y,fin.y)*30+20;
				pos.w = abs_diff(fin.y,deb.y)*30-10;
				pos.h = 6;
				SDL_FillRect(screen, &pos ,couleur); 
			}
		}
		else
		{
			if (k.list[i].b == 1)
			{
				continue;
			}
			else
			{
				c = 0;
				a = 0;
			        pos.y = min(deb.x,fin.x)*30+15;
			        pos.x = deb.y*30+12;
				pos.w = 6;
				pos.h = abs_diff(fin.x,deb.x)*30;
				SDL_FillRect(screen, &pos ,couleur); 
			}
		}
		deb = fin;
	}
	fin.x = k.list[0].x;
	fin.y = k.list[0].y;
	pos.y = min(deb.x,fin.x)*30+15;
	pos.x = deb.y*30+12;
	pos.w = 6;
	pos.h = abs_diff(fin.x,deb.x)*30;
	SDL_FillRect(screen, &pos ,couleur); 
	SDL_WM_SetCaption("Knot displayed",NULL);

	SDL_Flip(screen);
	pause();
	SDL_Quit();
}

void affiche_n( noeud m, int grid )
{
	affiche_k (*noeud_to_knot(m), grid);
}

void affiche_i( inter t, int grid )
{
	affiche_k (*inter_to_knot(t), grid);
}

void maj(noeud m, SDL_Surface *screen, int grid)
{
	SDL_Rect pos;
	int i,t,c,a;
	pair deb,fin;
	knot k;
	Uint32 white = SDL_MapRGB(screen->format, 255, 255, 255);
	Uint32 couleur = SDL_MapRGB(screen->format, 50, 50, 205);
	
	k = *noeud_to_knot(m);
	t = k.size;

	if (grid == 1)
	{	
		/* Draw the grid */
		for (i=0; i<=t; i++)
		{

			/* Colonne i */
			pos.x = 30 * i;
			pos.y = 0;
			pos.w = 1;
			pos.h = t * 30;
			SDL_FillRect(screen, &pos, white);

			/* Ligne i */
			pos.x = 0;
			pos.y = 30 * i;
			pos.w = t * 30;
			pos.h = 1;
			SDL_FillRect(screen, &pos, white);
		}
	}

	a = 0;
	c = 0;
	deb.x = k.list[0].x;
	deb.y = k.list[0].y;
	for (i = 1; i < k.len; i++)
	{
		fin.x = k.list[i].x;
		fin.y = k.list[i].y;
		if (c == 0)
		{
			if (k.list[i].b == 0 && a == 0)
			{
				c = 1;
			        pos.y = deb.x*30+12;
			        pos.x = min(deb.y,fin.y)*30+12;
				pos.w = abs_diff(fin.y,deb.y)*30+6;
				pos.h = 6;
				SDL_FillRect(screen, &pos ,couleur); 
			}
			else if (k.list[i].b ==0 && a == 1)
			{
				a = 0;
				c = 1;
			        pos.y = deb.x*30+12;
				if (deb.y < fin.y)
				{
			        	pos.x = deb.y*30+20;
				}
				else
				{
					pos.x = fin.y*30+12;
				}
				pos.w = abs_diff(fin.y,deb.y)*30-2;
				pos.h = 6;
				SDL_FillRect(screen, &pos ,couleur); 
			}
			else if (k.list[i].b ==1 && a == 0)
			{
				a = 1;
			        pos.y = deb.x*30+12;
				if (deb.y < fin.y)
				{
			        	pos.x = deb.y*30+12;
				}
				else
				{
					pos.x = fin.y*30+20;
				}
				pos.w = abs_diff(fin.y,deb.y)*30-2;
				pos.h = 6;
				SDL_FillRect(screen, &pos ,couleur); 
			}
			else
			{
			        pos.y = deb.x*30+12;
			        pos.x = min(deb.y,fin.y)*30+20;
				pos.w = abs_diff(fin.y,deb.y)*30-10;
				pos.h = 6;
				SDL_FillRect(screen, &pos ,couleur); 
			}
		}
		else
		{
			if (k.list[i].b == 1)
			{
				continue;
			}
			else
			{
				c = 0;
				a = 0;
			        pos.y = min(deb.x,fin.x)*30+15;
			        pos.x = deb.y*30+12;
				pos.w = 6;
				pos.h = abs_diff(fin.x,deb.x)*30;
				SDL_FillRect(screen, &pos ,couleur); 
			}
		}
		deb = fin;
	}
	fin.x = k.list[0].x;
	fin.y = k.list[0].y;
	pos.y = min(deb.x,fin.x)*30+15;
	pos.x = deb.y*30+12;
	pos.w = 6;
	pos.h = abs_diff(fin.x,deb.x)*30;
	SDL_FillRect(screen, &pos ,couleur); 

	SDL_Flip(screen);
}
