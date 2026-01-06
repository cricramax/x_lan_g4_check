# validator.py
import sys
from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener

# 尝试导入生成的文件，如果不存在则报错
try:
    from X_lang_G4.XLanguageLexer import XLanguageLexer
    from X_lang_G4.XLanguageParser import XLanguageParser
    ANTLR_AVAILABLE = True
except ImportError:
    ANTLR_AVAILABLE = False

class SyntaxErrorListener(ErrorListener):
    def __init__(self):
        super(SyntaxErrorListener, self).__init__()
        self.errors = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors.append(f"Line {line}:{column} - {msg}")

class XCodeValidator:
    def validate(self, code_content: str) -> dict:
        if not ANTLR_AVAILABLE:
            return {"is_valid": False, "errors": ["找不到 ANTLR 生成文件。请先运行 java -jar ..."]}

        input_stream = InputStream(code_content)
        lexer = XLanguageLexer(input_stream)
        lexer.removeErrorListeners()
        lexer_err = SyntaxErrorListener()
        lexer.addErrorListener(lexer_err)
        
        stream = CommonTokenStream(lexer)
        parser = XLanguageParser(stream)
        parser.removeErrorListeners()
        parser_err = SyntaxErrorListener()
        parser.addErrorListener(parser_err)
        
        # 根据你的 .g4，根节点应该是 stored_definition
        try:
            tree = parser.stored_definition()
        except Exception as e:
            return {"is_valid": False, "errors": [f"解析器崩溃: {str(e)}"]}

        all_errors = lexer_err.errors + parser_err.errors
        
        return {
            "is_valid": len(all_errors) == 0,
            "errors": all_errors
        }