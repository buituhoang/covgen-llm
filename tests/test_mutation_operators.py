import ast

from covgen.io import SUBJECT
from covgen.mutation import generate_mutants


def test_boolean_literals_flip_without_treating_them_as_integers():
    source = 'def eligible():\n    return True\n'
    mutants = generate_mutants(source)
    boolean = [m for m in mutants if m["operator"] == "BooleanLiteral"]
    assert len(boolean) == 1
    namespace = {}
    exec(boolean[0]["source"], namespace)
    assert namespace["eligible"]() is False
    assert not any(m["operator"] == "IntegerBoundary" for m in mutants)


def test_statement_deletion_handles_assignments_returns_calls_and_multiline_unicode():
    source = ('def total():\n    "docstring"\n    label = "é"; enabled = False\n'
              '    value = (\n        1 + 2\n    )\n    print(label)\n    return value\n')
    mutants = generate_mutants(source)
    deletion = [m for m in mutants if m["operator"] == "StatementDeletion"]
    assert len(deletion) == 5
    for mutant in mutants:
        compile(mutant["source"], '<mutant>', 'exec')
        assert len(mutant["source"].splitlines()) == len(source.splitlines())
    assert all('"docstring"' in m["source"] for m in deletion)
    assert any('pass; enabled = False' in m["source"] for m in deletion)
    assert any('label = "é"; pass' in m["source"] for m in deletion)


def test_current_subject_has_no_boolean_literal_sites_and_broader_deletions():
    source = SUBJECT.read_text()
    assert not any(isinstance(node, ast.Constant) and type(node.value) is bool
                   for node in ast.walk(ast.parse(source)))
    mutants = generate_mutants(source)
    assert not any(m["operator"] == "BooleanLiteral" for m in mutants)
    deletion = [m for m in mutants if m["operator"] == "StatementDeletion"]
    assert len(deletion) > 4
    assert any(m["original"].startswith('return ') for m in deletion)
    assert any(m["original"].startswith('raise ') for m in deletion)
