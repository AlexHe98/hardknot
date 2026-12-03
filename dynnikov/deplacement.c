#include "head.h"

noeud* permut_n( noeud* m, cross c)
{
	int i,r,e;
	int* point;
	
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
				printf("Impossible: line %d and %d\n", c.x, c.x+i);
				r = 0;
			}
		}
		for (i=0; i<e; i++)
		{
			if (NOT(pair4_disjoint_nested(m->list[point[e]],m->list[point[e]+1],m->list[point[i]],m->list[point[i]+1],c.b)))
			{
				printf("Impossible: line %d and %d\n", c.y, c.x+i);
				r = 0;
			}
		}
		if (r == 1)
		{
			m->list[point[0]].x = c.y;
			m->list[point[0]+1].x = c.y;
			m->list[point[e]].x = c.x;
			m->list[point[e]+1].x = c.x;
		}
		else
		{
			puts("Refused");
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
				printf("Impossible: columns %d and %d\n", c.x, c.x+i);
				r = 0;
			}
		}
		for (i=0; i<e; i++)
		{	
			if (NOT(pair4_disjoint_nested(m->list[point[e]],m->list[mod(point[e]+1,2*m->size)],m->list[point[i]],m->list[mod(point[i]+1,2*m->size)],c.b)))
			{
				printf("Impossible: columns %d and %d\n", c.y, c.x+i);
				r = 0;
			}
		}
		if (r == 1)
		{
			m->list[point[0]].y = c.y;
			m->list[mod(point[0]+1,2*m->size)].y = c.y;
			m->list[point[e]].y = c.x;
			m->list[mod(point[e]+1,2*m->size)].y = c.x;
		}
		else
		{
			puts("Refused");
		}
	}	
	free(point);
	return m;
}

noeud* rotac_n(noeud* m, pair c)
{
	int d,i;

	d = c.x;
	if (d != 0 && d != m->size-1)
	{
		printf("Impossible to rotate.\n");
		return m;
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
	return m;
}	

noeud* desta_n(noeud* m, pair c)
{
	int a,b,r;
	int i,l;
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
					printf("Impossible: lines %d and %d\n", c.x, i);				
					r = 0;
				}
			}
		}
		else
		{
			for (i=c.x+1; i<a; i++)
			{
				if (NOT(pair4_disjoint_nested(m->list[pointx[c.x]],m->list[pointx[c.x]+1],m->list[pointx[i]],m->list[pointx[i]+1],0)))
				{
					printf("Impossible: lines %d and %d\n", c.x, i);				
					r = 0;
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
						printf("Impossible: lines %d and %d\n", c.x, i);				
						r = 0;
					}
				}
			}
			else
			{
				for (i=(c.x)+1; i<b; i++)
				{
					if (NOT(pair4_disjoint_nested(m->list[pointx[c.x]],m->list[pointx[c.x]+1],m->list[pointx[i]],m->list[pointx[i]+1],0)))
					{
						printf("Impossible: lines %d and %d\n", c.x, i);				
						r = 0;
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

			}
			else
			{
				printf("Destabilisation is impossible\n");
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
					printf("Impossible: column %d and %d\n", c.x, i);				
					r = 0;
				}
			}
		}
		else
		{
			for (i=c.x+1; i<a; i++)
			{
				if (NOT(pair4_disjoint_nested(m->list[pointy[c.x]],m->list[mod(pointy[c.x]+1,2*m->size)],m->list[pointy[i]],m->list[mod(pointy[i]+1,2*m->size)],1)))
				{
					printf("Impossible: columns %d and %d\n", c.x, i);				
					r = 0;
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
						printf("Impossible: column %d and %d\n", c.x, i);				
						r = 0;
					}
				}
			}
			else
			{
				for (i=(c.x)+1; i<b; i++)
				{
					if (NOT(pair4_disjoint_nested(m->list[pointy[c.x]],m->list[mod(pointy[c.x]+1,2*m->size)],m->list[pointy[i]],m->list[mod(pointy[i]+1,2*m->size)],1)))
					{
						printf("Impossible: column %d and %d\n", c.x, i);				
						r = 0;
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

			}
			else
			{
				printf("Destabilisation is impossible.\n");
			}
		}
	}	
	free(pointx);
	free(pointy);
	return m;
}


inter* permut_i( inter* t, cross c)
{
	int i,r;
	pair a; 
	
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
				printf("Impossible: lines %d and %d\n", c.x, i);
				r = 0;
			}
		}
		for (i=c.x; i<c.y; i++)
		{
			if (NOT(pair2_disjoint_nested(t->ili[c.y],t->ili[i])))
			{
				printf("Impossible: lines %d and %d\n", c.y, i);
				r = 0;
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
			t->ico[t->ili[c.x].x] = *rev_pair(&(t->ico[t->ili[c.y].x]));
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
		}
		else
		{
			puts("Refused");
		}
	}	
	else
	{
		r = 1;
		for (i=c.x+1; i<=c.y; i++)
		{

			if (NOT(pair2_disjoint_nested(t->ico[c.x],t->ico[i])))
			{
				printf("Impossible: columns %d and %d\n", c.x, i);
				r = 0;
			}
		}
		for (i=c.x; i<c.y; i++)
		{
			if (NOT(pair2_disjoint_nested(t->ico[c.y],t->ico[i])))
			{
				printf("Impossible: columns %d and %d\n", c.y, i);
				r = 0;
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
		}
		else
		{
			puts("Refused");
		}
	}	
	return t;
}

inter* rotac_i(inter* t, pair c)
{
	int d,i;
	pair a;

	d = c.x;
	if (d != 0 && d != t->size-1)
	{
		printf("Impossible to rotate\n");
		return t;
	}	
	if (c.y == 0)
	{
		a = t->ili[d];
		if (d == 0)
		{
			for (i=0; i<t->size; i++)
			{
				if (i<t->size-1)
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
				if (i<t->size-1)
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
				t->ico[i] = t->ico[i-1];
			}
			t->ico[0] = a;
		}
	}
	return t;
}	

inter* desta_i(inter* t, pair c)
{
	int a,b,d,r;
	int i,l;
	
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
					printf("Impossible: lines %d and %d\n", c.x, i);				
					r = 0;
				}
			}
		}
		else
		{
			for (i=c.x+1; i<a; i++)
			{
				if (NOT(pair2_disjoint_nested(t->ili[c.x],t->ili[i])))
				{
					printf("Impossible: lines %d and %d\n", c.x, i);				
					r = 0;
				}
			}
		}
		if ( r == 1)
		{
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
				if (t->ico[t->ili[c.x].y].x == c.x && t->ico[t->ili[c.x].y].y > a)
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
				if (t->ico[t->ili[c.x].x].x == c.x && t->ico[t->ili[c.x].x].y > a)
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
						printf("Impossible: lines %d and %d\n", c.x, i);				
						r = 0;
					}
				}
			}
			else
			{
				for (i=(c.x)+1; i<b; i++)
				{
					if (NOT(pair2_disjoint_nested(t->ili[c.x],t->ili[i])))
					{
						printf("Impossible: lines %d and %d\n", c.x, i);				
						r = 0;
					}
				}
			}
			if ( r == 1)
			{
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
					if (t->ico[t->ili[c.x].y].x == c.x && t->ico[t->ili[c.x].y].y > b)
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
					if (t->ico[t->ili[c.x].x].x == c.x && t->ico[t->ili[c.x].x].y > b)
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
			else
			{
				printf("Destabilisation is impossible\n");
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
					printf("Impossible: columns %d and %d\n", c.x, i);				
					r = 0;
				}
			}
		}
		else
		{
			for (i=c.x+1; i<a; i++)
			{
				if (NOT(pair2_disjoint_nested(t->ico[c.x],t->ico[i])))
				{
					printf("Impossible: columns %d and %d\n", c.x, i);				
					r = 0;
				}
			}
		}
		if ( r == 1)
		{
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
				if (t->ili[t->ico[c.x].y].x == c.x && t->ili[t->ico[c.x].y].y > a)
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
				if (t->ili[t->ico[c.x].x].x == c.x && t->ili[t->ico[c.x].x].y > a)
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
						printf("Impossible: columns %d and %d\n", c.x, i);				
						r = 0;
					}
				}
			}
			else
			{
				for (i=(c.x)+1; i<b; i++)
				{
					if (NOT(pair2_disjoint_nested(t->ico[c.x],t->ico[i])))
					{
						printf("Impossible: columns %d and %d\n", c.x, i);				
						r = 0;
					}
				}
			}
			if ( r == 1)
			{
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
					if (t->ili[t->ico[c.x].y].x == c.x && t->ili[t->ico[c.x].y].y > b)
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
					if (t->ili[t->ico[c.x].x].x == c.x && t->ili[t->ico[c.x].x].y > b)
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
			else
			{
				printf("Destabilisation is impossible.\n");
			}
		}
	}	
	return t;
}

