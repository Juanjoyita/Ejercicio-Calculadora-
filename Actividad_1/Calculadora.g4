grammar Calculadora;

prog: expr EOF ;

expr
    : expr ('+' | '-') term     # SumRes
    | term                      
    ;

term
    : term ('*' | '/') power    # MultDiv
    | power                     
    ;

power
    : factor '^' power          # Potencia   
    | factor                    
    ;

factor
    : '-' factor                # NumeroNegativo
    | funcion                   # FuncionExpr
    | '(' expr ')'              # Parentesis
    | NUMBER                    # Numero
    | ID                        # Variable
    ;
    
funcion
    : ID '(' expr ')'           # FuncionBasica
    ;

// Tokens
NUMBER  : [0-9]+ ('.' [0-9]+)? ;
ID      : [a-zA-Z_][a-zA-Z_0-9]* ;
WS      : [ \t\r\n]+ -> skip ;