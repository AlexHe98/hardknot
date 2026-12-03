#include "head.h"

void free_noeud(noeud* m)
//free m
{
	free(m->list);
	free(m);
}

void free_inter(inter* t)
//free t
{
	free(t->ili);
	free(t->ico);
	free(t);
}

pair* bordcol(noeud m, int j)
{
	pair* v;
	int k;
	pair* l = m.list;
	
	v = malloc(sizeof(pair));
	if (l[0].y == j)
	{
		v->x = l[0].x;
		v->y = l[2*(m.size)-1].x;
	}
	else
	{
		for(k=1; k<2*(m.size); k++)
		{
		if (l[k].y == j) 
			{
				v->x = l[k].x;
				v->y = l[k+1].x;	
				break;
			}
		}
	}
	return rev_pair(v);
}

pair* bordlig( noeud m, int i)
{
	pair* v;
	int k;
	pair* l = m.list;
	
	v = malloc(sizeof(pair));
	for(k=0; k<2*(m.size); k++)
	{
	if (l[k].x == i) 
		{
			v->x = l[k].y;
			v->y = l[k+1].y;	
			break;
		}
	}
	return rev_pair(v);
}

pair* interlig( noeud m)
{
	int k;
	pair* v;
	pair* l = NULL;

	v = malloc(sizeof(pair));
	l = malloc((m.size)*sizeof(pair));
	for(k=0; k<2*(m.size); k = k+2)
	{
		v->x = (m.list)[k].y;
		v->y = (m.list)[k+1].y;
		l[(m.list)[k].x] = *(rev_pair(v));
	}
	free(v);
	return l;
}

pair* intercol( noeud m)
{
	int k;
	pair* v;
	pair* l = NULL;

	v = malloc(sizeof(pair));
	l = malloc((m.size)*sizeof(pair));
	for(k=1; k<2*m.size; k = k+2)
	{
		v->x = (m.list)[k].x;
		v->y = (m.list)[(k+1)%(2*m.size)].x;
		l[(m.list)[k].y] = *(rev_pair(v));
	}
	free(v);
	return l;
}

noeud* inter_to_noeud( inter t)
{
	int i;
	noeud* m;
	pair c;
	pair* l;
	pair *ic, *il;
	int n;
	
	n = t.size;
	ic = t.ico;
	il = t.ili;
	l = malloc(2*n*sizeof(pair));
	m = malloc(sizeof(noeud));
	c.x = 0;
	c.y = il[0].x;
	l[0] = c;
	for(i=0; i<n; i++)
	{
		if (c.y == il[c.x].y)
		{
			c.y = il[c.x].x;
		}	
		else
		{
			c.y = il[c.x].y;
		}
		l[2*i+1] = c;
		if (c.x == ic[c.y].y)
		{
			c.x = ic[c.y].x;
		}	
		else
		{
			c.x = ic[c.y].y;
		}
		if (2*i+2<2*n)
		{
			l[2*i+2] = c;
		}
	}
	m->size = n;
	m->list = l;
	return m;
}

inter* noeud_to_inter(noeud m)
{
	inter* t;

	t = malloc(sizeof(inter));
	t->ili = interlig(m);
	t->ico = intercol(m);
	t->size = m.size;
	return t;
}

inter* corners_to_inter(noeud m)
//transforms a list of corners in the noeud format into the inter format
{
	inter* t;
	int a,b;
	int i;

	t = malloc(sizeof(inter));
	t->ili = malloc(m.size*sizeof(pair));
	t->ico = malloc(m.size*sizeof(pair));
	t->size = m.size;
	
	//init empty inter
	for( i=0; i < m.size; i++)
	{
		t->ili[i] = mk_pair(-1,-1);
		t->ico[i] = mk_pair(-1,-1);
	}

	//go through m, fill inter and swap afterwards
	for(i=0; i < 2*m.size; i++)
	{
		a = m.list[i].x;
		b = m.list[i].y;
		if (t->ico[a].x==-1)
		{
			t->ico[a].x=b;
		}
		else
		{
			t->ico[a].y=b;
			t->ico[a]=*rev_pair(&(t->ico[a]));
		}
		if (t->ili[b].x==-1)
		{
			t->ili[b].x=a;
		}
		else
		{
			t->ili[b].y=a;
			t->ili[b]=*rev_pair(&(t->ili[b]));
		}
	}
	return t;
}



int verif(inter* t)
{
	int i;
	int* pointx;
	int* pointy;

	pointx = malloc(t->size*sizeof(int));
	pointy = malloc(t->size*sizeof(int));
	for (i=0; i < t->size; i++ )
	{
		pointx[i] = 0;
		pointy[i] = 0;
	}
	for (i=0; i < t->size; i++ )
	{
		if (t->ili[i].x > t->ili[i].y)
		{
			free(pointx);
			free(pointy);
			printf("Inversion, x %d\n", i);
			return -2;
		}
		if (t->ico[i].x > t->ico[i].y)
		{
			free(pointx);
			free(pointy);
			printf("Inversion, y %d\n", i);
			return -2;
		}
		if (t->ili[i].x < 0)
		{
			free(pointx);
			free(pointy);
			puts("Négatif");
			return -2;
		}
		else
		{
			pointx[t->ili[i].x]++;
		}		
		if (t->ili[i].y < 0)
		{
			free(pointx);
			free(pointy);
			puts("Négatif");
			return -2;
		}
		else
		{
			pointx[t->ili[i].y]++;
		}	
		if (t->ico[i].x < 0)
		{
			free(pointx);
			free(pointy);
			puts("Négatif");
			return -2;
		}
		else
		{
			pointy[t->ico[i].x]++;
		}
		if (t->ico[i].y < 0)
		{
			free(pointx);
			free(pointy);
			puts("Négatif");
			return -2;
		}
		else
		{
			pointy[t->ico[i].y]++;
		}
	}
	for (i=0; i < t->size; i++ )
	{
		if(pointx[i] != 2)
		{
			free(pointx);
			free(pointy);
			printf("Pbx, %d\n",i);
			return -2;
		}
		if(pointy[i] != 2)
		{
			free(pointx);
			free(pointy);
			printf("Pby, %d\n",i);
			return -2;
		}
	}
	free(pointx);
	free(pointy);		
	return -1;
}
