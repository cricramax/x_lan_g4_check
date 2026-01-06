grammar XLanguage;

stored_definition
    : ('within' name ';')?//定义文件存储的位置，存储在哪一个文件夹
    (('final')? class_definition)*
    ;
    
class_definition
    : ('encapsuate')?  class_prefixes class_specifier
    ;

class_prefixes //在语言中能够定义的模型的类型
    : ('partial')?  ('class'|'continuous'|'discrete'|'couple'|'block'|'connector'|'enum'|'record'|'function'|'agent'|'MDO')     
    ;//2024.12.18添加MDO优化类


class_specifier //类的定义。每一个类必须包括一个bdd部分
    : IDENT  bdd_section  composition* 'end'';'
    | enumeration_definition//这里enum比较特殊，选择了特殊的定义方式
    ;

enumeration_definition//这里的每一个ident都需要进入到符号表里
    : IDENT'{'enum_list'}'
    ;

composition//组成类的不同部分
    : ibd_section
    | stm_section
    | par_section 
    | act_section 
    ;

bdd_section //对应于类的数据成员声明的部分，也可以包括类定义，必须要放在类定义最开始的部分，且每个类定义都必须包括这个部分
    :((import_clause 
    | import_as_clause
    | notation_part
    | optimizer_part
    | algorithm_part
    | mdo_part
    | extends_clause 
    | class_definition))*

    (parameter_part
    |port_section
    |part_section
    |value_section
    |plan_definition)* //智能体类可以在这个部分定义plan
    ;
//////////////////////////////////////////notation_part、optimizer_part、algorithm_part、mdo_part 是优化类新增加内容，以下
optimizer_part
    : 'optimizer:'  optimizer_type ';' 'end' ';'
    ;

optimizer_type
    : 'model center'
    | 'Isight'
    | 'UniXDE'
    ;

algorithm_part
    : 'algorithm:' algorithm_type ';' 'end' ';'
    ;

algorithm_type
    : 'PSO'
    | 'NSGA'
    | 'NSGA2'
    ;
//////////////////////上面部分没问题，下面这部分好像有问题
mdo_part
    : 'part:' (continuous_variable_section | discrete_variable_section | eq_constraint_section| ineq_constraint_section | optimization_objective_section)* 
    ;
//
continuous_variable_section 
    : 'continuous_variable' class_variable_name (variable_value_section_continuous | range_section_continuous)*'end' ';'
    ;
variable_value_section_continuous
    : 'variable' 'value:' (new_parameter_component_close ';')* 
    ;
range_section_continuous
    : 'range:' (new_parameter_component_close ';')* 
    ;
class_variable_name         
    : IDENT '.' IDENT
    ;
//
discrete_variable_section
    : 'discrete_variable' class_variable_name (variable_value_section_discrete | range_section_discrete)*'end' ';'
    ;
variable_value_section_discrete
    : 'variable' 'value:' (new_parameter_component_close ';')* 
    ;
range_section_discrete
    : 'DIS_range:' (range_declaration_discrete)* 
    ;
range_declaration_discrete
    : type_specifier class_variable_name array_literal '=' list_literal ';'
    ;
//
eq_constraint_section
    : 'Eq_constraint' class_variable_name (constraint_value_section | scale_factor_section | weight_factor_section)* 'end' ';'
    ;
constraint_value_section
    : 'constraint value:' (constraint_parameter )* 
    ;
constraint_parameter
    : type_specifier class_variable_name '=' expression ';';
scale_factor_section
    : 'scale factor:' (new_parameter_component_close ';')*
    ;
weight_factor_section
    : 'weight factor:'(new_parameter_component_close ';')*
    ;
//
ineq_constraint_section
    : 'Ineq_constraint' class_variable_name (ineq_range_section | scale_factor_section | weight_factor_section)*'end' ';'
    ;
ineq_range_section
    : 'range:' (new_parameter_component_close ';')* 
    ;
//
optimization_objective_section
    : 'Optimization_objective' class_variable_name (direction_section | scale_factor_section_opt | weight_factor_section_opt)*'end' ';'
    ;
direction_section
    : 'direction:' type_specifier ('true'|'false') ';'
    ;
scale_factor_section_opt
    : 'scale factor:' ('real sf' '=' expression ';')*
    ;
weight_factor_section_opt
    : 'weight factor:'('real wf' '=' expression ';')*
    ;
//////////////////////




//////////////////////////////////////////////////////////////////////////2024.12.18增加，优化类MDO，以上



//下面的三个部分分别定义的就是公共部分，保护部分和接口部分：其中接口部分定义的是模型的端口

//part_section
//    :'part:'(component_clause';')*
//    ;
////////////////////////
part_section
    : 'part:' (component_clause ';')* 
    ;


value_section
    :'value:'(component_clause';')*
    ;

port_section
    :'port:'(port_component_clause)*;
port_component_clause
    : (port_prefix)? is_flow? type_specifier  component_list';'
    ;
is_flow
    :'flow'
    ;
port_prefix //端口前缀
    :'input'            #input
    |'output'           #output
    |'event''input'      #event_input
    |'event''output'     #event_output
    ;
plan_definition
    :'plan' IDENT bdd_section//plan递归包含bdd部分
    act_section
    'end'';'
    ;


//ibd部分定义
//ibd_section
//    :'connection:'(connect_clause';')*//这里定义的只有连接方程，
//    ;
///////////////////////
ibd_section
    : 'connection:' (connect_clause ';')* 
    ;
///////////////////树优相关，增加notation



//状态机部分定义
stm_section
    :'state:' (state_definition)*
    ;
//参数图部分定义，这个部分和ibd部分将会一起负责定义连接
par_section 
    :is_initial? 'equation:' (equation ';')* //这个部分定义除了连接方程之外的所有方程，比如
    ;
is_initial
    :'initial'
    ;
//这个部分定义活动图，也就是函数中过程行为的定义
act_section 
    :'action:' (statement';')*
    ;

/*
*22年1月25日修改 谢堃钰 添加复合状态
 */
state_definition //状态定义
    : is_initial 'state' IDENT  (state_statement|state_definition)*  'end'';'                                                    #initial_state_definition
    | 'state' IDENT  (state_statement|state_definition)*  'end'';'                                                              #noninitial_state_definition
    | 'state' IDENT  catch_clause  ((when_receive_clause';')|(when_statement';'))* 'end'';'                    #equation_state_definition 
    ;
state_statement //状态定义部分对应的语句
    :(when_entry_clause
    | when_receive_clause
    | when_goto_out_clause)';'
    ;

enum_list 
    : IDENT ( ',' IDENT )*
    ;


component_list 
    : component_declaration ( ','component_declaration)*
    ;

component_declaration //组件声明
    : IDENT (array_subscripts)? (modification)?
    ;

modification//调用构造函数时添加类初始化所需的参数
    : class_modification
    | '=' initializer
    ;

initializer //初始化，包括表达式初始化以及数组的初始化
    : array_literal            #array_initializer
    | expression               #expression_initializer
    ;

class_modification 
    : '(' (argument_list )? ')' 
    ;
argument_list 
    : argument (',' argument)*
    ;
argument
    : (name  modification?)|expression
    ;

//import_clause
//    : 'import' (IDENT '=' name | name ('.' ( '*' | '{' import_list '}' ) )? )';'
//    ;
//////////////////////////////////......................................///////////////////////////////////
import_clause
    : 'import' (IDENT '=' name | name ('.' ( '*' | '{' import_list '}' ) )? ) ';'
    | 'notation' ':' notation_part* // 允许import部分支持notation的子属部分
    ;   
notation_part
    : 'notation' ':' (import_clause | (connect_clause';')+ | part_section |(component_clause';')+)* 
    ;










///////////////////////////....................................////////////////////////树优相关，增加notation

import_as_clause
    : 'import' name  'as'  IDENT';'
    ;

import_list //导入列表，也就是需要导入的文件的具体的地址
    : IDENT (',' IDENT)* 
    ;

extends_clause //继承规则，在class_modification部分对父类的一些参数进行修改
    : 'extends' name (class_modification)? ';'
    ;

component_clause//组件声明的规则，只能出现在BDD部分R
    :'replaceable'? type_prefix type_specifier component_list 
    ;
parameter_component_clause
    :'parameter' type_specifier component_list
    ;
new_parameter_component_close
    :type_specifier component_list
    ;
parameter_part
    :'parameter'':'(new_parameter_component_close ';')*
    ;
type_prefix //类型前缀
    : is_flow? (is_discrete | is_constant)?
    ;
is_discrete
    :'discrete';
is_constant
    :'constant';

/*定义特殊函数 */

//这个也就是一个函数，没有必要单独提出来，为了便于提取出合适的信息
receive_clause
    :'receive('component_reference')'//需要添加多个receive的规则，不只是一个，需要能够在同时接受多个端口的规则
    | 'receive('expression(','expression)*')'
    ;
//这个也就是一个函数，没有必要单独提出来，为了便于提取出合适的信息
send_clause
    :'send''('(component_reference (','expression)?)?')'
    //|'send''('component_reference','component_reference')'
    ;
timeover_clouse
    :'timeover''('')'
    ;
connect_clause
    : 'connect' '(' component_reference ',' component_reference ')' 
    ;

//statement和equation定义
//方程定义
equation 
    : simple_equation      
    | if_equation     
    | for_equation   
    | when_receive_equation  
    | when_equation  
    | send_equation
    ;
send_equation
    : 'send''('(component_reference (','expression)?)?')'
    ;

simple_equation
    : expression '=' expression
    ;
if_equation 
    : 'if' expression 'then'  (equation ';' )* (elseif_equation)*  (else_equation)?  'end'
    ;
elseif_equation
    : 'elseif' expression 'then'  (equation ';' )* 
    ;
else_equation
    : 'else' (equation ';' )*
    ;
for_equation 
    : 'for' for_index 'loop'   (equation ';' )*   'end'
    ;
for_index
    : IDENT ('in' expression )? 
    ;
when_equation 
    : 'when' expression 'then'    (equation ';')*   (elsewhen_equation)*  
    (out_with_equation)? //如果没有out语句表明没有输出
     'end'
    ;
out_with_equation
    :'out' (send_equation ';')*
    ;
elsewhen_equation
    :'elsewhen' expression 'then'   (equation ';')* 
    (out_with_equation)? //如果没有out语句表明没有输出
    ;
when_receive_equation
    : 'when' receive_clause 'then'(equation ';')* 
    (out_with_equation)? //如果没有out语句表明没有输出
    'end'
    ;   

//statement定义
statement 
    : send_clause//智能体中的send规则
    | simple_statement
    | function_call 
    | break_statement
    | continue_statement
    | return_statement
    | if_statement     
    | for_statement   
    | while_statement     
    | when_statement 
    | statehold_clause
    | run_statement
    | agentover_statement
    | transition_clause
    | receiveAIOT_clause//2023.6.25TYR修改，增加了这句话和下面一句话
    | sendAIOT_clause//
    ;
simple_statement
    : component_reference '=' expression 
    | '('output_expression_list')' '=' function_call
    ;
break_statement
    :'break'
    ;
continue_statement
    :'continue'
    ;
run_statement
    : 'run''('component_reference (','component_reference)*')'
    ;
agentover_statement
    : 'agentover'
    ;
return_statement
    :'return'
    ;
if_statement 
    : 'if' expression 'then' (statement ';')* (elseif_statement)*  ( else_statement)?   'end'
    ;
elseif_statement
    :'elseif' expression 'then'  (statement ';')*
    ;
else_statement
    :'else'(statement ';')*
    ;
for_statement 
    : 'for' for_index 'loop'   (statement ';' )*   'end'
    ;
while_statement 
    : 'while' expression 'loop'    (statement ';')*   'end'
    ;
when_statement 
    : 'when' expression 'then'  (statement ';')*  (elsewhen_statement)*   'end'
    ;
elsewhen_statement
    : 'elsewhen' expression 'then' (statement ';')* 
    ;  
transition_clause
    : 'transition' '('IDENT')'
    ;

receiveAIOT_clause
    : 'receiveAIOT' '('')'
    ;//2023.6.25 TYR新增
sendAIOT_clause
    : 'sendAIOT' '('STRING')'
    ;//2023.6.25 TYR新增

agent_over
    :'agentover' '('')'
    ;
statehold_clause
    : 'statehold' '('expression')'
    ;
when_goto_out_clause
    : 'when'timeover_clouse'then'
      (statement ';')*
     // (transition_clause';')?//如果没有转移语句默认不进行状态转移
      (out_with_satement)? //如果没有out语句表明没有输出
      'end'
    ;
out_with_satement
    :'out' (statement ';')*
    ;
when_receive_clause
    : 'when' receive_clause 'then'(statement ';')*   
     (out_with_satement)? //如果没有out语句表明没有输出
     'end'
    ;
when_entry_clause
    :'when''entry''('')' 'then' statehold_clause ';' (statement';')* 'end'
    ;
catch_clause
    :
      'catch'  (simple_statement';')*//可能会在之后由方程定义
      'equation' (equation';')* 'end'';'

    ;

//表达式定义
expression 
    :logical_expression 
    |colon_literal
    |receive_clause
    ;
colon_literal //逗号表达式，begin:step:end ,可用于初始化等差数组
    : logical_expression ':' logical_expression
    | logical_expression ':' logical_expression ':' logical_expression
    ;
logical_expression //逻辑表达式，优先级最低，默认or的优先级低于and的优先级
    : logical_term ('or' logical_expression)?
    ;
logical_term   //and表达式
    : logical_factor('and' logical_term)?
    ;
logical_factor //not表达式
    : ('not')? relation 
    ;

relation  //比较表达式
    : arithmetic_expression (relational_operator arithmetic_expression)? 
    ;
relational_operator //比较运算符
    : '<'| '<=' | '>' | '>=' | '==' |'!='
    ;
    
arithmetic_expression //加减运算
    : add_operator arithmetic_expression                    #front_arithmetic
    | term (add_operator arithmetic_expression)?            #regular_arithmetic
    ;
add_operator //.+和.-表示数组矩阵运算
    : '+' |'-'| '.+' | '.-' 
    ;

term //乘除运算
    : factor (mul_operator term)?
    ;

mul_operator //.*和./表示数组矩阵等运算,还有求余数运算
    : '*' | '/'|'%' | '.*' | './' 
    ;

factor //表示指数运算
    : primary (index_operator primary)?
    ;
index_operator
    :'^' | '.^'
    ;

primary //定义最基本的运算单元，整数等
    : bracket_exp  //这个的优先级在output_list之上
    | interger_literal
    | real_literal
    | bool_literal
    | string_literal
    | list_literal
    | map_literal
    | component_reference  
    //| component_inistant
    | function_call
    | '(' output_expression_list ')'
    | array_literal
    | infinite_clause  //表示无穷大数值
    ;
bracket_exp
    :'('expression')'
    ;
name  //这个是面向对象编程时，使用的标识符，使用·表示这个对象的成员
    : IDENT ('.' IDENT)* 
    ;
infinite_clause
    :'infinite'
    ;
type_specifier //指定类型，主要问题在于这个类型可能会保存在其他的类中
    :('.')? name 
    |list_type
    |map_type

    ;
list_type
    :'list<'type_specifier'>'
    ;
map_type
    :'map<'type_specifier','type_specifier'>'
    ;
array_literal
    :'[' array_arguments ']' 
    ;
string_literal
    :STRING;
real_literal
    : UNSIGNED_NUMBER
    | NUMBER
    ;
interger_literal
    : UNSIGNED_INTEGER
    ;
bool_literal
    :'true'
    |'false'
    ;
list_literal//列表
    :empty_args|('{'list_args'}')
    ;
list_args
    : expression(','expression)*
    ;
map_literal//键值对
    :empty_args|('{'map_args(','map_args)*'}')
    ;
map_args
    :'{'expression':'expression'}'
    ;
empty_args
    :'{''}'
    ;
function_call//特殊函数仅包括der函数，还有intg（TYR 2024.5.15修改）
    :(component_reference | 'der'|'pre'|'intg' ) function_call_args 
    ;
/*component_inistant
    //弃用该规则，必要时使用构造函数；
    :type_specifier'{'expression (','expression)*'}'
    ;
*/

component_reference 
    : '.'?  component_reference_args
    ;
component_reference_args
    : IDENT (array_subscripts)?('.'component_reference_args)?
    ;

function_call_args 
    :'(' (function_arguments)? ')' 
    ;
function_arguments 
    : expression (',' expression)*  
    | named_arguments 
    ;
array_arguments 
    : expression (',' expression)*
    ;
named_arguments
    : named_argument (',' named_argument)*
    ;
named_argument
    : IDENT '=' expression 
    ;



output_expression_list
    : (expression)? (',' (expression)? )*  
    ;

array_subscripts
    : '[' subscript (',' subscript)* ']' 
    ;

subscript 
    : select_all
    | expression 
    ;
select_all
    :':'
    ;


//LEXER

IDENT: NONDIGIT(DIGIT|NONDIGIT)*;//变量标识符
fragment
NONDIGIT:'a'..'z'|'A'..'Z'|'_';

UNSIGNED_INTEGER: DIGIT+;//正整数


//INTEGER:'-'? DIGIT+;//整数

UNSIGNED_NUMBER //正实数
    : UNSIGNED_INTEGER EXP            
    | UNSIGNED_INTEGER '.' [0-9]+ EXP?                
    ;

NUMBER //实数
    : /*'-'?*/ UNSIGNED_INTEGER EXP            
    | /*'-'?*/ UNSIGNED_INTEGER '.' [0-9]+ EXP?                
    ;

DIGIT:'0'..'9'; 

EXP //以十为底的指数
    : ('E' | 'e') ('+' | '-')? UNSIGNED_INTEGER ; 

STRING//字符串数据类型
    :  '"'.*? /*( EscapeSequence | ~('\\'|'"') )**/ '"'
    ;
fragment
EscapeSequence
    :  ('b'|'t'|'n'|'f'|'r')
    ;
COMMENT//注释
    :   '/*' .*? '*/'    -> channel(HIDDEN) // match anything between /* and */
    ;
COMMENT1//2023.6.25TYR修改，将//修改为#，2025改回//
    :  '//' .*?  '\n' -> channel(HIDDEN) 
    ;
WS: [ \t\r\n] -> channel(HIDDEN);