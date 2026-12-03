#include "head.h"

noeud* alea_noeud(int n)
//random knot in a noeud structure obtained by drawing uniformingly after 
//each corner, among the unvisited columns and rows, where the drawing of 
//the current vertical/horizontal strand will stop. Size of the grid is n
{	
	noeud* m = NULL;	
	int *abs ;
        int *ordo ;
	pair* l = NULL;
	int i,tx,ty;
	pair c;

	tx = n;
	ty = n;
	abs = malloc((n+2)*sizeof(int));
	ordo = malloc((n+2)*sizeof(int));
	l = malloc(2*n*sizeof(pair));
	for(i=0; i<=n; i++)
	{
		abs[i] = i;
		ordo[i] = i;
	}	
	c.x = 0;
	c.y = ordo[rand() % ty];
	l[0] = c;
	suppr(ordo, c.y, &ty);
	suppr(abs, c.x, &tx);
	for(i=0; i<n-1; i++)
	{
		c.y = ordo[rand() % ty];
		l[2*i+1] = c;
		suppr(ordo, c.y, &ty);
		c.x = abs[rand() % tx];
		suppr(abs, c.x, &tx);
		l[2*i+2] = c;
	}
	l[2*n-1].x = c.x;
	l[2*n-1].y = l[0].y;
	free(abs);
	free(ordo);
	m = malloc(sizeof(noeud));
	m->list = l;
	m->size = n;
	return m;
}

noeud* permut( noeud* m, cross c)
//if c.b permut the strands at rows (columns if c.b == 0) c.a and c.b if possible
{
	int i,px,py;

	px = -1;
	py = -1;	
	if (c.y == 0 && c.x < m->size-1 )
	{
		c.y = c.x +1;
	}
	else if (c.x >0)
	{
		c.y = c.x -1;
	}
	else 
	{
		c.y = c.x +1;
	}
	if (c.b == 0)
	{
		for (i=0; i<2*m->size; i++)
		{	
			if (px == -1 && m->list[i].x == c.x)
			{
				px = i;
			}
			if (py == -1 && m->list[i].x == c.y)
			{
				py = i;
			}
			if (px != -1 && py != -1)
			{	
				break;
			}
		}
		if (pair4_disjoint_nested_leq(m->list[px],m->list[px+1],m->list[py],m->list[py+1],c.b))
		{
			m->list[px].x = c.y;
			m->list[px+1].x = c.y;
			m->list[py].x = c.x;
			m->list[py+1].x = c.x;
		}
	}	
	else
	{
		for (i=1; i<2*m->size; i++)
		{	
			if (px == -1 && m->list[i].y == c.x)
			{
				px = i;
			}
			if (py == -1 && m->list[i].y == c.y)
			{
				py = i;
			}
			if (px != -1 && py != -1)
			{	
				break;
			}
		}
		if (pair4_disjoint_nested_leq(m->list[px],m->list[mod(px+1,2*m->size)],m->list[py],m->list[mod(py+1,2*m->size)],c.b))
		{
			m->list[px].y = c.y;
			m->list[mod(px+1,2*m->size)].y = c.y;
			m->list[py].y = c.x;
			m->list[mod(py+1,2*m->size)].y = c.x;
		}
	}	
	return m;
}

noeud* nulean( int n)
//trivial knot in structure noeud obtained by shuffling an initial triangle 4n^2 times
{
	noeud* m = NULL;	
	pair* l = NULL;
	int i;
	pair c;
	int a,b,o,d,r;

	m = malloc(sizeof(noeud));
	l = malloc(2*n*sizeof(pair));
	c.x = 0;
	c.y = n-1;
	l[0] = c;
	for(i=0; i<n-1; i++)//generates a triangle
	{
		c.x = i;
		c.y = i;
		l[2*i+1] = c;
		c.x++;
		l[2*(i+1)] = c;
	}	
	c.y = n-1;
	l[2*n -1] =c;
	m->list = l;
	m->size = n; 
	i = 4*n*n;
	while( i >= 0 )
	{
		r = rand();
		o = r % 3;
		r = r >> 1;
		d = r % 2;
		if (o == 0)
		{
			r = rand();
			a = r % 2;
			if ( a == 0)
			{
				m = rotac_n(m,mk_pair(0,d));
			}
			else
			{
				m = rotac_n(m,mk_pair(n-1,d));
			}
		}
		else if (o == 1) 
		{
			a = rand() % (n-1);
			b = rand() % 2;
			m = permut(m,mk_cross(a,b,d));
		}
		else 
		{
			a = rand() % (n-1);
			b = rand() % (n-1);
			m = permut(m,mk_cross(a,b,d));
		}
		i--;
	}
	return m;
}

noeud* nulean_m( int n, int mul)
//trivial knot in structure noeud obtained by shuffling an initial triangle 4n^2 times
{
	noeud* m = NULL;	
	pair* l = NULL;
	long long int i;
	pair c;
	int a,b,o,d,r;

	m = malloc(sizeof(noeud));
	l = malloc(2*n*sizeof(pair));
	c.x = 0;
	c.y = n-1;
	l[0] = c;
	for(i=0; i<n-1; i++)//generates a triangle
	{
		c.x = i;
		c.y = i;
		l[2*i+1] = c;
		c.x++;
		l[2*(i+1)] = c;
	}	
	c.y = n-1;
	l[2*n -1] =c;
	m->list = l;
	m->size = n; 
	i = 4*(long long int) n*(long long int) n*mul;//type %lld to handle big gen
	while( i >= 0 )
	{
		r = rand();
		o = r % 3;
		r = r >> 1;
		d = r % 2;
		if (o == 0)
		{
			r = rand();
			a = r % 2;
			if ( a == 0)
			{
				m = rotac_n(m,mk_pair(0,d));
			}
			else
			{
				m = rotac_n(m,mk_pair(n-1,d));
			}
		}
		else if (o == 1) 
		{
			a = rand() % (n-1);
			b = rand() % 2;
			m = permut(m,mk_cross(a,b,d));
		}
		else 
		{
			a = rand() % (n-1);
			b = rand() % (n-1);
			m = permut(m,mk_cross(a,b,d));
		}
		i--;
	}
	return m;
}

void suppr(int* l, int a, int *t)
//replaces a in the int table l by the element at index t, and decreases t
{
	int i;

	for(i=0; i<*t; i++)
	{
		if (l[i] == a)
			l[i] = l[*t-1];
	}
	*t = *t - 1;
}

