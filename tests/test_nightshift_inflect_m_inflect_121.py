from textblob.en.inflect import plural_rules, pluralize


def _irregular_rule(suffix, inflection):
    return next(
        rule
        for rule in plural_rules[5]
        if rule[0].pattern == suffix and rule[1] == inflection
    )


def test_ose_rule_applies_in_non_classical_mode():
    # plural_rules[4] line 125: the -ose rule is not classical-only.
    assert pluralize("glucose", classical=False) == "glucose"


def test_brethren_is_classical_only():
    # plural_rules[5] line 133: brother -> brethren is classical-only.
    assert pluralize("brother", classical=False) == "brothers"


def test_kine_is_classical_only():
    # plural_rules[5] line 137: cow -> kine is classical-only.
    assert pluralize("cow", classical=False) == "cows"


def test_genera_rule_applies_in_non_classical_mode():
    # plural_rules[5] line 141: genus -> genera is not classical-only.
    assert pluralize("genus", classical=False) == "genera"


def test_money_rule_remains_classical():
    # plural_rules[5] line 145: money -> monies is classical-only.
    # Its output is identical to the later y -> ies rule in either mode, so
    # the rule's classical flag is the observable distinction.
    assert _irregular_rule("money$", "monies")[3] is True


def test_opuses_rule_applies_in_non_classical_mode():
    # plural_rules[5] line 149: opus -> opera is classical-only, while the
    # following opus -> opuses rule is not.
    assert pluralize("opus", classical=False) == "opuses"


def test_penises_rule_applies_in_non_classical_mode():
    # plural_rules[5] line 153: penis -> penises is not classical-only.
    assert pluralize("penis", classical=False) == "penises"


def test_trilbys_rule_applies_in_non_classical_mode():
    # plural_rules[5] line 157: trilby -> trilbys is not classical-only.
    assert pluralize("trilby", classical=False) == "trilbys"
