%{
#include <stdio.h>
#include <ctype.h>

int yylex();
void yyerror(char *s){ printf("Invalid\n"); }
int val;
%}

%token NUMBER
%left '+' '-'
%left '*' '/'

%%
S : E '\n' { printf("Result=%d\n", $1); };

E : E '+' E { $$=$1+$3; }
  | E '-' E { $$=$1-$3; }
  | E '*' E { $$=$1*$3; }
  | E '/' E { $$=$1/$3; }
  | '(' E ')' { $$=$2; }
  | NUMBER { $$=$1; };
%%

int yylex()
{
    int c;
    while((c=getchar())==' '||c=='\t');

    if(isdigit(c)){
        val = c-'0';
        while(isdigit(c=getchar()))
            val = val*10 + (c-'0');
        ungetc(c, stdin);
        yylval = val;
        return NUMBER;
    }

    return c;   // return operators directly
}

int main()
{
    yyparse();
    return 0;
}