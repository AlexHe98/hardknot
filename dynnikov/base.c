#include "head.h"

pair* rev_pair( pair* v)
//swap the elements of v if they are not increasingly ordered
{
	int a,b; 

	a = v->x;
	b = v->y;
	if (a<b) 
	{
		return v;
	}
	else 
	{
		v->x = b;
		v->y = a;
		return v;
	}
}

int abs_diff(int a, int b)
//absolute value of a-b
{
	if (a-b >0)
	{
		return a-b;
	}
	else 
	{
		return b-a;
	}
}

int mod(int a, int b)
//a mod b
{
	int c;

	c = a % b;
	if (c < 0)
	{
		return c+b;
	}
	else 
	{
		return c;
	}
}

int max(int a, int b)
//maximum between a and b
{
	if (a<b)
	{
		return b;
	}
	else
	{
		return a;
	}
}

int min(int a, int b)
//minimum between a and b
{
	if (a<b)
	{
		return a;
	}
	else
	{
		return b;
	}
}

noeud* copy_noeud( noeud m)
//pointer to a copy of m
{
	int i;
	noeud* n;
	pair* l;

	l = malloc(2*m.size*sizeof(pair));
	n = malloc(sizeof(noeud));
	for(i=0; i<2*m.size; i++)
	{
		l[i] = m.list[i];
	}
	n->size = m.size;
	n->list = l;
	return n;
}

knot* copy_knot( knot k)
//pointer to a copy of k
{
	int i;
	knot* n;
	cross* l;

	l = malloc(k.len*sizeof(cross));
	n = malloc(sizeof(knot));
	for(i=0; i<k.len; i++)
	{
		l[i] = k.list[i];
	}
	n->size = k.size;
	n->len = k.len;
	n->list = l;
	return n;
}

pair mk_pair(int a, int b)
//pair (a,b)
{
	pair c;

	c.x = a;
	c.y = b;
	return c;
}

cross mk_cross(int a, int d, int e)
//cross (a,b,e)
{
	cross c;

	c.x = a;
	c.y = d;
	c.b = e;
	return c;
}

int NOT(int a)
//if a is 0 or 1, returns not(a)
{
	if (a == 0)
	{
		return 1;
	}
	else if (a == 1)
	{
		return 0;
	}
	else 
	{
		printf("Non booléen\n");
		return -1;
	}
}

int pair4_disjoint_nested( pair a, pair b, pair d, pair e, int f)
// return 1 if (a.x,b.x) and (d.x,e.x) satisfy a disjoint or nested relation for f=1. Replace by *.y if f=0 
{
	pair *v = NULL;
       	pair *w = NULL;
       	pair *s = NULL;
	int r;

	v = malloc(sizeof(pair));
	w = malloc(sizeof(pair));
	s = malloc(sizeof(pair));
	if (f == 0)
	{
		v->x = a.y;
		v->y = b.y;
		v = rev_pair(v);
		w->x = d.y;
		w->y = e.y;
		w = rev_pair(w);
		if (v->x > w-> x)//swap v and w
		{
			s->x = v->x;
			s->y = v->y;
			v->x = w->x;
			v->y = w->y;
			w->x = s->x;
			w->y = s->y;
		}
	}
	else 
	{
		v->x = a.x;
		v->y = b.x;
		v = rev_pair(v);
		w->x = d.x;
		w->y = e.x;
		w = rev_pair(w);
		if (v->x > w-> x)//swap v and w
		{
			s->x = v->x;
			s->y = v->y;
			v->x = w->x;
			v->y = w->y;
			w->x = s->x;
			w->y = s->y;
		}
	}
	if ((v->y < w->x) || (w->y < v->y))
	{
		r = 1;
	}
	else
	{
		r = 0;
	}
	free(v);
	free(w);
	free(s);
	return r;
}

int pair2_disjoint_nested( pair v, pair w )
// return 1 if (v.x,v.y) and (w.x,w.y) satisfy a disjoint or nested relation
{
       	pair *s = NULL;
	int r;

	s = malloc(sizeof(pair));
	if (v.x > w.x)//swap v and w
	{
		s->x = v.x;
		s->y = v.y;
		v.x = w.x;
		v.y = w.y;
		w.x = s->x;
		w.y = s->y;
	}
	if ((v.y < w.x) || (w.y < v.y))
	{
		r = 1;
	}
	else
	{
		r = 0;
	}
	free(s);
	return r;
}

int pair4_disjoint_nested_leq( pair a, pair b, pair d, pair e, int f)
// return 1 if (a.x,b.x) and (d.x,e.x) satisfy a disjoint or nested relation for f=1. Replace by *.y if f=0 
{
	pair *v = NULL;
       	pair *w = NULL;
       	pair *s = NULL;
	int r;

	v = malloc(sizeof(pair));
	w = malloc(sizeof(pair));
	s = malloc(sizeof(pair));
	if (f == 0)
	{
		v->x = a.y;
		v->y = b.y;
		v = rev_pair(v);
		w->x = d.y;
		w->y = e.y;
		w = rev_pair(w);
		if (v->x > w-> x)//swap v and w
		{
			s->x = v->x;
			s->y = v->y;
			v->x = w->x;
			v->y = w->y;
			w->x = s->x;
			w->y = s->y;
		}
	}
	else 
	{
		v->x = a.x;
		v->y = b.x;
		v = rev_pair(v);
		w->x = d.x;
		w->y = e.x;
		w = rev_pair(w);
		if (v->x > w-> x)//swap v and w
		{
			s->x = v->x;
			s->y = v->y;
			v->x = w->x;
			v->y = w->y;
			w->x = s->x;
			w->y = s->y;
		}
	}
	if ((v->y <= w->x) || (w->y <= v->y))
	{
		r = 1;
	}
	else
	{
		r = 0;
	}
	free(v);
	free(w);
	free(s);
	return r;
}

int inser_liste_single_last(int x, liste* l)
//inserts x in l.list if x is non present in l (or -2) and if there remains enough space in l (or -3)
{
	int i,r;
	
	r = -1;
	for (i = 0; i <= l->p; i++)
	{
		if (l->list[i] == x)
		{
			r = -2;
			break;
		}
	}
	if (r == -1)
	{
		if (l->p < l->size)
		{
			l->list[l->p+1] = x;
			l->p++;
		}
		else
		{
			r = -3;
		}
	}
	return r;
}
