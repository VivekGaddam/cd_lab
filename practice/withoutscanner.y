%{
#include <stdio.h>
#include <ctype.h>

int yylex(void);
int yyerror(const char *s);

int val;
%}

%token NUMBER

%left '+' '-'
%left '*' '/'

%%

input:
    expr '\n' { printf("Result = %d\n", $1); }
    ;

expr:
      expr '+' expr { $$ = $1 + $3; }
    | expr '-' expr { $$ = $1 - $3; }
    | expr '*' expr { $$ = $1 * $3; }
    | expr '/' expr {
                        if($3==0){
                            printf("Division by zero\n");
                            $$ = 0;
                        } else {
                            $$ = $1 / $3;
                        }
                    }
    | '(' expr ')' { $$ = $2; }
    | NUMBER       { $$ = $1; }
    ;

%%

int yylex() {
    int c;

    while((c = getchar()) == ' ' || c == '\t');

    if(isdigit(c)) {
        val = c - '0';
        while(isdigit(c = getchar()))
            val = val * 10 + (c - '0');

        ungetc(c, stdin);
        yylval = val;
        return NUMBER;
    }

    return c;  // + - * / ( ) \n
}

int yyerror(const char *s) {
    printf("Error\n");
    return 0;
}

int main() {
    printf("Enter expression: ");
    yyparse();
    return 0;
}