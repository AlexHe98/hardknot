#include "head.h"

int permut_n_s( noeud* m, cross c)
{
	int i,r,e;
	int* point;
	int k;
	
	if (c.x > c.y)
	{
		r = c.x;
		c.x = c.y;
		c.y = r;
	}	
	e = c.y - c.x;
	point = malloc((e+1)*sizeof(int));
	for(i=0; i<=e; i++)
	{
		point[i] = -1;
	}
	r = 0;
	if (c.b == 0)
	{
		for (i=0; i<2*m->size; i++)
		{	
			if (m->list[i].x >= c.x && m->list[i].x <= c.y && point[m->list[i].x-c.x] == -1)

			{
				point[m->list[i].x-c.x] = i;
				r++;
			}
			if (r==e+1)
			{	
				break;
			}
		}
		r = 1;
		for (i=1; i<=e; i++)
		{

			if (NOT(pair4_disjoint_nested(m->list[point[0]],m->list[point[0]+1],m->list[point[i]],m->list[point[i]+1],c.b)))
			{
				r = 0;
				break;
			}
		}
		for (i=0; i<e; i++)
		{
			if (NOT(pair4_disjoint_nested(m->list[point[e]],m->list[point[e]+1],m->list[point[i]],m->list[point[i]+1],c.b)))
			{
				r = 0;
				break;
			}
		}
		if (r == 1)
		{
			m->list[point[0]].x = c.y;
			m->list[point[0]+1].x = c.y;
			m->list[point[e]].x = c.x;
			m->list[point[e]+1].x = c.x;
			k = -1;
		}
		else
		{
			k = -2;
		}
	}	
	else
	{
		for (i=1; i<2*m->size; i++)
		{	
			if (m->list[i].y >= c.x && m->list[i].y <= c.y && point[m->list[i].y-c.x] == -1)
			{
				point[m->list[i].y-c.x] = i;
				r++;
			}
			if (r==e+1)
			{	
				break;
			}
		}
		r = 1;
		for (i=1; i<=e; i++)
		{
			if (NOT(pair4_disjoint_nested(m->list[point[0]],m->list[mod(point[0]+1,2*m->size)],m->list[point[i]],m->list[mod(point[i]+1,2*m->size)],c.b)))
			{
				r = 0;
				break;
			}
		}
		for (i=0; i<e; i++)
		{	
			if (NOT(pair4_disjoint_nested(m->list[point[e]],m->list[mod(point[e]+1,2*m->size)],m->list[point[i]],m->list[mod(point[i]+1,2*m->size)],c.b)))
			{
				r = 0;
				break;
			}
		}
		if (r == 1)
		{
			m->list[point[0]].y = c.y;
			m->list[mod(point[0]+1,2*m->size)].y = c.y;
			m->list[point[e]].y = c.x;
			m->list[mod(point[e]+1,2*m->size)].y = c.x;
			k = -1;
		}
		else
		{
			k = -2;
		}
	}	
	free(point);
	return k;
}

int rotac_n_s(noeud* m, pair c)
{
	int d,i;
	int k;

	d = c.x;
	if (d != 0 && d != m->size-1)
	{
		k = -2;
		return k;
	}	
	if (c.y == 0)
	{
		if (d == 0)
		{
			for (i=0; i<2*m->size; i++)
			{
				if (0 <= m->list[i].x-1)
				{
					m->list[i].x = m->list[i].x-1;
				}
				else
				{
					m->list[i].x = m->size-1;
				}
			}
		}
		else
		{
			for (i=0; i<2*m->size; i++)
			{
				if (m->list[i].x+1 < m->size)
				{
					m->list[i].x = m->list[i].x+1;
				}
				else
				{
					m->list[i].x = 0;
				}
			}
		}
	}	
	else
	{
		if (d == 0)
		{
			for (i=0; i<2*m->size; i++)
			{
				if (0 <= m->list[i].y-1)
				{
					m->list[i].y = m->list[i].y-1;
				}
				else
				{
					m->list[i].y = m->size-1;
				}
			}
		}
		else
		{
			for (i=0; i<2*m->size; i++)
			{
				if (m->list[i].y+1 < m->size)
				{
					m->list[i].y = m->list[i].y+1;
				}
				else
				{
					m->list[i].y = 0;
				}
			}
		}
	}
	k = -1;
	return k;
}	

int desta_n_s(noeud* m, pair c)
{
	int a,b,r;
	int i,l,k;
	int pa, pb;
	int* pointx;
	int* pointy;
	
	pointx = malloc((m->size)*sizeof(int));
	pointy = malloc((m->size)*sizeof(int));
	for (i=0; i<m->size; i++) 
	{
		pointx[i] = -1;
		pointy[i] = -1;
	}
	r = 1;
	if (c.y == 0)
	{
		for (i=0; i<2*m->size; i++)
		{	
			if (pointx[m->list[i].x] == -1)
			{
				pointx[m->list[i].x] = i;
			}
		}
		if (m->list[mod(pointx[c.x]-1,2*m->size)].x < m->list[mod(pointx[c.x]+2,2*m->size)].x)
		{
			pa = mod(pointx[c.x]-1,2*m->size);
			pb = mod(pointx[c.x]+2,2*m->size);
			
		}
		else 
		{	
			pb = mod(pointx[c.x]-1,2*m->size);
			pa = mod(pointx[c.x]+2,2*m->size);
		}
		a = m->list[pa].x;
		b = m->list[pb].x;
		if (a < c.x)
		{
			for (i=a+1; i<c.x; i++)
			{
				if (NOT(pair4_disjoint_nested(m->list[pointx[c.x]],m->list[pointx[c.x]+1],m->list[pointx[i]],m->list[pointx[i]+1],0)))
				{
					r = 0;
					break;
				}
			}
		}
		else
		{
			for (i=c.x+1; i<a; i++)
			{
				if (NOT(pair4_disjoint_nested(m->list[pointx[c.x]],m->list[pointx[c.x]+1],m->list[pointx[i]],m->list[pointx[i]+1],0)))
				{
					r = 0;
					break;
				}
			}
		}
		if ( r == 1)
		{
			l = m->list[pa].y;
			m->list[pa].y = m->list[pb].y;
			m->size = m->size -1;
			for (i=pointx[c.x]; i<(2*m->size); i++)
			{	
					m->list[i] = m->list[i+2];
			}
			for (i=0; i<2*m->size; i++)
			{	
				if (m->list[i].x >= c.x)
				{	
					m->list[i].x--;
				}		
				if (m->list[i].y >= l)
				{
					m->list[i].y--;
				}
			}
			k = -1;
		}
		else
		{
			r = 1;
			if (b < c.x)
			{
				for (i=b+1; i<c.x; i++)
				{
					if (NOT(pair4_disjoint_nested(m->list[pointx[c.x]],m->list[pointx[c.x]+1],m->list[pointx[i]],m->list[pointx[i]+1],0)))
					{
						r = 0;
						k = -2;
						break;
					}
				}
			}
			else
			{
				for (i=(c.x)+1; i<b; i++)
				{
					if (NOT(pair4_disjoint_nested(m->list[pointx[c.x]],m->list[pointx[c.x]+1],m->list[pointx[i]],m->list[pointx[i]+1],0)))
					{
						k = -2;
						r = 0;
						break;
					}
				}
			}
			if ( r == 1)
			{
				l = m->list[pb].y;
				m->list[pb].y = m->list[pa].y;
				m->size = m->size -1;
				for (i=pointx[c.x]; i<(2*m->size); i++)
				{	
						m->list[i] = m->list[i+2];
				}
				for (i=0; i<2*m->size; i++)
				{	
					if (m->list[i].x >= c.x)
					{	
						m->list[i].x--;
					}		
					if (m->list[i].y >= l)
					{
						m->list[i].y--;
					}
				}
				k = -1;
			}

		}
	}	
	else
	{
		for (i=0; i<2*m->size; i++)
		{	
			if (i != 0 && pointy[m->list[i].y] == -1)
			{
				pointy[m->list[i].y] = i;
			}
		}
		if (m->list[mod(pointy[c.x]-1,2*m->size)].y < m->list[mod(pointy[c.x]+2,2*m->size)].y)
		{
			pa = mod(pointy[c.x]-1,2*m->size);
			pb = mod(pointy[c.x]+2,2*m->size);
			
		}
		else 
		{	
			pb = mod(pointy[c.x]-1,2*m->size);
			pa = mod(pointy[c.x]+2,2*m->size);
		}
		a = m->list[pa].y;
		b = m->list[pb].y;
		if (a < c.x)
		{
			for (i=a+1; i<c.x; i++)
			{
				if (NOT(pair4_disjoint_nested(m->list[pointy[c.x]],m->list[mod(pointy[c.x]+1,2*m->size)],m->list[pointy[i]],m->list[mod(pointy[i]+1,2*m->size)],1)))
				{
					r = 0;
					break;
				}
			}
		}
		else
		{
			for (i=c.x+1; i<a; i++)
			{
				if (NOT(pair4_disjoint_nested(m->list[pointy[c.x]],m->list[mod(pointy[c.x]+1,2*m->size)],m->list[pointy[i]],m->list[mod(pointy[i]+1,2*m->size)],1)))
				{
					r = 0;
					break;
				}
			}
		}
		if ( r == 1)
		{
			l = m->list[pa].x;
			m->list[pa].x = m->list[pb].x;
			m->size = m->size -1;
			if (pointy[c.x] == 2*m->size+1)
			{
				m->list[0] = m->list[2*m->size];
			}
			else
			{
				for (i=pointy[c.x]; i<(2*m->size); i++)
				{	
					m->list[i] = m->list[i+2];
				}
			}
			for (i=0; i<2*m->size; i++)
			{	
				if (m->list[i].y >= c.x)
				{	
					m->list[i].y--;
				}		
				if (m->list[i].x >= l)
				{
					m->list[i].x--;
				}
			}
			k = -1;
		}
		else
		{
			r = 1;
			if (b < c.x)
			{
				for (i=b+1; i<c.x; i++)
				{
					if (NOT(pair4_disjoint_nested(m->list[pointy[c.x]],m->list[mod(pointy[c.x]+1,2*m->size)],m->list[pointy[i]],m->list[mod(pointy[i]+1,2*m->size)],1)))
					{
						r = 0;
						k = -2;
						break;
					}
				}
			}
			else
			{
				for (i=(c.x)+1; i<b; i++)
				{
					if (NOT(pair4_disjoint_nested(m->list[pointy[c.x]],m->list[mod(pointy[c.x]+1,2*m->size)],m->list[pointy[i]],m->list[mod(pointy[i]+1,2*m->size)],1)))
					{
						r = 0;
						k = -2;
						break;
					}
				}
			}
			if ( r == 1)
			{
				l = m->list[pb].x;
				m->list[pb].x = m->list[pa].x;
				m->size = m->size -1;
				if (pointy[c.x] == 2*m->size+1)
				{
					m->list[0] = m->list[2*m->size];
				}
				else
				{
					for (i=pointy[c.x]; i<(2*m->size); i++)
					{	
						m->list[i] = m->list[i+2];
					}
				}
				for (i=0; i<2*m->size; i++)
				{	
					if (m->list[i].y >= c.x)
					{	
						m->list[i].y--;
					}		
					if (m->list[i].x >= l)
					{
						m->list[i].x--;
					}
				}
				k = -1;

			}
		}
	}	
	free(pointx);
	free(pointy);
	return k;
}

noeud* runknot_n( noeud* m)
{
	int boo;
	int a,b,o,d,r,k;
	int c = 0;
	Uint32 temps;

	boo = m->size*m->size;
	temps = SDL_GetTicks();
	while (boo >= 0 && m->size > 2)
	{
		r = rand();
		o = r % 6;
		r = r >> 1;
		d = r % 2;
		if (o == 0 || o == 2)
		{
			r = rand();
			a = r % 2;
			if ( a == 0)
			{
				k = rotac_n_s(m,mk_pair(0,d));
			}
			else
			{
				k = rotac_n_s(m,mk_pair(m->size-1,d));
			}
			if (k == -1)
			{
				c++;
			}
		}
		else if (o == 1) 
		{
			a = rand() % (m->size);
			b = rand() % (m->size);
			k = permut_n_s(m,mk_cross(a,b,d));
			if (k == -1)
			{
				c++;
			}
		}
		else
		{
			a = rand() % (m->size);
			k = desta_n_s(m,mk_pair(a,d));
			if (k == -1)
			{
				boo = boo + m->size;
				c++;
			}
		}	
		boo--;
	}
	printf("%u %u \n",temps, SDL_GetTicks());
	temps = SDL_GetTicks() - temps;
	printf("Simplified using %d operations, there are %d remainings, in %u ms\n",c,boo, temps);
	return m;
}

noeud* aff_unknot_n( noeud* m)
{
	int boo;
	int a,b,o,d,r,k;
	int c = 0;
	int n;
	Uint32 temps;
	SDL_Surface *screen = NULL;
	Uint32 noir;
	SDL_Rect pos;
	int s,stop;
	SDL_Event event;

	n = m->size;
	SDL_Init(SDL_INIT_VIDEO);
	boo = m->size*m->size;
	temps = SDL_GetTicks();
	screen = SDL_SetVideoMode(n*30+1,n*30+1,32, SDL_HWSURFACE | SDL_RESIZABLE);
	noir= SDL_MapRGB(screen->format, 0, 0, 0);
	pos.x = 0;
	pos.y = 0;
	pos.w = n*30+1;
	pos.h = pos.w;
	SDL_FillRect(screen, &pos, noir);		
	maj(*m, screen, 0);
	stop = 1;
	puts("Pressing any key should pause the display, closing the window should work.");
	while (boo >= 0 && m->size > 2)
	{
		r = rand();
		o = r % 6;
		r = r >> 1;
		d = r % 2;
		if (o == 0 || o == 2)
		{
			r = rand();
			a = r % 2;
			if ( a == 0)
			{
				k = rotac_n_s(m,mk_pair(0,d));
			}
			else
			{
				k = rotac_n_s(m,mk_pair(m->size-1,d));
			}
			if (k == -1)
			{
				c++;
			}
		}
		else if (o == 1) 
		{
			a = rand() % (m->size);
			b = rand() % (m->size);
			k = permut_n_s(m,mk_cross(a,b,d));
			if (k == -1)
			{
				c++;
			}
		}
		else
		{
			a = rand() % (m->size);
			k = desta_n_s(m,mk_pair(a,d));
			if (k == -1)
			{
				boo = boo + m->size;
				c++;
			}
		}
		if (k == -1)
		{	
			if (SDL_GetTicks() -temps < 200)
			{
				SDL_Delay(200 - (SDL_GetTicks() -temps));
			}
			SDL_FillRect(screen, &pos, noir);
			maj(*m, screen, 0);
			temps = SDL_GetTicks();
		}
		SDL_PollEvent(&event);
		switch(event.type)
		{
			case SDL_KEYDOWN:
				SDL_PollEvent(&event);
				s = 1;
				while (s == 1)
				{
					SDL_WaitEvent(&event);
					switch(event.type)
					{
						case SDL_KEYUP:
							s = 0;
							break;
						
						case SDL_QUIT:
							s = 0;
							stop = 0;
							boo = 0;
							break;
					}
				}
				break; 

			case SDL_QUIT:
				boo = 0;
				stop = 0;
				break;
		}
		boo--;
	}
	if (m->size == 2)
	{
		printf("knot simplified using %d operations with %d remaining\n",c,boo);
		pause();
	}
	else if (stop == 1)
	{
		printf("This knot seems to be non trivial.\n");
		pause();
	}
	else 
	{
		puts("Program interrupted");
	}
	return m;
}

int permut_i_s( inter* t, cross c)
{
	int i,r;
	pair a; 
	int k;
	
	if (c.x > c.y)
	{
		r = c.x;
		c.x = c.y;
		c.y = r;
	}	
	if (c.b == 0)
	{
		r = 1;
		for (i=c.x+1; i<=c.y; i++)
		{

			if (NOT(pair2_disjoint_nested(t->ili[c.x],t->ili[i])))
			{
				r = 0;
				break;
			}
		}
		for (i=c.x; i<c.y; i++)
		{
			if (NOT(pair2_disjoint_nested(t->ili[c.y],t->ili[i])))
			{
				r = 0;
				break;
			}
		}
		if (r == 1)
		{
			if (t->ico[t->ili[c.x].x].x == c.x)
			{
				t->ico[t->ili[c.x].x].x = c.y; 
			}
			else
			{
				t->ico[t->ili[c.x].x].y = c.y; 
			}
			t->ico[t->ili[c.x].x] = *rev_pair(&(t->ico[t->ili[c.x].x]));
			if (t->ico[t->ili[c.x].y].x == c.x)
			{
				t->ico[t->ili[c.x].y].x = c.y; 
			}
			else
			{
				t->ico[t->ili[c.x].y].y = c.y; 
			}
			t->ico[t->ili[c.x].y] = *rev_pair(&(t->ico[t->ili[c.x].y]));
			if (t->ico[t->ili[c.y].x].x == c.y)
			{
				t->ico[t->ili[c.y].x].x = c.x; 
			}
			else
			{
				t->ico[t->ili[c.y].x].y = c.x; 
			}
			t->ico[t->ili[c.y].x] = *rev_pair(&(t->ico[t->ili[c.y].x]));
			if (t->ico[t->ili[c.y].y].x == c.y)
			{
				t->ico[t->ili[c.y].y].x = c.x; 
			}
			else
			{
				t->ico[t->ili[c.y].y].y = c.x; 
			}
			t->ico[t->ili[c.y].y] = *rev_pair(&(t->ico[t->ili[c.y].y]));
			a = t->ili[c.x];
			t->ili[c.x] = t->ili[c.y];
			t->ili[c.y] = a;
			k = -1;
		}
		else
		{
			k = -2;
		}
	}	
	else
	{
		r = 1;
		for (i=c.x+1; i<=c.y; i++)
		{

			if (NOT(pair2_disjoint_nested(t->ico[c.x],t->ico[i])))
			{
				r = 0;
				break;
			}
		}
		for (i=c.x; i<c.y; i++)
		{
			if (NOT(pair2_disjoint_nested(t->ico[c.y],t->ico[i])))
			{
				r = 0;
				break;
			}
		}
		if (r == 1)
		{
			if (t->ili[t->ico[c.x].x].x == c.x)
			{
				t->ili[t->ico[c.x].x].x = c.y; 
			}
			else
			{
				t->ili[t->ico[c.x].x].y = c.y; 
			}
			t->ili[t->ico[c.x].x] = *rev_pair(&(t->ili[t->ico[c.x].x]));
			if (t->ili[t->ico[c.x].y].x == c.x)
			{
				t->ili[t->ico[c.x].y].x = c.y; 
			}
			else
			{
				t->ili[t->ico[c.x].y].y = c.y; 
			}
			t->ili[t->ico[c.x].y] = *rev_pair(&(t->ili[t->ico[c.x].y]));
			if (t->ili[t->ico[c.y].x].x == c.y)
			{
				t->ili[t->ico[c.y].x].x = c.x; 
			}
			else
			{
				t->ili[t->ico[c.y].x].y = c.x; 
			}
			t->ili[t->ico[c.y].x] = *rev_pair(&(t->ili[t->ico[c.y].x]));
			if (t->ili[t->ico[c.y].y].x == c.y)
			{
				t->ili[t->ico[c.y].y].x = c.x; 
			}
			else
			{
				t->ili[t->ico[c.y].y].y = c.x; 
			}
			t->ili[t->ico[c.y].y] = *rev_pair(&(t->ili[t->ico[c.y].y]));
			a = t->ico[c.x];
			t->ico[c.x] = t->ico[c.y];
			t->ico[c.y] = a;
			k = -1;
		}
		else
		{
			k = -2;
		}
	}	
	return k;
}

int rotac_i_s(inter* t, pair c)
{
	int d,i;
	pair a;

	d = c.x;
	if (d != 0 && d != t->size-1)
	{
		return -2;
	}	
	if (c.y == 0)
	{
		a = t->ili[d];
		if (d == 0)
		{
			for (i=0; i<t->size; i++)
			{
				if (i<(t->size-1))
				{
					t->ili[i] = t->ili[i+1];
				}
				if (t->ico[i].x > 0)
				{
					t->ico[i].x = t->ico[i].x-1;
					t->ico[i].y = t->ico[i].y-1;
				}
				else
				{
					t->ico[i].x = t->ico[i].y-1;
					t->ico[i].y = t->size-1;
				}
			}	
			t->ili[t->size-1] = a;
		}
		else
		{
			for (i=t->size-1; i>=0; i--)
			{
				if (i>0)
				{
					t->ili[i] = t->ili[i-1];
				}
				if (t->ico[i].y < t->size-1)
				{
					t->ico[i].x = t->ico[i].x+1;
					t->ico[i].y = t->ico[i].y+1;
				}
				else
				{
					t->ico[i].y = t->ico[i].x+1;
					t->ico[i].x = 0;
				}
			}
			t->ili[0] = a;
		}
	}	
	else
	{
		a = t->ico[d];
		if (d == 0)
		{
			for (i=0; i<t->size; i++)
			{
				if (i<(t->size-1))
				{
					t->ico[i] = t->ico[i+1];
				}
				if (t->ili[i].x > 0)
				{
					t->ili[i].x = t->ili[i].x-1;
					t->ili[i].y = t->ili[i].y-1;
				}
				else
				{
					t->ili[i].x = t->ili[i].y-1;
					t->ili[i].y = t->size-1;
				}
			}
			t->ico[t->size-1] = a;
		}
		else
		{
			for (i=t->size-1; i>=0; i--)
			{	
				if (i>0)
				{
					t->ico[i] = t->ico[i-1];
				}
				if (t->ili[i].y < t->size-1)
				{
					t->ili[i].x = t->ili[i].x+1;
					t->ili[i].y = t->ili[i].y+1;
				}
				else
				{
					t->ili[i].y = t->ili[i].x+1;
					t->ili[i].x = 0;
				}
			}
			t->ico[0] = a;
		}
	}
	return -1;
}	

int desta_i_s(inter* t, pair c)
{
	int a,b,d,r;
	int i,l,k;

	if (c.y == 0)
	{	
		a = t->ili[c.x].x;
		if (t->ico[a].x == c.x)
		{
			a = t->ico[a].y;
		}
		else
		{
			a = t->ico[a].x;
		}
		b = t->ili[c.x].y;
		if (t->ico[b].x == c.x)
		{
			b = t->ico[b].y;
		}
		else
		{
			b = t->ico[b].x;
		}
		d =0;
		if (b < a)
		{
			d = a;
		        a = b;
			b = d;	
			d = 1;
		}
		r =1;
		if (a < c.x)
		{
			for (i=a+1; i<c.x; i++)
			{
				if (NOT(pair2_disjoint_nested(t->ili[c.x],t->ili[i])))
				{
					r = 0;
					break;
				}
			}
		}
		else
		{
			for (i=c.x+1; i<a; i++)
			{
				if (NOT(pair2_disjoint_nested(t->ili[c.x],t->ili[i])))
				{
					r = 0;
					break;
				}
			}
		}
		if ( r == 1)
		{
			k = -1;
			if (d==0)
			{
				l = t->ili[c.x].x;
				if (t->ili[a].x == t->ili[c.x].x)
				{
					t->ili[a].x = t->ili[c.x].y;
				}
				else 
				{
					t->ili[a].y = t->ili[c.x].y;
				}
				t->ili[a] = *rev_pair(&(t->ili[a]));
				if (t->ico[t->ili[c.x].y].x == c.x)
				{
					t->ico[t->ili[c.x].y].x = a; 
				}
				else 
				{
					t->ico[t->ili[c.x].y].y = a;
				}
				t->ico[t->ili[c.x].y] = *rev_pair(&(t->ico[t->ili[c.x].y]));
			}
			else
			{
				l = t->ili[c.x].y;
				if (t->ili[a].x == t->ili[c.x].y)
				{
					t->ili[a].x = t->ili[c.x].x;
				}
				else 
				{
					t->ili[a].y = t->ili[c.x].x;
				}
				t->ili[a] = *rev_pair(&(t->ili[a]));
				if (t->ico[t->ili[c.x].x].x == c.x)
				{
					t->ico[t->ili[c.x].x].x = a; 
				}
				else 
				{
					t->ico[t->ili[c.x].x].y = a;
				}
				t->ico[t->ili[c.x].x] = *rev_pair(&(t->ico[t->ili[c.x].x]));
			}
			t->size = t->size -1;
			for (i=0; i<t->size; i++)
			{
				if (i >= c.x)
				{
					t->ili[i] = t->ili[i+1];
				}
				if (i>=l)
				{
					t->ico[i] = t->ico[i+1];
				}
				if (t->ili[i].x >= l)
				{
					t->ili[i].x--;
					t->ili[i].y--;
				}
				else if (t->ili[i].y >= l)
				{
					t->ili[i].y--;
				}
				if (t->ico[i].x >= c.x)
				{
					t->ico[i].x--;
					t->ico[i].y--;
				}
				else if (t->ico[i].y >= c.x)
				{
					t->ico[i].y--;
				}
			}
		}
		else
		{
			r = 1;
			if (b < c.x)
			{
				for (i=b+1; i<c.x; i++)
				{
					if (NOT(pair2_disjoint_nested(t->ili[c.x],t->ili[i])))
					{
						r = 0;
						k = -2;
						break;
					}
				}
			}
			else
			{
				for (i=(c.x)+1; i<b; i++)
				{
					if (NOT(pair2_disjoint_nested(t->ili[c.x],t->ili[i])))
					{
						r = 0;
						k = -2;
						break;
					}
				}
			}
			if ( r == 1)
			{
				k = -1;
				if (d==1)
				{
					l = t->ili[c.x].x;
					if (t->ili[b].x == t->ili[c.x].x)
					{
						t->ili[b].x = t->ili[c.x].y;
					}
					else 
					{
						t->ili[b].y = t->ili[c.x].y;
					}
					t->ili[b] = *rev_pair(&(t->ili[b]));
					if (t->ico[t->ili[c.x].y].x == c.x)
					{
						t->ico[t->ili[c.x].y].x = b; 
					}
					else 
					{
						t->ico[t->ili[c.x].y].y = b;
					}
					t->ico[t->ili[c.x].y] = *rev_pair(&(t->ico[t->ili[c.x].y]));
				}
				else
				{
					l = t->ili[c.x].y;
					if (t->ili[b].x == t->ili[c.x].y)
					{
						t->ili[b].x = t->ili[c.x].x;
					}
					else 
					{
						t->ili[b].y = t->ili[c.x].x;
					}
					t->ili[b] = *rev_pair(&(t->ili[b]));
					if (t->ico[t->ili[c.x].x].x == c.x)
					{
						t->ico[t->ili[c.x].x].x = b; 
					}
					else 
					{
						t->ico[t->ili[c.x].x].y = b;
					}
					t->ico[t->ili[c.x].x] = *rev_pair(&(t->ico[t->ili[c.x].x]));
				}
				t->size = t->size -1;
				for (i=0; i<t->size; i++)
				{
					if (i >= c.x)
					{	
						t->ili[i] = t->ili[i+1];
					}
					if (i>=l)
					{
						t->ico[i] = t->ico[i+1];
					}
					if (t->ili[i].x >= l)
					{
						t->ili[i].x--;
						t->ili[i].y--;
					}
					else if (t->ili[i].y >= l)
					{
						t->ili[i].y--;
					}
					if (t->ico[i].x >= c.x)
					{
						t->ico[i].x--;
						t->ico[i].y--;
					}
					else if (t->ico[i].y >= c.x)
					{
						t->ico[i].y--;
					}
				}
			}
		}
	}	
	else
	{
		a = t->ico[c.x].x;
		if (t->ili[a].x == c.x)
		{
			a = t->ili[a].y;
		}
		else
		{
			a = t->ili[a].x;
		}
		b = t->ico[c.x].y;
		if (t->ili[b].x == c.x)
		{
			b = t->ili[b].y;
		}
		else
		{
			b = t->ili[b].x;
		}
		d =0;
		if (b < a)
		{
			d = a;
		        a = b;
			b = d;	
			d = 1;
		}
		r =1;
		if (a < c.x)
		{
			for (i=a+1; i<c.x; i++)
			{
				if (NOT(pair2_disjoint_nested(t->ico[c.x],t->ico[i])))
				{
					r = 0;
					break;
				}
			}
		}
		else
		{
			for (i=c.x+1; i<a; i++)
			{
				if (NOT(pair2_disjoint_nested(t->ico[c.x],t->ico[i])))
				{
					r = 0;
					break;
				}
			}
		}
		if ( r == 1)
		{
			k = -1;
			if (d==0)
			{
				l = t->ico[c.x].x;
				if (t->ico[a].x == t->ico[c.x].x)
				{
					t->ico[a].x = t->ico[c.x].y;
				}
				else 
				{
					t->ico[a].y = t->ico[c.x].y;
				}
				t->ico[a] = *rev_pair(&(t->ico[a]));
				if (t->ili[t->ico[c.x].y].x == c.x)
				{
					t->ili[t->ico[c.x].y].x = a; 
				}
				else 
				{
					t->ili[t->ico[c.x].y].y = a;
				}
				t->ili[t->ico[c.x].y] = *rev_pair(&(t->ili[t->ico[c.x].y]));
			}
			else
			{
				l = t->ico[c.x].y;
				if (t->ico[a].x == t->ico[c.x].y)
				{
					t->ico[a].x = t->ico[c.x].x;
				}
				else 
				{
					t->ico[a].y = t->ico[c.x].x;
				}
				t->ico[a] = *rev_pair(&(t->ico[a]));
				if (t->ili[t->ico[c.x].x].x == c.x)
				{
					t->ili[t->ico[c.x].x].x = a; 
				}
				else 
				{
					t->ili[t->ico[c.x].x].y = a;
				}
				t->ili[t->ico[c.x].x] = *rev_pair(&(t->ili[t->ico[c.x].x]));
			}
			t->size = t->size -1;
			for (i=0; i<t->size; i++)
			{
				if (i >= c.x)
				{
					t->ico[i] = t->ico[i+1];
				}
				if (i>=l)
				{
					t->ili[i] = t->ili[i+1];
				}
				if (t->ico[i].x >= l)
				{
					t->ico[i].x--;
					t->ico[i].y--;
				}
				else if (t->ico[i].y >= l)
				{
					t->ico[i].y--;
				}
				if (t->ili[i].x >= c.x)
				{
					t->ili[i].x--;
					t->ili[i].y--;
				}
				else if (t->ili[i].y >= c.x)
				{
					t->ili[i].y--;
				}
			}
		}
		else
		{
			r = 1;
			if (b < c.x)
			{
				for (i=b+1; i<c.x; i++)
				{
					if (NOT(pair2_disjoint_nested(t->ico[c.x],t->ico[i])))
					{
						r = 0;
						k = -2;
						break;
					}
				}
			}
			else
			{
				for (i=(c.x)+1; i<b; i++)
				{
					if (NOT(pair2_disjoint_nested(t->ico[c.x],t->ico[i])))
					{
						r = 0;
						k = -2;
						break;
					}
				}
			}
			if ( r == 1)
			{
				k = -1;
				if (d==1)
				{
					l = t->ico[c.x].x;
					if (t->ico[b].x == t->ico[c.x].x)
					{
						t->ico[b].x = t->ico[c.x].y;
					}
					else 
					{
						t->ico[b].y = t->ico[c.x].y;
					}
					t->ico[b] = *rev_pair(&(t->ico[b]));
					if (t->ili[t->ico[c.x].y].x == c.x)
					{
						t->ili[t->ico[c.x].y].x = b; 
					}
					else 
					{
						t->ili[t->ico[c.x].y].y = b;
					}
					t->ili[t->ico[c.x].y] = *rev_pair(&(t->ili[t->ico[c.x].y]));
				}
				else
				{
					l = t->ico[c.x].y;
					if (t->ico[b].x == t->ico[c.x].y)
					{
						t->ico[b].x = t->ico[c.x].x;
					}
					else 
					{
						t->ico[b].y = t->ico[c.x].x;
					}
					t->ico[b] = *rev_pair(&(t->ico[b]));
					if (t->ili[t->ico[c.x].x].x == c.x)
					{
						t->ili[t->ico[c.x].x].x = b; 
					}
					else 
					{
						t->ili[t->ico[c.x].x].y = b;
					}
					t->ili[t->ico[c.x].x] = *rev_pair(&(t->ili[t->ico[c.x].x]));
				}
				t->size = t->size -1;
				for (i=0; i<t->size; i++)
				{
					if (i >= c.x)
					{	
						t->ico[i] = t->ico[i+1];
					}
					if (i>=l)
					{
						t->ili[i] = t->ili[i+1];
					}
					if (t->ico[i].x >= l)
					{
						t->ico[i].x--;
						t->ico[i].y--;
					}
					else if (t->ico[i].y >= l)
					{
						t->ico[i].y--;
					}
					if (t->ili[i].x >= c.x)
					{
						t->ili[i].x--;
						t->ili[i].y--;
					}
					else if (t->ili[i].y >= c.x)
					{
						t->ili[i].y--;
					}
				}
			}
		}
	}	
	return k;
}

inter* runknot_i( inter* t)
{
	int boo;
	int a,b,o,d,r,k;
	int c = 0;
	Uint32 temps;

	boo = t->size*t->size;
	temps = SDL_GetTicks();
	while (boo > 0 && t->size > 2)
	{
		r = rand();
		o = r % 6;
		r = r >> 1;
		d = r % 2;
		if (o == 0 || o == 2)
		{
			r = rand();
			a = r % 2;
			if ( a == 0)
			{
				k = rotac_i_s(t,mk_pair(0,d));
			}
			else
			{
				k = rotac_i_s(t,mk_pair(t->size-1,d));
			}
			if (k == -1)
			{
				c++;
			}
		}
		else if (o == 1) 
		{
			a = rand() % (t->size);
			b = rand() % (t->size);
			k = permut_i_s(t,mk_cross(a,b,d));
			if (k == -1)
			{
				c++;
			}
		}
		else
		{
			a = rand() % (t->size);
			k = desta_i_s(t,mk_pair(a,d));
			if (k == -1)
			{
				boo = boo + t->size;
				c++;
			}
		}	
		boo--;
	}
	temps = SDL_GetTicks() - temps;
	if (t->size > 2)
	{
		printf("Failed to simplify this knot, size of final diagram: %d\n",t->size);
	}
	printf("Number of performed operations: %d \nNumber of remaining operations: %d \nRun time of the simplification: %u ms\n",c,boo, temps);
	return t;
}


inter* runknot_i_m( inter* t, int mul)
{
	long long int boo;
	int a,b,o,d,r,k;
	long long int c = 0;
	Uint32 temps;

	boo = (long long int) t->size * (long long int) t->size * (long long int) mul;
	temps = SDL_GetTicks();
	while (boo > 0 && t->size > 2)
	{
		r = rand();
		o = r % 6;
		r = r >> 1;
		d = r % 2;
		if (o == 0 || o == 2)
		{
			r = rand();
			a = r % 2;
			if ( a == 0)
			{
				k = rotac_i_s(t,mk_pair(0,d));
			}
			else
			{
				k = rotac_i_s(t,mk_pair(t->size-1,d));
			}
			if (k == -1)
			{
				c++;
			}
		}
		else if (o == 1) 
		{
			a = rand() % (t->size);
			b = rand() % (t->size);
			k = permut_i_s(t,mk_cross(a,b,d));
			if (k == -1)
			{
				c++;
			}
		}
		else
		{
			a = rand() % (t->size);
			k = desta_i_s(t,mk_pair(a,d));
			if (k == -1)
			{
				boo = boo + t->size*mul;
				c++;
			}
		}	
		boo--;
	}
	temps = SDL_GetTicks() - temps;
	if (t->size > 2)
	{
		printf("Failed to simplify this knot, size of final diagram: %d\n",t->size);
	}
	printf("Number of performed operations: %lld \nNumber of remaining operations: %lld \nRun time of the simplification: %u ms\n",c,boo, temps);
	return t;
}

inter* aff_unknot_i( inter* t)
{
	int boo;
	int a,b,o,d,r,k;
	int c = 0;
	int n;
	Uint32 temps;
	SDL_Surface *screen = NULL;
	Uint32 noir;
	SDL_Rect pos;
	int s,stop;
	SDL_Event event;

	n = t->size;
	SDL_Init(SDL_INIT_VIDEO);
	boo = t->size*t->size;
	temps = SDL_GetTicks();
	screen = SDL_SetVideoMode(n*30+1,n*30+1,32, SDL_HWSURFACE | SDL_RESIZABLE);
	noir= SDL_MapRGB(screen->format, 0, 0, 0);
	pos.x = 0;
	pos.y = 0;
	pos.w = n*30+1;
	pos.h = pos.w;
	SDL_FillRect(screen, &pos, noir);		
	maj(*inter_to_noeud(*t), screen, 0);
	stop = 1;
	puts("Pressing any key should pause the display. Closing the window should work.");
	while (boo >= 0 && t->size > 2)
	{
		r = rand();
		o = r % 6;
		r = r >> 1;
		d = r % 2;
		if (o == 0 || o == 2)
		{
			r = rand();
			a = r % 2;
			if ( a == 0)
			{
				k = rotac_i_s(t,mk_pair(0,d));
			}
			else
			{
				k = rotac_i_s(t,mk_pair(t->size-1,d));
			}
			if (k == -1)
			{
				c++;
			}
		}
		else if (o == 1) 
		{
			a = rand() % (t->size);
			b = rand() % (t->size);
			k = permut_i_s(t,mk_cross(a,b,d));
			if (k == -1)
			{
				c++;
			}
		}
		else
		{
			a = rand() % (t->size);
			k = desta_i_s(t,mk_pair(a,d));
			if (k == -1)
			{
				boo = boo + t->size;
				c++;
			}
		}
		if (k == -1)
		{	
			if (SDL_GetTicks() -temps < 200)
			{
				SDL_Delay(200 - (SDL_GetTicks() -temps));
			}
			SDL_FillRect(screen, &pos, noir);
			maj(*inter_to_noeud(*t), screen, 0);
			temps = SDL_GetTicks();
		}
		SDL_PollEvent(&event);
		switch(event.type)
		{
			case SDL_KEYDOWN:
				SDL_PollEvent(&event);
				s = 1;
				while (s == 1)
				{
					SDL_WaitEvent(&event);
					switch(event.type)
					{
						case SDL_KEYUP:
							s = 0;
							break;
						
						case SDL_QUIT:
							s = 0;
							stop = 0;
							boo = 0;
							break;
					}
				}
				break; 

			case SDL_QUIT:
				boo = 0;
				stop = 0;
				break;
		}
		boo--;
	}
	if (t->size == 2)
	{
		printf("Knot simplified using %d moves with %d remainings\n",c,boo);
		pause();
	}
	else if (stop == 1)
	{
		printf("This knot does not seem to be the trivial one\n");
		pause();
	}
	else 
	{
		puts("Process cancelled");
	}
	return t;
}
