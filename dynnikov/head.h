#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <SDL/SDL.h>
#include <errno.h>

//pair -> pair
typedef struct pair pair; 
//pair structure
struct pair
{
	int x;
	int y;
};

typedef struct noeud noeud;
struct noeud
//knot encoding by a sequence of corners of the knot
{
	int size;  //number of lines in the knot
	pair* list;   //list of the corners of the knot
};

//Temporary struct, useless, to be removed
typedef struct cross cross;
struct cross
{
	int x;
	int y;
	int b; //1 if the crossing is indeed a crossing
};

typedef struct knot knot;
struct knot
{
	int size; //number of lines
	int len;  //number of element in list
	cross* list;
};

typedef struct inter inter;
struct inter
{
	int size;
	pair* ili;
	pair* ico;
};

typedef struct liste liste;
//table structure of size size where the index of the last occupied slot is p
struct liste
{
	int size;
	int p;
	int* list;
};


int verif(inter* t);
noeud* alea_noeud( int n );//alean
noeud* nulean( int n );
noeud* nulean_m( int n, int mul );
float urandom();

//Elementary operations

noeud* permut_n( noeud* m, cross c );
int permut_n_s( noeud* m, cross c );
int permut_i_s( inter* t, cross c );
inter* permut_i( inter* t, cross c );
noeud* rotac_n( noeud* m, pair c );
int rotac_n_s( noeud* m, pair c );
int rotac_i_s( inter* t, pair c );
inter* rotac_i( inter* t, pair c );
noeud* desta_n( noeud* m, pair a );
int desta_n_s( noeud* m, pair a );
int desta_i_s( inter* t, pair a );
inter* desta_i( inter* t, pair c );

//Display functions

void show_noeud( noeud m );//montre_n
void show_list( pair* l, int n );//montre_l
void montre_k( knot k );//montre_k
void montre_i( inter t);//montre_i
void pause();
void print_int( int a );//prInt
void print_list( int* l, int n );//prlist
void affiche_k ( knot k, int grid );//affiche_k
void affiche_n ( noeud m, int grid );//affiche_n
void affiche_i ( inter t, int grid );//affiche_i
void maj( noeud m, SDL_Surface *screen, int grid );

//Utilitaries

pair* rev_pair( pair* v);//rev -> rev_pair
void suppr( int* l, int a, int *t );//supprime
pair* bordcol( noeud m, int j);
pair* bordlig( noeud m, int i);
pair* intercol( noeud m );
pair* interlig( noeud m );
int  abs_diff( int a, int b );//absd -> abs_diff
int min( int a, int b );
int max( int a, int b );
noeud* copy_noeud( noeud m);  //copie_n
knot* copy_knot( knot k);  //copie_k
pair mk_pair( int a, int b );  //mc
cross mk_cross( int a, int d, int e );//mcr
int pair4_disjoint_nested(  pair a, pair b, pair d, pair e, int f );//cboit
int pair4_disjoint_nested_leq(  pair a, pair b, pair d, pair e, int f );//cboit2
int pair2_disjoint_nested(  pair v, pair w );//cdis
int NOT( int a );
int mod( int a, int b );
int operand_n_s( noeud* m, pair c,  pair a );
int inser_liste_single_last( int x, liste* l );//inser
void free_noeud( noeud* m );
void free_inter( inter* t );

//Convert functions

knot* noeud_to_knot ( noeud m );
knot* inter_to_knot ( inter t );
noeud* knot_to_noeud ( knot k );
noeud* inter_to_noeud ( inter t );
inter* noeud_to_inter ( noeud m );
inter* corners_to_inter ( noeud m );
inter* knot_to_inter ( knot k );

//unknotting
noeud* runknot_n( noeud* m );
inter* runknot_i( inter* t );
inter* runknot_i_m( inter* t, int mul );
noeud* aff_unknot_n( noeud* m );
inter* aff_unknot_i( inter* t );
noeud* heuris_n( noeud* m );
inter* heuris_i( inter* t );
int simpl_n( noeud* m, pair c, liste* l, int pro);
int simpl_i( inter* t, pair c, liste* l, int pro);
noeud* aff_heuris_n( noeud* m );
inter* aff_heuris_i( inter* t );
Uint32 runknot_n_t( noeud* m );
Uint32 runknot_i_t( inter* t );
Uint32 heuris_n_t( noeud* m );
Uint32 heuris_i_t( inter* t );
