%{
#include <stdio.h>
#include <stdlib.h>
%}
%%

[0-9]+ {
    int num=atoi(yytext);
    if (num%2==0){

        printf("even \n");

    }
    else{
        printf("odd \n");
    }
}
[ \t\n]+ ;   
%%
int main()
{
    yylex();
    return 0;
}

int yywrap()
{
    return 1;
}