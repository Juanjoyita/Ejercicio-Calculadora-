# Generated from Calculadora.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .CalculadoraParser import CalculadoraParser
else:
    from CalculadoraParser import CalculadoraParser

# This class defines a complete listener for a parse tree produced by CalculadoraParser.
class CalculadoraListener(ParseTreeListener):

    # Enter a parse tree produced by CalculadoraParser#prog.
    def enterProg(self, ctx:CalculadoraParser.ProgContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#prog.
    def exitProg(self, ctx:CalculadoraParser.ProgContext):
        pass


    # Enter a parse tree produced by CalculadoraParser#AddSub.
    def enterAddSub(self, ctx:CalculadoraParser.AddSubContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#AddSub.
    def exitAddSub(self, ctx:CalculadoraParser.AddSubContext):
        pass


    # Enter a parse tree produced by CalculadoraParser#ToTerm.
    def enterToTerm(self, ctx:CalculadoraParser.ToTermContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#ToTerm.
    def exitToTerm(self, ctx:CalculadoraParser.ToTermContext):
        pass


    # Enter a parse tree produced by CalculadoraParser#ToPower.
    def enterToPower(self, ctx:CalculadoraParser.ToPowerContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#ToPower.
    def exitToPower(self, ctx:CalculadoraParser.ToPowerContext):
        pass


    # Enter a parse tree produced by CalculadoraParser#MultDiv.
    def enterMultDiv(self, ctx:CalculadoraParser.MultDivContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#MultDiv.
    def exitMultDiv(self, ctx:CalculadoraParser.MultDivContext):
        pass


    # Enter a parse tree produced by CalculadoraParser#Potencia.
    def enterPotencia(self, ctx:CalculadoraParser.PotenciaContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#Potencia.
    def exitPotencia(self, ctx:CalculadoraParser.PotenciaContext):
        pass


    # Enter a parse tree produced by CalculadoraParser#ToFactor.
    def enterToFactor(self, ctx:CalculadoraParser.ToFactorContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#ToFactor.
    def exitToFactor(self, ctx:CalculadoraParser.ToFactorContext):
        pass


    # Enter a parse tree produced by CalculadoraParser#NumeroNegativo.
    def enterNumeroNegativo(self, ctx:CalculadoraParser.NumeroNegativoContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#NumeroNegativo.
    def exitNumeroNegativo(self, ctx:CalculadoraParser.NumeroNegativoContext):
        pass


    # Enter a parse tree produced by CalculadoraParser#FuncionExpr.
    def enterFuncionExpr(self, ctx:CalculadoraParser.FuncionExprContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#FuncionExpr.
    def exitFuncionExpr(self, ctx:CalculadoraParser.FuncionExprContext):
        pass


    # Enter a parse tree produced by CalculadoraParser#Parentesis.
    def enterParentesis(self, ctx:CalculadoraParser.ParentesisContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#Parentesis.
    def exitParentesis(self, ctx:CalculadoraParser.ParentesisContext):
        pass


    # Enter a parse tree produced by CalculadoraParser#Numero.
    def enterNumero(self, ctx:CalculadoraParser.NumeroContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#Numero.
    def exitNumero(self, ctx:CalculadoraParser.NumeroContext):
        pass


    # Enter a parse tree produced by CalculadoraParser#Variable.
    def enterVariable(self, ctx:CalculadoraParser.VariableContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#Variable.
    def exitVariable(self, ctx:CalculadoraParser.VariableContext):
        pass


    # Enter a parse tree produced by CalculadoraParser#FuncionBasica.
    def enterFuncionBasica(self, ctx:CalculadoraParser.FuncionBasicaContext):
        pass

    # Exit a parse tree produced by CalculadoraParser#FuncionBasica.
    def exitFuncionBasica(self, ctx:CalculadoraParser.FuncionBasicaContext):
        pass



del CalculadoraParser