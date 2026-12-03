#include "head.h"

knot* noeud_to_knot(noeud m)
{
	pair *il, *ic;
	knot* k = NULL;
	int i,h,c;
	cross* l;
	
	l = malloc(m.size*m.size*sizeof(cross));
	k = malloc(sizeof(knot));
	il = interlig(m);
	ic = intercol(m);
	h = 0;
	c = 0;
	for(i=0;i<2*m.size-1;i=i+2)
	{
		l[c].x = m.list[i].x;
		l[c].y = m.list[i].y;
		l[c].b = 0; 
		c++;
		if (m.list[i].y < m.list[i+1].y)
		{
			for(h = m.list[i].y+1; h < m.list[i+1].y;h++ )
			{
				if (ic[h].x < m.list[i].x && m.list[i].x< ic[h].y)
				{	
						l[c].x = m.list[i].x;
						l[c].y = h;
						l[c].b = 1; 
						c++;
				}
			}
		}
		else
		{
			for(h = m.list[i].y-1; h > m.list[i+1].y;h-- )
			{
				if (ic[h].x < m.list[i].x && m.list[i].x< ic[h].y)
				{
						l[c].x = m.list[i].x;
						l[c].y = h;
						l[c].b = 1; 
						c++;
				}
			}
		}
		l[c].x = m.list[i+1].x;
		l[c].y = m.list[i+1].y;
		l[c].b = 0; 
		c++;
		if (m.list[i+1].x < m.list[(i+2) % (2*m.size)].x)
		{
			for(h = m.list[i+1].x+1; h < m.list[(i+2) % (2*m.size)].x;h++ )
			{
				if (il[h].x < m.list[i+1].y && m.list[i+1].y< il[h].y)
				{
						l[c].x = h; 
						l[c].y = m.list[i+1].y;
						l[c].b = 1; 
						c++;
				}
			}
		}
		else
		{
			for(h = m.list[i+1].x-1; h > m.list[(i+2) % (2*m.size)].x;h-- )
			{
				if (il[h].x < m.list[i+1].y && m.list[i+1].y< il[h].y)
				{
						l[c].x = h;
						l[c].y = m.list[i+1].y;
						l[c].b = 1; 
						c++;
				}
			}
		}
	}
	free(ic);
	free(il);
	k->size = m.size;
	k->len = c;
	k->list =l;
	return k;
}

noeud* knot_to_noeud(knot k)
{
	int i,j;
	noeud* m = NULL;
	pair* l = NULL;

	m = malloc(sizeof(noeud));
	l = malloc(2*k.size*sizeof(pair));
	j = 0;
	for (i=0; i < k.len; i++)
	{
		if (((k.list)[i]).b == 0)
		{
			l[j].x = ((k.list)[i]).x;
			l[j].y = (k.list)[i].y;
			j++;
		}	
	}	
	m->list = l;
	m->size = k.size;
	return m;
}

knot* inter_to_knot(inter t)
{
	noeud m;
	knot* k = NULL;
	int i,h,c;
	cross* l;
	
	m = *inter_to_noeud(t);
	l = malloc(m.size*m.size*sizeof(cross));

	k = malloc(sizeof(knot));
	h = 0;
	c = 0;
	for(i=0;i<2*m.size-1;i=i+2)
	{
		l[c].x = m.list[i].x;
		l[c].y = m.list[i].y;
		l[c].b = 0; 
		c++;
		if (m.list[i].y < m.list[i+1].y)
		{
			for(h = m.list[i].y+1; h < m.list[i+1].y;h++ )
			{
				if (t.ico[h].x < m.list[i].x && m.list[i].x< t.ico[h].y)
				{	
						l[c].x = m.list[i].x;
						l[c].y = h;
						l[c].b = 1; 
						c++;
				}
			}
		}
		else
		{
			for(h = m.list[i].y-1; h > m.list[i+1].y;h-- )
			{
				if (t.ico[h].x < m.list[i].x && m.list[i].x< t.ico[h].y)
				{
						l[c].x = m.list[i].x;
						l[c].y = h;
						l[c].b = 1; 
						c++;
				}
			}
		}
		l[c].x = m.list[i+1].x;
		l[c].y = m.list[i+1].y;
		l[c].b = 0; 
		c++;
		if (m.list[i+1].x < m.list[(i+2) % (2*m.size)].x)
		{
			for(h = m.list[i+1].x+1; h < m.list[(i+2) % (2*m.size)].x;h++ )
			{
				if (t.ili[h].x < m.list[i+1].y && m.list[i+1].y< t.ili[h].y)
				{
						l[c].x = h; 
						l[c].y = m.list[i+1].y;
						l[c].b = 1; 
						c++;
				}
			}
		}
		else
		{
			for(h = m.list[i+1].x-1; h > m.list[(i+2) % (2*m.size)].x;h-- )
			{
				if (t.ili[h].x < m.list[i+1].y && m.list[i+1].y< t.ili[h].y)
				{
						l[c].x = h;
						l[c].y = m.list[i+1].y;
						l[c].b = 1; 
						c++;
				}
			}
		}
	}
	k->size = m.size;
	k->len = c;
	k->list =l;
	return k;
}

inter* knot_to_inter(knot k)
{
	return noeud_to_inter(*knot_to_noeud(k));
}
