# Generated from XLanguage.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .XLanguageParser import XLanguageParser
else:
    from XLanguageParser import XLanguageParser

# This class defines a complete generic visitor for a parse tree produced by XLanguageParser.

class XLanguageVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by XLanguageParser#stored_definition.
    def visitStored_definition(self, ctx:XLanguageParser.Stored_definitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#class_definition.
    def visitClass_definition(self, ctx:XLanguageParser.Class_definitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#class_prefixes.
    def visitClass_prefixes(self, ctx:XLanguageParser.Class_prefixesContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#class_specifier.
    def visitClass_specifier(self, ctx:XLanguageParser.Class_specifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#enumeration_definition.
    def visitEnumeration_definition(self, ctx:XLanguageParser.Enumeration_definitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#composition.
    def visitComposition(self, ctx:XLanguageParser.CompositionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#bdd_section.
    def visitBdd_section(self, ctx:XLanguageParser.Bdd_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#optimizer_part.
    def visitOptimizer_part(self, ctx:XLanguageParser.Optimizer_partContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#optimizer_type.
    def visitOptimizer_type(self, ctx:XLanguageParser.Optimizer_typeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#algorithm_part.
    def visitAlgorithm_part(self, ctx:XLanguageParser.Algorithm_partContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#algorithm_type.
    def visitAlgorithm_type(self, ctx:XLanguageParser.Algorithm_typeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#mdo_part.
    def visitMdo_part(self, ctx:XLanguageParser.Mdo_partContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#continuous_variable_section.
    def visitContinuous_variable_section(self, ctx:XLanguageParser.Continuous_variable_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#variable_value_section_continuous.
    def visitVariable_value_section_continuous(self, ctx:XLanguageParser.Variable_value_section_continuousContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#range_section_continuous.
    def visitRange_section_continuous(self, ctx:XLanguageParser.Range_section_continuousContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#class_variable_name.
    def visitClass_variable_name(self, ctx:XLanguageParser.Class_variable_nameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#discrete_variable_section.
    def visitDiscrete_variable_section(self, ctx:XLanguageParser.Discrete_variable_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#variable_value_section_discrete.
    def visitVariable_value_section_discrete(self, ctx:XLanguageParser.Variable_value_section_discreteContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#range_section_discrete.
    def visitRange_section_discrete(self, ctx:XLanguageParser.Range_section_discreteContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#range_declaration_discrete.
    def visitRange_declaration_discrete(self, ctx:XLanguageParser.Range_declaration_discreteContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#eq_constraint_section.
    def visitEq_constraint_section(self, ctx:XLanguageParser.Eq_constraint_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#constraint_value_section.
    def visitConstraint_value_section(self, ctx:XLanguageParser.Constraint_value_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#constraint_parameter.
    def visitConstraint_parameter(self, ctx:XLanguageParser.Constraint_parameterContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#scale_factor_section.
    def visitScale_factor_section(self, ctx:XLanguageParser.Scale_factor_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#weight_factor_section.
    def visitWeight_factor_section(self, ctx:XLanguageParser.Weight_factor_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#ineq_constraint_section.
    def visitIneq_constraint_section(self, ctx:XLanguageParser.Ineq_constraint_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#ineq_range_section.
    def visitIneq_range_section(self, ctx:XLanguageParser.Ineq_range_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#optimization_objective_section.
    def visitOptimization_objective_section(self, ctx:XLanguageParser.Optimization_objective_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#direction_section.
    def visitDirection_section(self, ctx:XLanguageParser.Direction_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#scale_factor_section_opt.
    def visitScale_factor_section_opt(self, ctx:XLanguageParser.Scale_factor_section_optContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#weight_factor_section_opt.
    def visitWeight_factor_section_opt(self, ctx:XLanguageParser.Weight_factor_section_optContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#part_section.
    def visitPart_section(self, ctx:XLanguageParser.Part_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#value_section.
    def visitValue_section(self, ctx:XLanguageParser.Value_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#port_section.
    def visitPort_section(self, ctx:XLanguageParser.Port_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#port_component_clause.
    def visitPort_component_clause(self, ctx:XLanguageParser.Port_component_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#is_flow.
    def visitIs_flow(self, ctx:XLanguageParser.Is_flowContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#input.
    def visitInput(self, ctx:XLanguageParser.InputContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#output.
    def visitOutput(self, ctx:XLanguageParser.OutputContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#event_input.
    def visitEvent_input(self, ctx:XLanguageParser.Event_inputContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#event_output.
    def visitEvent_output(self, ctx:XLanguageParser.Event_outputContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#plan_definition.
    def visitPlan_definition(self, ctx:XLanguageParser.Plan_definitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#ibd_section.
    def visitIbd_section(self, ctx:XLanguageParser.Ibd_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#stm_section.
    def visitStm_section(self, ctx:XLanguageParser.Stm_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#par_section.
    def visitPar_section(self, ctx:XLanguageParser.Par_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#is_initial.
    def visitIs_initial(self, ctx:XLanguageParser.Is_initialContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#act_section.
    def visitAct_section(self, ctx:XLanguageParser.Act_sectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#initial_state_definition.
    def visitInitial_state_definition(self, ctx:XLanguageParser.Initial_state_definitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#noninitial_state_definition.
    def visitNoninitial_state_definition(self, ctx:XLanguageParser.Noninitial_state_definitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#equation_state_definition.
    def visitEquation_state_definition(self, ctx:XLanguageParser.Equation_state_definitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#state_statement.
    def visitState_statement(self, ctx:XLanguageParser.State_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#enum_list.
    def visitEnum_list(self, ctx:XLanguageParser.Enum_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#component_list.
    def visitComponent_list(self, ctx:XLanguageParser.Component_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#component_declaration.
    def visitComponent_declaration(self, ctx:XLanguageParser.Component_declarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#modification.
    def visitModification(self, ctx:XLanguageParser.ModificationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#array_initializer.
    def visitArray_initializer(self, ctx:XLanguageParser.Array_initializerContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#expression_initializer.
    def visitExpression_initializer(self, ctx:XLanguageParser.Expression_initializerContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#class_modification.
    def visitClass_modification(self, ctx:XLanguageParser.Class_modificationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#argument_list.
    def visitArgument_list(self, ctx:XLanguageParser.Argument_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#argument.
    def visitArgument(self, ctx:XLanguageParser.ArgumentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#import_clause.
    def visitImport_clause(self, ctx:XLanguageParser.Import_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#notation_part.
    def visitNotation_part(self, ctx:XLanguageParser.Notation_partContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#import_as_clause.
    def visitImport_as_clause(self, ctx:XLanguageParser.Import_as_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#import_list.
    def visitImport_list(self, ctx:XLanguageParser.Import_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#extends_clause.
    def visitExtends_clause(self, ctx:XLanguageParser.Extends_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#component_clause.
    def visitComponent_clause(self, ctx:XLanguageParser.Component_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#parameter_component_clause.
    def visitParameter_component_clause(self, ctx:XLanguageParser.Parameter_component_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#new_parameter_component_close.
    def visitNew_parameter_component_close(self, ctx:XLanguageParser.New_parameter_component_closeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#parameter_part.
    def visitParameter_part(self, ctx:XLanguageParser.Parameter_partContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#type_prefix.
    def visitType_prefix(self, ctx:XLanguageParser.Type_prefixContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#is_discrete.
    def visitIs_discrete(self, ctx:XLanguageParser.Is_discreteContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#is_constant.
    def visitIs_constant(self, ctx:XLanguageParser.Is_constantContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#receive_clause.
    def visitReceive_clause(self, ctx:XLanguageParser.Receive_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#send_clause.
    def visitSend_clause(self, ctx:XLanguageParser.Send_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#timeover_clouse.
    def visitTimeover_clouse(self, ctx:XLanguageParser.Timeover_clouseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#connect_clause.
    def visitConnect_clause(self, ctx:XLanguageParser.Connect_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#equation.
    def visitEquation(self, ctx:XLanguageParser.EquationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#send_equation.
    def visitSend_equation(self, ctx:XLanguageParser.Send_equationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#simple_equation.
    def visitSimple_equation(self, ctx:XLanguageParser.Simple_equationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#if_equation.
    def visitIf_equation(self, ctx:XLanguageParser.If_equationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#elseif_equation.
    def visitElseif_equation(self, ctx:XLanguageParser.Elseif_equationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#else_equation.
    def visitElse_equation(self, ctx:XLanguageParser.Else_equationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#for_equation.
    def visitFor_equation(self, ctx:XLanguageParser.For_equationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#for_index.
    def visitFor_index(self, ctx:XLanguageParser.For_indexContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#when_equation.
    def visitWhen_equation(self, ctx:XLanguageParser.When_equationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#out_with_equation.
    def visitOut_with_equation(self, ctx:XLanguageParser.Out_with_equationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#elsewhen_equation.
    def visitElsewhen_equation(self, ctx:XLanguageParser.Elsewhen_equationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#when_receive_equation.
    def visitWhen_receive_equation(self, ctx:XLanguageParser.When_receive_equationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#statement.
    def visitStatement(self, ctx:XLanguageParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#simple_statement.
    def visitSimple_statement(self, ctx:XLanguageParser.Simple_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#break_statement.
    def visitBreak_statement(self, ctx:XLanguageParser.Break_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#continue_statement.
    def visitContinue_statement(self, ctx:XLanguageParser.Continue_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#run_statement.
    def visitRun_statement(self, ctx:XLanguageParser.Run_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#agentover_statement.
    def visitAgentover_statement(self, ctx:XLanguageParser.Agentover_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#return_statement.
    def visitReturn_statement(self, ctx:XLanguageParser.Return_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#if_statement.
    def visitIf_statement(self, ctx:XLanguageParser.If_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#elseif_statement.
    def visitElseif_statement(self, ctx:XLanguageParser.Elseif_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#else_statement.
    def visitElse_statement(self, ctx:XLanguageParser.Else_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#for_statement.
    def visitFor_statement(self, ctx:XLanguageParser.For_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#while_statement.
    def visitWhile_statement(self, ctx:XLanguageParser.While_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#when_statement.
    def visitWhen_statement(self, ctx:XLanguageParser.When_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#elsewhen_statement.
    def visitElsewhen_statement(self, ctx:XLanguageParser.Elsewhen_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#transition_clause.
    def visitTransition_clause(self, ctx:XLanguageParser.Transition_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#receiveAIOT_clause.
    def visitReceiveAIOT_clause(self, ctx:XLanguageParser.ReceiveAIOT_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#sendAIOT_clause.
    def visitSendAIOT_clause(self, ctx:XLanguageParser.SendAIOT_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#agent_over.
    def visitAgent_over(self, ctx:XLanguageParser.Agent_overContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#statehold_clause.
    def visitStatehold_clause(self, ctx:XLanguageParser.Statehold_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#when_goto_out_clause.
    def visitWhen_goto_out_clause(self, ctx:XLanguageParser.When_goto_out_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#out_with_satement.
    def visitOut_with_satement(self, ctx:XLanguageParser.Out_with_satementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#when_receive_clause.
    def visitWhen_receive_clause(self, ctx:XLanguageParser.When_receive_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#when_entry_clause.
    def visitWhen_entry_clause(self, ctx:XLanguageParser.When_entry_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#catch_clause.
    def visitCatch_clause(self, ctx:XLanguageParser.Catch_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#expression.
    def visitExpression(self, ctx:XLanguageParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#colon_literal.
    def visitColon_literal(self, ctx:XLanguageParser.Colon_literalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#logical_expression.
    def visitLogical_expression(self, ctx:XLanguageParser.Logical_expressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#logical_term.
    def visitLogical_term(self, ctx:XLanguageParser.Logical_termContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#logical_factor.
    def visitLogical_factor(self, ctx:XLanguageParser.Logical_factorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#relation.
    def visitRelation(self, ctx:XLanguageParser.RelationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#relational_operator.
    def visitRelational_operator(self, ctx:XLanguageParser.Relational_operatorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#front_arithmetic.
    def visitFront_arithmetic(self, ctx:XLanguageParser.Front_arithmeticContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#regular_arithmetic.
    def visitRegular_arithmetic(self, ctx:XLanguageParser.Regular_arithmeticContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#add_operator.
    def visitAdd_operator(self, ctx:XLanguageParser.Add_operatorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#term.
    def visitTerm(self, ctx:XLanguageParser.TermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#mul_operator.
    def visitMul_operator(self, ctx:XLanguageParser.Mul_operatorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#factor.
    def visitFactor(self, ctx:XLanguageParser.FactorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#index_operator.
    def visitIndex_operator(self, ctx:XLanguageParser.Index_operatorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#primary.
    def visitPrimary(self, ctx:XLanguageParser.PrimaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#bracket_exp.
    def visitBracket_exp(self, ctx:XLanguageParser.Bracket_expContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#name.
    def visitName(self, ctx:XLanguageParser.NameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#infinite_clause.
    def visitInfinite_clause(self, ctx:XLanguageParser.Infinite_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#type_specifier.
    def visitType_specifier(self, ctx:XLanguageParser.Type_specifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#list_type.
    def visitList_type(self, ctx:XLanguageParser.List_typeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#map_type.
    def visitMap_type(self, ctx:XLanguageParser.Map_typeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#array_literal.
    def visitArray_literal(self, ctx:XLanguageParser.Array_literalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#string_literal.
    def visitString_literal(self, ctx:XLanguageParser.String_literalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#real_literal.
    def visitReal_literal(self, ctx:XLanguageParser.Real_literalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#interger_literal.
    def visitInterger_literal(self, ctx:XLanguageParser.Interger_literalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#bool_literal.
    def visitBool_literal(self, ctx:XLanguageParser.Bool_literalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#list_literal.
    def visitList_literal(self, ctx:XLanguageParser.List_literalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#list_args.
    def visitList_args(self, ctx:XLanguageParser.List_argsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#map_literal.
    def visitMap_literal(self, ctx:XLanguageParser.Map_literalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#map_args.
    def visitMap_args(self, ctx:XLanguageParser.Map_argsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#empty_args.
    def visitEmpty_args(self, ctx:XLanguageParser.Empty_argsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#function_call.
    def visitFunction_call(self, ctx:XLanguageParser.Function_callContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#component_reference.
    def visitComponent_reference(self, ctx:XLanguageParser.Component_referenceContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#component_reference_args.
    def visitComponent_reference_args(self, ctx:XLanguageParser.Component_reference_argsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#function_call_args.
    def visitFunction_call_args(self, ctx:XLanguageParser.Function_call_argsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#function_arguments.
    def visitFunction_arguments(self, ctx:XLanguageParser.Function_argumentsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#array_arguments.
    def visitArray_arguments(self, ctx:XLanguageParser.Array_argumentsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#named_arguments.
    def visitNamed_arguments(self, ctx:XLanguageParser.Named_argumentsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#named_argument.
    def visitNamed_argument(self, ctx:XLanguageParser.Named_argumentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#output_expression_list.
    def visitOutput_expression_list(self, ctx:XLanguageParser.Output_expression_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#array_subscripts.
    def visitArray_subscripts(self, ctx:XLanguageParser.Array_subscriptsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#subscript.
    def visitSubscript(self, ctx:XLanguageParser.SubscriptContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by XLanguageParser#select_all.
    def visitSelect_all(self, ctx:XLanguageParser.Select_allContext):
        return self.visitChildren(ctx)



del XLanguageParser