# Generated from XLanguage.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .XLanguageParser import XLanguageParser
else:
    from XLanguageParser import XLanguageParser

# This class defines a complete listener for a parse tree produced by XLanguageParser.
class XLanguageListener(ParseTreeListener):

    # Enter a parse tree produced by XLanguageParser#stored_definition.
    def enterStored_definition(self, ctx:XLanguageParser.Stored_definitionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#stored_definition.
    def exitStored_definition(self, ctx:XLanguageParser.Stored_definitionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#class_definition.
    def enterClass_definition(self, ctx:XLanguageParser.Class_definitionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#class_definition.
    def exitClass_definition(self, ctx:XLanguageParser.Class_definitionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#class_prefixes.
    def enterClass_prefixes(self, ctx:XLanguageParser.Class_prefixesContext):
        pass

    # Exit a parse tree produced by XLanguageParser#class_prefixes.
    def exitClass_prefixes(self, ctx:XLanguageParser.Class_prefixesContext):
        pass


    # Enter a parse tree produced by XLanguageParser#class_specifier.
    def enterClass_specifier(self, ctx:XLanguageParser.Class_specifierContext):
        pass

    # Exit a parse tree produced by XLanguageParser#class_specifier.
    def exitClass_specifier(self, ctx:XLanguageParser.Class_specifierContext):
        pass


    # Enter a parse tree produced by XLanguageParser#enumeration_definition.
    def enterEnumeration_definition(self, ctx:XLanguageParser.Enumeration_definitionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#enumeration_definition.
    def exitEnumeration_definition(self, ctx:XLanguageParser.Enumeration_definitionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#composition.
    def enterComposition(self, ctx:XLanguageParser.CompositionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#composition.
    def exitComposition(self, ctx:XLanguageParser.CompositionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#bdd_section.
    def enterBdd_section(self, ctx:XLanguageParser.Bdd_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#bdd_section.
    def exitBdd_section(self, ctx:XLanguageParser.Bdd_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#optimizer_part.
    def enterOptimizer_part(self, ctx:XLanguageParser.Optimizer_partContext):
        pass

    # Exit a parse tree produced by XLanguageParser#optimizer_part.
    def exitOptimizer_part(self, ctx:XLanguageParser.Optimizer_partContext):
        pass


    # Enter a parse tree produced by XLanguageParser#optimizer_type.
    def enterOptimizer_type(self, ctx:XLanguageParser.Optimizer_typeContext):
        pass

    # Exit a parse tree produced by XLanguageParser#optimizer_type.
    def exitOptimizer_type(self, ctx:XLanguageParser.Optimizer_typeContext):
        pass


    # Enter a parse tree produced by XLanguageParser#algorithm_part.
    def enterAlgorithm_part(self, ctx:XLanguageParser.Algorithm_partContext):
        pass

    # Exit a parse tree produced by XLanguageParser#algorithm_part.
    def exitAlgorithm_part(self, ctx:XLanguageParser.Algorithm_partContext):
        pass


    # Enter a parse tree produced by XLanguageParser#algorithm_type.
    def enterAlgorithm_type(self, ctx:XLanguageParser.Algorithm_typeContext):
        pass

    # Exit a parse tree produced by XLanguageParser#algorithm_type.
    def exitAlgorithm_type(self, ctx:XLanguageParser.Algorithm_typeContext):
        pass


    # Enter a parse tree produced by XLanguageParser#mdo_part.
    def enterMdo_part(self, ctx:XLanguageParser.Mdo_partContext):
        pass

    # Exit a parse tree produced by XLanguageParser#mdo_part.
    def exitMdo_part(self, ctx:XLanguageParser.Mdo_partContext):
        pass


    # Enter a parse tree produced by XLanguageParser#continuous_variable_section.
    def enterContinuous_variable_section(self, ctx:XLanguageParser.Continuous_variable_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#continuous_variable_section.
    def exitContinuous_variable_section(self, ctx:XLanguageParser.Continuous_variable_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#variable_value_section_continuous.
    def enterVariable_value_section_continuous(self, ctx:XLanguageParser.Variable_value_section_continuousContext):
        pass

    # Exit a parse tree produced by XLanguageParser#variable_value_section_continuous.
    def exitVariable_value_section_continuous(self, ctx:XLanguageParser.Variable_value_section_continuousContext):
        pass


    # Enter a parse tree produced by XLanguageParser#range_section_continuous.
    def enterRange_section_continuous(self, ctx:XLanguageParser.Range_section_continuousContext):
        pass

    # Exit a parse tree produced by XLanguageParser#range_section_continuous.
    def exitRange_section_continuous(self, ctx:XLanguageParser.Range_section_continuousContext):
        pass


    # Enter a parse tree produced by XLanguageParser#class_variable_name.
    def enterClass_variable_name(self, ctx:XLanguageParser.Class_variable_nameContext):
        pass

    # Exit a parse tree produced by XLanguageParser#class_variable_name.
    def exitClass_variable_name(self, ctx:XLanguageParser.Class_variable_nameContext):
        pass


    # Enter a parse tree produced by XLanguageParser#discrete_variable_section.
    def enterDiscrete_variable_section(self, ctx:XLanguageParser.Discrete_variable_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#discrete_variable_section.
    def exitDiscrete_variable_section(self, ctx:XLanguageParser.Discrete_variable_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#variable_value_section_discrete.
    def enterVariable_value_section_discrete(self, ctx:XLanguageParser.Variable_value_section_discreteContext):
        pass

    # Exit a parse tree produced by XLanguageParser#variable_value_section_discrete.
    def exitVariable_value_section_discrete(self, ctx:XLanguageParser.Variable_value_section_discreteContext):
        pass


    # Enter a parse tree produced by XLanguageParser#range_section_discrete.
    def enterRange_section_discrete(self, ctx:XLanguageParser.Range_section_discreteContext):
        pass

    # Exit a parse tree produced by XLanguageParser#range_section_discrete.
    def exitRange_section_discrete(self, ctx:XLanguageParser.Range_section_discreteContext):
        pass


    # Enter a parse tree produced by XLanguageParser#range_declaration_discrete.
    def enterRange_declaration_discrete(self, ctx:XLanguageParser.Range_declaration_discreteContext):
        pass

    # Exit a parse tree produced by XLanguageParser#range_declaration_discrete.
    def exitRange_declaration_discrete(self, ctx:XLanguageParser.Range_declaration_discreteContext):
        pass


    # Enter a parse tree produced by XLanguageParser#eq_constraint_section.
    def enterEq_constraint_section(self, ctx:XLanguageParser.Eq_constraint_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#eq_constraint_section.
    def exitEq_constraint_section(self, ctx:XLanguageParser.Eq_constraint_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#constraint_value_section.
    def enterConstraint_value_section(self, ctx:XLanguageParser.Constraint_value_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#constraint_value_section.
    def exitConstraint_value_section(self, ctx:XLanguageParser.Constraint_value_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#constraint_parameter.
    def enterConstraint_parameter(self, ctx:XLanguageParser.Constraint_parameterContext):
        pass

    # Exit a parse tree produced by XLanguageParser#constraint_parameter.
    def exitConstraint_parameter(self, ctx:XLanguageParser.Constraint_parameterContext):
        pass


    # Enter a parse tree produced by XLanguageParser#scale_factor_section.
    def enterScale_factor_section(self, ctx:XLanguageParser.Scale_factor_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#scale_factor_section.
    def exitScale_factor_section(self, ctx:XLanguageParser.Scale_factor_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#weight_factor_section.
    def enterWeight_factor_section(self, ctx:XLanguageParser.Weight_factor_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#weight_factor_section.
    def exitWeight_factor_section(self, ctx:XLanguageParser.Weight_factor_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#ineq_constraint_section.
    def enterIneq_constraint_section(self, ctx:XLanguageParser.Ineq_constraint_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#ineq_constraint_section.
    def exitIneq_constraint_section(self, ctx:XLanguageParser.Ineq_constraint_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#ineq_range_section.
    def enterIneq_range_section(self, ctx:XLanguageParser.Ineq_range_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#ineq_range_section.
    def exitIneq_range_section(self, ctx:XLanguageParser.Ineq_range_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#optimization_objective_section.
    def enterOptimization_objective_section(self, ctx:XLanguageParser.Optimization_objective_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#optimization_objective_section.
    def exitOptimization_objective_section(self, ctx:XLanguageParser.Optimization_objective_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#direction_section.
    def enterDirection_section(self, ctx:XLanguageParser.Direction_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#direction_section.
    def exitDirection_section(self, ctx:XLanguageParser.Direction_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#scale_factor_section_opt.
    def enterScale_factor_section_opt(self, ctx:XLanguageParser.Scale_factor_section_optContext):
        pass

    # Exit a parse tree produced by XLanguageParser#scale_factor_section_opt.
    def exitScale_factor_section_opt(self, ctx:XLanguageParser.Scale_factor_section_optContext):
        pass


    # Enter a parse tree produced by XLanguageParser#weight_factor_section_opt.
    def enterWeight_factor_section_opt(self, ctx:XLanguageParser.Weight_factor_section_optContext):
        pass

    # Exit a parse tree produced by XLanguageParser#weight_factor_section_opt.
    def exitWeight_factor_section_opt(self, ctx:XLanguageParser.Weight_factor_section_optContext):
        pass


    # Enter a parse tree produced by XLanguageParser#part_section.
    def enterPart_section(self, ctx:XLanguageParser.Part_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#part_section.
    def exitPart_section(self, ctx:XLanguageParser.Part_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#value_section.
    def enterValue_section(self, ctx:XLanguageParser.Value_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#value_section.
    def exitValue_section(self, ctx:XLanguageParser.Value_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#port_section.
    def enterPort_section(self, ctx:XLanguageParser.Port_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#port_section.
    def exitPort_section(self, ctx:XLanguageParser.Port_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#port_component_clause.
    def enterPort_component_clause(self, ctx:XLanguageParser.Port_component_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#port_component_clause.
    def exitPort_component_clause(self, ctx:XLanguageParser.Port_component_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#is_flow.
    def enterIs_flow(self, ctx:XLanguageParser.Is_flowContext):
        pass

    # Exit a parse tree produced by XLanguageParser#is_flow.
    def exitIs_flow(self, ctx:XLanguageParser.Is_flowContext):
        pass


    # Enter a parse tree produced by XLanguageParser#input.
    def enterInput(self, ctx:XLanguageParser.InputContext):
        pass

    # Exit a parse tree produced by XLanguageParser#input.
    def exitInput(self, ctx:XLanguageParser.InputContext):
        pass


    # Enter a parse tree produced by XLanguageParser#output.
    def enterOutput(self, ctx:XLanguageParser.OutputContext):
        pass

    # Exit a parse tree produced by XLanguageParser#output.
    def exitOutput(self, ctx:XLanguageParser.OutputContext):
        pass


    # Enter a parse tree produced by XLanguageParser#event_input.
    def enterEvent_input(self, ctx:XLanguageParser.Event_inputContext):
        pass

    # Exit a parse tree produced by XLanguageParser#event_input.
    def exitEvent_input(self, ctx:XLanguageParser.Event_inputContext):
        pass


    # Enter a parse tree produced by XLanguageParser#event_output.
    def enterEvent_output(self, ctx:XLanguageParser.Event_outputContext):
        pass

    # Exit a parse tree produced by XLanguageParser#event_output.
    def exitEvent_output(self, ctx:XLanguageParser.Event_outputContext):
        pass


    # Enter a parse tree produced by XLanguageParser#plan_definition.
    def enterPlan_definition(self, ctx:XLanguageParser.Plan_definitionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#plan_definition.
    def exitPlan_definition(self, ctx:XLanguageParser.Plan_definitionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#ibd_section.
    def enterIbd_section(self, ctx:XLanguageParser.Ibd_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#ibd_section.
    def exitIbd_section(self, ctx:XLanguageParser.Ibd_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#stm_section.
    def enterStm_section(self, ctx:XLanguageParser.Stm_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#stm_section.
    def exitStm_section(self, ctx:XLanguageParser.Stm_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#par_section.
    def enterPar_section(self, ctx:XLanguageParser.Par_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#par_section.
    def exitPar_section(self, ctx:XLanguageParser.Par_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#is_initial.
    def enterIs_initial(self, ctx:XLanguageParser.Is_initialContext):
        pass

    # Exit a parse tree produced by XLanguageParser#is_initial.
    def exitIs_initial(self, ctx:XLanguageParser.Is_initialContext):
        pass


    # Enter a parse tree produced by XLanguageParser#act_section.
    def enterAct_section(self, ctx:XLanguageParser.Act_sectionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#act_section.
    def exitAct_section(self, ctx:XLanguageParser.Act_sectionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#initial_state_definition.
    def enterInitial_state_definition(self, ctx:XLanguageParser.Initial_state_definitionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#initial_state_definition.
    def exitInitial_state_definition(self, ctx:XLanguageParser.Initial_state_definitionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#noninitial_state_definition.
    def enterNoninitial_state_definition(self, ctx:XLanguageParser.Noninitial_state_definitionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#noninitial_state_definition.
    def exitNoninitial_state_definition(self, ctx:XLanguageParser.Noninitial_state_definitionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#equation_state_definition.
    def enterEquation_state_definition(self, ctx:XLanguageParser.Equation_state_definitionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#equation_state_definition.
    def exitEquation_state_definition(self, ctx:XLanguageParser.Equation_state_definitionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#state_statement.
    def enterState_statement(self, ctx:XLanguageParser.State_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#state_statement.
    def exitState_statement(self, ctx:XLanguageParser.State_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#enum_list.
    def enterEnum_list(self, ctx:XLanguageParser.Enum_listContext):
        pass

    # Exit a parse tree produced by XLanguageParser#enum_list.
    def exitEnum_list(self, ctx:XLanguageParser.Enum_listContext):
        pass


    # Enter a parse tree produced by XLanguageParser#component_list.
    def enterComponent_list(self, ctx:XLanguageParser.Component_listContext):
        pass

    # Exit a parse tree produced by XLanguageParser#component_list.
    def exitComponent_list(self, ctx:XLanguageParser.Component_listContext):
        pass


    # Enter a parse tree produced by XLanguageParser#component_declaration.
    def enterComponent_declaration(self, ctx:XLanguageParser.Component_declarationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#component_declaration.
    def exitComponent_declaration(self, ctx:XLanguageParser.Component_declarationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#modification.
    def enterModification(self, ctx:XLanguageParser.ModificationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#modification.
    def exitModification(self, ctx:XLanguageParser.ModificationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#array_initializer.
    def enterArray_initializer(self, ctx:XLanguageParser.Array_initializerContext):
        pass

    # Exit a parse tree produced by XLanguageParser#array_initializer.
    def exitArray_initializer(self, ctx:XLanguageParser.Array_initializerContext):
        pass


    # Enter a parse tree produced by XLanguageParser#expression_initializer.
    def enterExpression_initializer(self, ctx:XLanguageParser.Expression_initializerContext):
        pass

    # Exit a parse tree produced by XLanguageParser#expression_initializer.
    def exitExpression_initializer(self, ctx:XLanguageParser.Expression_initializerContext):
        pass


    # Enter a parse tree produced by XLanguageParser#class_modification.
    def enterClass_modification(self, ctx:XLanguageParser.Class_modificationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#class_modification.
    def exitClass_modification(self, ctx:XLanguageParser.Class_modificationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#argument_list.
    def enterArgument_list(self, ctx:XLanguageParser.Argument_listContext):
        pass

    # Exit a parse tree produced by XLanguageParser#argument_list.
    def exitArgument_list(self, ctx:XLanguageParser.Argument_listContext):
        pass


    # Enter a parse tree produced by XLanguageParser#argument.
    def enterArgument(self, ctx:XLanguageParser.ArgumentContext):
        pass

    # Exit a parse tree produced by XLanguageParser#argument.
    def exitArgument(self, ctx:XLanguageParser.ArgumentContext):
        pass


    # Enter a parse tree produced by XLanguageParser#import_clause.
    def enterImport_clause(self, ctx:XLanguageParser.Import_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#import_clause.
    def exitImport_clause(self, ctx:XLanguageParser.Import_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#notation_part.
    def enterNotation_part(self, ctx:XLanguageParser.Notation_partContext):
        pass

    # Exit a parse tree produced by XLanguageParser#notation_part.
    def exitNotation_part(self, ctx:XLanguageParser.Notation_partContext):
        pass


    # Enter a parse tree produced by XLanguageParser#import_as_clause.
    def enterImport_as_clause(self, ctx:XLanguageParser.Import_as_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#import_as_clause.
    def exitImport_as_clause(self, ctx:XLanguageParser.Import_as_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#import_list.
    def enterImport_list(self, ctx:XLanguageParser.Import_listContext):
        pass

    # Exit a parse tree produced by XLanguageParser#import_list.
    def exitImport_list(self, ctx:XLanguageParser.Import_listContext):
        pass


    # Enter a parse tree produced by XLanguageParser#extends_clause.
    def enterExtends_clause(self, ctx:XLanguageParser.Extends_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#extends_clause.
    def exitExtends_clause(self, ctx:XLanguageParser.Extends_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#component_clause.
    def enterComponent_clause(self, ctx:XLanguageParser.Component_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#component_clause.
    def exitComponent_clause(self, ctx:XLanguageParser.Component_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#parameter_component_clause.
    def enterParameter_component_clause(self, ctx:XLanguageParser.Parameter_component_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#parameter_component_clause.
    def exitParameter_component_clause(self, ctx:XLanguageParser.Parameter_component_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#new_parameter_component_close.
    def enterNew_parameter_component_close(self, ctx:XLanguageParser.New_parameter_component_closeContext):
        pass

    # Exit a parse tree produced by XLanguageParser#new_parameter_component_close.
    def exitNew_parameter_component_close(self, ctx:XLanguageParser.New_parameter_component_closeContext):
        pass


    # Enter a parse tree produced by XLanguageParser#parameter_part.
    def enterParameter_part(self, ctx:XLanguageParser.Parameter_partContext):
        pass

    # Exit a parse tree produced by XLanguageParser#parameter_part.
    def exitParameter_part(self, ctx:XLanguageParser.Parameter_partContext):
        pass


    # Enter a parse tree produced by XLanguageParser#type_prefix.
    def enterType_prefix(self, ctx:XLanguageParser.Type_prefixContext):
        pass

    # Exit a parse tree produced by XLanguageParser#type_prefix.
    def exitType_prefix(self, ctx:XLanguageParser.Type_prefixContext):
        pass


    # Enter a parse tree produced by XLanguageParser#is_discrete.
    def enterIs_discrete(self, ctx:XLanguageParser.Is_discreteContext):
        pass

    # Exit a parse tree produced by XLanguageParser#is_discrete.
    def exitIs_discrete(self, ctx:XLanguageParser.Is_discreteContext):
        pass


    # Enter a parse tree produced by XLanguageParser#is_constant.
    def enterIs_constant(self, ctx:XLanguageParser.Is_constantContext):
        pass

    # Exit a parse tree produced by XLanguageParser#is_constant.
    def exitIs_constant(self, ctx:XLanguageParser.Is_constantContext):
        pass


    # Enter a parse tree produced by XLanguageParser#receive_clause.
    def enterReceive_clause(self, ctx:XLanguageParser.Receive_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#receive_clause.
    def exitReceive_clause(self, ctx:XLanguageParser.Receive_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#send_clause.
    def enterSend_clause(self, ctx:XLanguageParser.Send_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#send_clause.
    def exitSend_clause(self, ctx:XLanguageParser.Send_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#timeover_clouse.
    def enterTimeover_clouse(self, ctx:XLanguageParser.Timeover_clouseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#timeover_clouse.
    def exitTimeover_clouse(self, ctx:XLanguageParser.Timeover_clouseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#connect_clause.
    def enterConnect_clause(self, ctx:XLanguageParser.Connect_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#connect_clause.
    def exitConnect_clause(self, ctx:XLanguageParser.Connect_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#equation.
    def enterEquation(self, ctx:XLanguageParser.EquationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#equation.
    def exitEquation(self, ctx:XLanguageParser.EquationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#send_equation.
    def enterSend_equation(self, ctx:XLanguageParser.Send_equationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#send_equation.
    def exitSend_equation(self, ctx:XLanguageParser.Send_equationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#simple_equation.
    def enterSimple_equation(self, ctx:XLanguageParser.Simple_equationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#simple_equation.
    def exitSimple_equation(self, ctx:XLanguageParser.Simple_equationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#if_equation.
    def enterIf_equation(self, ctx:XLanguageParser.If_equationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#if_equation.
    def exitIf_equation(self, ctx:XLanguageParser.If_equationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#elseif_equation.
    def enterElseif_equation(self, ctx:XLanguageParser.Elseif_equationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#elseif_equation.
    def exitElseif_equation(self, ctx:XLanguageParser.Elseif_equationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#else_equation.
    def enterElse_equation(self, ctx:XLanguageParser.Else_equationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#else_equation.
    def exitElse_equation(self, ctx:XLanguageParser.Else_equationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#for_equation.
    def enterFor_equation(self, ctx:XLanguageParser.For_equationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#for_equation.
    def exitFor_equation(self, ctx:XLanguageParser.For_equationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#for_index.
    def enterFor_index(self, ctx:XLanguageParser.For_indexContext):
        pass

    # Exit a parse tree produced by XLanguageParser#for_index.
    def exitFor_index(self, ctx:XLanguageParser.For_indexContext):
        pass


    # Enter a parse tree produced by XLanguageParser#when_equation.
    def enterWhen_equation(self, ctx:XLanguageParser.When_equationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#when_equation.
    def exitWhen_equation(self, ctx:XLanguageParser.When_equationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#out_with_equation.
    def enterOut_with_equation(self, ctx:XLanguageParser.Out_with_equationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#out_with_equation.
    def exitOut_with_equation(self, ctx:XLanguageParser.Out_with_equationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#elsewhen_equation.
    def enterElsewhen_equation(self, ctx:XLanguageParser.Elsewhen_equationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#elsewhen_equation.
    def exitElsewhen_equation(self, ctx:XLanguageParser.Elsewhen_equationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#when_receive_equation.
    def enterWhen_receive_equation(self, ctx:XLanguageParser.When_receive_equationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#when_receive_equation.
    def exitWhen_receive_equation(self, ctx:XLanguageParser.When_receive_equationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#statement.
    def enterStatement(self, ctx:XLanguageParser.StatementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#statement.
    def exitStatement(self, ctx:XLanguageParser.StatementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#simple_statement.
    def enterSimple_statement(self, ctx:XLanguageParser.Simple_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#simple_statement.
    def exitSimple_statement(self, ctx:XLanguageParser.Simple_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#break_statement.
    def enterBreak_statement(self, ctx:XLanguageParser.Break_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#break_statement.
    def exitBreak_statement(self, ctx:XLanguageParser.Break_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#continue_statement.
    def enterContinue_statement(self, ctx:XLanguageParser.Continue_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#continue_statement.
    def exitContinue_statement(self, ctx:XLanguageParser.Continue_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#run_statement.
    def enterRun_statement(self, ctx:XLanguageParser.Run_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#run_statement.
    def exitRun_statement(self, ctx:XLanguageParser.Run_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#agentover_statement.
    def enterAgentover_statement(self, ctx:XLanguageParser.Agentover_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#agentover_statement.
    def exitAgentover_statement(self, ctx:XLanguageParser.Agentover_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#return_statement.
    def enterReturn_statement(self, ctx:XLanguageParser.Return_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#return_statement.
    def exitReturn_statement(self, ctx:XLanguageParser.Return_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#if_statement.
    def enterIf_statement(self, ctx:XLanguageParser.If_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#if_statement.
    def exitIf_statement(self, ctx:XLanguageParser.If_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#elseif_statement.
    def enterElseif_statement(self, ctx:XLanguageParser.Elseif_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#elseif_statement.
    def exitElseif_statement(self, ctx:XLanguageParser.Elseif_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#else_statement.
    def enterElse_statement(self, ctx:XLanguageParser.Else_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#else_statement.
    def exitElse_statement(self, ctx:XLanguageParser.Else_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#for_statement.
    def enterFor_statement(self, ctx:XLanguageParser.For_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#for_statement.
    def exitFor_statement(self, ctx:XLanguageParser.For_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#while_statement.
    def enterWhile_statement(self, ctx:XLanguageParser.While_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#while_statement.
    def exitWhile_statement(self, ctx:XLanguageParser.While_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#when_statement.
    def enterWhen_statement(self, ctx:XLanguageParser.When_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#when_statement.
    def exitWhen_statement(self, ctx:XLanguageParser.When_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#elsewhen_statement.
    def enterElsewhen_statement(self, ctx:XLanguageParser.Elsewhen_statementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#elsewhen_statement.
    def exitElsewhen_statement(self, ctx:XLanguageParser.Elsewhen_statementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#transition_clause.
    def enterTransition_clause(self, ctx:XLanguageParser.Transition_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#transition_clause.
    def exitTransition_clause(self, ctx:XLanguageParser.Transition_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#receiveAIOT_clause.
    def enterReceiveAIOT_clause(self, ctx:XLanguageParser.ReceiveAIOT_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#receiveAIOT_clause.
    def exitReceiveAIOT_clause(self, ctx:XLanguageParser.ReceiveAIOT_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#sendAIOT_clause.
    def enterSendAIOT_clause(self, ctx:XLanguageParser.SendAIOT_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#sendAIOT_clause.
    def exitSendAIOT_clause(self, ctx:XLanguageParser.SendAIOT_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#agent_over.
    def enterAgent_over(self, ctx:XLanguageParser.Agent_overContext):
        pass

    # Exit a parse tree produced by XLanguageParser#agent_over.
    def exitAgent_over(self, ctx:XLanguageParser.Agent_overContext):
        pass


    # Enter a parse tree produced by XLanguageParser#statehold_clause.
    def enterStatehold_clause(self, ctx:XLanguageParser.Statehold_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#statehold_clause.
    def exitStatehold_clause(self, ctx:XLanguageParser.Statehold_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#when_goto_out_clause.
    def enterWhen_goto_out_clause(self, ctx:XLanguageParser.When_goto_out_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#when_goto_out_clause.
    def exitWhen_goto_out_clause(self, ctx:XLanguageParser.When_goto_out_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#out_with_satement.
    def enterOut_with_satement(self, ctx:XLanguageParser.Out_with_satementContext):
        pass

    # Exit a parse tree produced by XLanguageParser#out_with_satement.
    def exitOut_with_satement(self, ctx:XLanguageParser.Out_with_satementContext):
        pass


    # Enter a parse tree produced by XLanguageParser#when_receive_clause.
    def enterWhen_receive_clause(self, ctx:XLanguageParser.When_receive_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#when_receive_clause.
    def exitWhen_receive_clause(self, ctx:XLanguageParser.When_receive_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#when_entry_clause.
    def enterWhen_entry_clause(self, ctx:XLanguageParser.When_entry_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#when_entry_clause.
    def exitWhen_entry_clause(self, ctx:XLanguageParser.When_entry_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#catch_clause.
    def enterCatch_clause(self, ctx:XLanguageParser.Catch_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#catch_clause.
    def exitCatch_clause(self, ctx:XLanguageParser.Catch_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#expression.
    def enterExpression(self, ctx:XLanguageParser.ExpressionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#expression.
    def exitExpression(self, ctx:XLanguageParser.ExpressionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#colon_literal.
    def enterColon_literal(self, ctx:XLanguageParser.Colon_literalContext):
        pass

    # Exit a parse tree produced by XLanguageParser#colon_literal.
    def exitColon_literal(self, ctx:XLanguageParser.Colon_literalContext):
        pass


    # Enter a parse tree produced by XLanguageParser#logical_expression.
    def enterLogical_expression(self, ctx:XLanguageParser.Logical_expressionContext):
        pass

    # Exit a parse tree produced by XLanguageParser#logical_expression.
    def exitLogical_expression(self, ctx:XLanguageParser.Logical_expressionContext):
        pass


    # Enter a parse tree produced by XLanguageParser#logical_term.
    def enterLogical_term(self, ctx:XLanguageParser.Logical_termContext):
        pass

    # Exit a parse tree produced by XLanguageParser#logical_term.
    def exitLogical_term(self, ctx:XLanguageParser.Logical_termContext):
        pass


    # Enter a parse tree produced by XLanguageParser#logical_factor.
    def enterLogical_factor(self, ctx:XLanguageParser.Logical_factorContext):
        pass

    # Exit a parse tree produced by XLanguageParser#logical_factor.
    def exitLogical_factor(self, ctx:XLanguageParser.Logical_factorContext):
        pass


    # Enter a parse tree produced by XLanguageParser#relation.
    def enterRelation(self, ctx:XLanguageParser.RelationContext):
        pass

    # Exit a parse tree produced by XLanguageParser#relation.
    def exitRelation(self, ctx:XLanguageParser.RelationContext):
        pass


    # Enter a parse tree produced by XLanguageParser#relational_operator.
    def enterRelational_operator(self, ctx:XLanguageParser.Relational_operatorContext):
        pass

    # Exit a parse tree produced by XLanguageParser#relational_operator.
    def exitRelational_operator(self, ctx:XLanguageParser.Relational_operatorContext):
        pass


    # Enter a parse tree produced by XLanguageParser#front_arithmetic.
    def enterFront_arithmetic(self, ctx:XLanguageParser.Front_arithmeticContext):
        pass

    # Exit a parse tree produced by XLanguageParser#front_arithmetic.
    def exitFront_arithmetic(self, ctx:XLanguageParser.Front_arithmeticContext):
        pass


    # Enter a parse tree produced by XLanguageParser#regular_arithmetic.
    def enterRegular_arithmetic(self, ctx:XLanguageParser.Regular_arithmeticContext):
        pass

    # Exit a parse tree produced by XLanguageParser#regular_arithmetic.
    def exitRegular_arithmetic(self, ctx:XLanguageParser.Regular_arithmeticContext):
        pass


    # Enter a parse tree produced by XLanguageParser#add_operator.
    def enterAdd_operator(self, ctx:XLanguageParser.Add_operatorContext):
        pass

    # Exit a parse tree produced by XLanguageParser#add_operator.
    def exitAdd_operator(self, ctx:XLanguageParser.Add_operatorContext):
        pass


    # Enter a parse tree produced by XLanguageParser#term.
    def enterTerm(self, ctx:XLanguageParser.TermContext):
        pass

    # Exit a parse tree produced by XLanguageParser#term.
    def exitTerm(self, ctx:XLanguageParser.TermContext):
        pass


    # Enter a parse tree produced by XLanguageParser#mul_operator.
    def enterMul_operator(self, ctx:XLanguageParser.Mul_operatorContext):
        pass

    # Exit a parse tree produced by XLanguageParser#mul_operator.
    def exitMul_operator(self, ctx:XLanguageParser.Mul_operatorContext):
        pass


    # Enter a parse tree produced by XLanguageParser#factor.
    def enterFactor(self, ctx:XLanguageParser.FactorContext):
        pass

    # Exit a parse tree produced by XLanguageParser#factor.
    def exitFactor(self, ctx:XLanguageParser.FactorContext):
        pass


    # Enter a parse tree produced by XLanguageParser#index_operator.
    def enterIndex_operator(self, ctx:XLanguageParser.Index_operatorContext):
        pass

    # Exit a parse tree produced by XLanguageParser#index_operator.
    def exitIndex_operator(self, ctx:XLanguageParser.Index_operatorContext):
        pass


    # Enter a parse tree produced by XLanguageParser#primary.
    def enterPrimary(self, ctx:XLanguageParser.PrimaryContext):
        pass

    # Exit a parse tree produced by XLanguageParser#primary.
    def exitPrimary(self, ctx:XLanguageParser.PrimaryContext):
        pass


    # Enter a parse tree produced by XLanguageParser#bracket_exp.
    def enterBracket_exp(self, ctx:XLanguageParser.Bracket_expContext):
        pass

    # Exit a parse tree produced by XLanguageParser#bracket_exp.
    def exitBracket_exp(self, ctx:XLanguageParser.Bracket_expContext):
        pass


    # Enter a parse tree produced by XLanguageParser#name.
    def enterName(self, ctx:XLanguageParser.NameContext):
        pass

    # Exit a parse tree produced by XLanguageParser#name.
    def exitName(self, ctx:XLanguageParser.NameContext):
        pass


    # Enter a parse tree produced by XLanguageParser#infinite_clause.
    def enterInfinite_clause(self, ctx:XLanguageParser.Infinite_clauseContext):
        pass

    # Exit a parse tree produced by XLanguageParser#infinite_clause.
    def exitInfinite_clause(self, ctx:XLanguageParser.Infinite_clauseContext):
        pass


    # Enter a parse tree produced by XLanguageParser#type_specifier.
    def enterType_specifier(self, ctx:XLanguageParser.Type_specifierContext):
        pass

    # Exit a parse tree produced by XLanguageParser#type_specifier.
    def exitType_specifier(self, ctx:XLanguageParser.Type_specifierContext):
        pass


    # Enter a parse tree produced by XLanguageParser#list_type.
    def enterList_type(self, ctx:XLanguageParser.List_typeContext):
        pass

    # Exit a parse tree produced by XLanguageParser#list_type.
    def exitList_type(self, ctx:XLanguageParser.List_typeContext):
        pass


    # Enter a parse tree produced by XLanguageParser#map_type.
    def enterMap_type(self, ctx:XLanguageParser.Map_typeContext):
        pass

    # Exit a parse tree produced by XLanguageParser#map_type.
    def exitMap_type(self, ctx:XLanguageParser.Map_typeContext):
        pass


    # Enter a parse tree produced by XLanguageParser#array_literal.
    def enterArray_literal(self, ctx:XLanguageParser.Array_literalContext):
        pass

    # Exit a parse tree produced by XLanguageParser#array_literal.
    def exitArray_literal(self, ctx:XLanguageParser.Array_literalContext):
        pass


    # Enter a parse tree produced by XLanguageParser#string_literal.
    def enterString_literal(self, ctx:XLanguageParser.String_literalContext):
        pass

    # Exit a parse tree produced by XLanguageParser#string_literal.
    def exitString_literal(self, ctx:XLanguageParser.String_literalContext):
        pass


    # Enter a parse tree produced by XLanguageParser#real_literal.
    def enterReal_literal(self, ctx:XLanguageParser.Real_literalContext):
        pass

    # Exit a parse tree produced by XLanguageParser#real_literal.
    def exitReal_literal(self, ctx:XLanguageParser.Real_literalContext):
        pass


    # Enter a parse tree produced by XLanguageParser#interger_literal.
    def enterInterger_literal(self, ctx:XLanguageParser.Interger_literalContext):
        pass

    # Exit a parse tree produced by XLanguageParser#interger_literal.
    def exitInterger_literal(self, ctx:XLanguageParser.Interger_literalContext):
        pass


    # Enter a parse tree produced by XLanguageParser#bool_literal.
    def enterBool_literal(self, ctx:XLanguageParser.Bool_literalContext):
        pass

    # Exit a parse tree produced by XLanguageParser#bool_literal.
    def exitBool_literal(self, ctx:XLanguageParser.Bool_literalContext):
        pass


    # Enter a parse tree produced by XLanguageParser#list_literal.
    def enterList_literal(self, ctx:XLanguageParser.List_literalContext):
        pass

    # Exit a parse tree produced by XLanguageParser#list_literal.
    def exitList_literal(self, ctx:XLanguageParser.List_literalContext):
        pass


    # Enter a parse tree produced by XLanguageParser#list_args.
    def enterList_args(self, ctx:XLanguageParser.List_argsContext):
        pass

    # Exit a parse tree produced by XLanguageParser#list_args.
    def exitList_args(self, ctx:XLanguageParser.List_argsContext):
        pass


    # Enter a parse tree produced by XLanguageParser#map_literal.
    def enterMap_literal(self, ctx:XLanguageParser.Map_literalContext):
        pass

    # Exit a parse tree produced by XLanguageParser#map_literal.
    def exitMap_literal(self, ctx:XLanguageParser.Map_literalContext):
        pass


    # Enter a parse tree produced by XLanguageParser#map_args.
    def enterMap_args(self, ctx:XLanguageParser.Map_argsContext):
        pass

    # Exit a parse tree produced by XLanguageParser#map_args.
    def exitMap_args(self, ctx:XLanguageParser.Map_argsContext):
        pass


    # Enter a parse tree produced by XLanguageParser#empty_args.
    def enterEmpty_args(self, ctx:XLanguageParser.Empty_argsContext):
        pass

    # Exit a parse tree produced by XLanguageParser#empty_args.
    def exitEmpty_args(self, ctx:XLanguageParser.Empty_argsContext):
        pass


    # Enter a parse tree produced by XLanguageParser#function_call.
    def enterFunction_call(self, ctx:XLanguageParser.Function_callContext):
        pass

    # Exit a parse tree produced by XLanguageParser#function_call.
    def exitFunction_call(self, ctx:XLanguageParser.Function_callContext):
        pass


    # Enter a parse tree produced by XLanguageParser#component_reference.
    def enterComponent_reference(self, ctx:XLanguageParser.Component_referenceContext):
        pass

    # Exit a parse tree produced by XLanguageParser#component_reference.
    def exitComponent_reference(self, ctx:XLanguageParser.Component_referenceContext):
        pass


    # Enter a parse tree produced by XLanguageParser#component_reference_args.
    def enterComponent_reference_args(self, ctx:XLanguageParser.Component_reference_argsContext):
        pass

    # Exit a parse tree produced by XLanguageParser#component_reference_args.
    def exitComponent_reference_args(self, ctx:XLanguageParser.Component_reference_argsContext):
        pass


    # Enter a parse tree produced by XLanguageParser#function_call_args.
    def enterFunction_call_args(self, ctx:XLanguageParser.Function_call_argsContext):
        pass

    # Exit a parse tree produced by XLanguageParser#function_call_args.
    def exitFunction_call_args(self, ctx:XLanguageParser.Function_call_argsContext):
        pass


    # Enter a parse tree produced by XLanguageParser#function_arguments.
    def enterFunction_arguments(self, ctx:XLanguageParser.Function_argumentsContext):
        pass

    # Exit a parse tree produced by XLanguageParser#function_arguments.
    def exitFunction_arguments(self, ctx:XLanguageParser.Function_argumentsContext):
        pass


    # Enter a parse tree produced by XLanguageParser#array_arguments.
    def enterArray_arguments(self, ctx:XLanguageParser.Array_argumentsContext):
        pass

    # Exit a parse tree produced by XLanguageParser#array_arguments.
    def exitArray_arguments(self, ctx:XLanguageParser.Array_argumentsContext):
        pass


    # Enter a parse tree produced by XLanguageParser#named_arguments.
    def enterNamed_arguments(self, ctx:XLanguageParser.Named_argumentsContext):
        pass

    # Exit a parse tree produced by XLanguageParser#named_arguments.
    def exitNamed_arguments(self, ctx:XLanguageParser.Named_argumentsContext):
        pass


    # Enter a parse tree produced by XLanguageParser#named_argument.
    def enterNamed_argument(self, ctx:XLanguageParser.Named_argumentContext):
        pass

    # Exit a parse tree produced by XLanguageParser#named_argument.
    def exitNamed_argument(self, ctx:XLanguageParser.Named_argumentContext):
        pass


    # Enter a parse tree produced by XLanguageParser#output_expression_list.
    def enterOutput_expression_list(self, ctx:XLanguageParser.Output_expression_listContext):
        pass

    # Exit a parse tree produced by XLanguageParser#output_expression_list.
    def exitOutput_expression_list(self, ctx:XLanguageParser.Output_expression_listContext):
        pass


    # Enter a parse tree produced by XLanguageParser#array_subscripts.
    def enterArray_subscripts(self, ctx:XLanguageParser.Array_subscriptsContext):
        pass

    # Exit a parse tree produced by XLanguageParser#array_subscripts.
    def exitArray_subscripts(self, ctx:XLanguageParser.Array_subscriptsContext):
        pass


    # Enter a parse tree produced by XLanguageParser#subscript.
    def enterSubscript(self, ctx:XLanguageParser.SubscriptContext):
        pass

    # Exit a parse tree produced by XLanguageParser#subscript.
    def exitSubscript(self, ctx:XLanguageParser.SubscriptContext):
        pass


    # Enter a parse tree produced by XLanguageParser#select_all.
    def enterSelect_all(self, ctx:XLanguageParser.Select_allContext):
        pass

    # Exit a parse tree produced by XLanguageParser#select_all.
    def exitSelect_all(self, ctx:XLanguageParser.Select_allContext):
        pass



del XLanguageParser