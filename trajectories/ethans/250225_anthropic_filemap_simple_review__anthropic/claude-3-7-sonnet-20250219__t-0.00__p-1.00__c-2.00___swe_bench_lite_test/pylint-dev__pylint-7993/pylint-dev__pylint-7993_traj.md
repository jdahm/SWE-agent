# TRAJECTORY ANALYSIS

## Instance ID: pylint-dev__pylint-7993

## Problem Statement
```
Using custom braces in message template does not work
### Bug description

Have any list of errors:

On pylint 1.7 w/ python3.6 - I am able to use this as my message template
```
$ pylint test.py --msg-template='{{ "Category": "{category}" }}'
No config file found, using default configuration
************* Module [redacted].test
{ "Category": "convention" }
{ "Category": "error" }
{ "Category": "error" }
{ "Category": "convention" }
{ "Category": "convention" }
{ "Category": "convention" }
{ "Category": "error" }
```

However, on Python3.9 with Pylint 2.12.2, I get the following:
```
$ pylint test.py --msg-template='{{ "Category": "{category}" }}'
[redacted]/site-packages/pylint/reporters/text.py:206: UserWarning: Don't recognize the argument '{ "Category"' in the --msg-template. Are you sure it is supported on the current version of pylint?
  warnings.warn(
************* Module [redacted].test
" }
" }
" }
" }
" }
" }
```

Is this intentional or a bug?

### Configuration

_No response_

### Command used

```shell
pylint test.py --msg-template='{{ "Category": "{category}" }}'
```


### Pylint output

```shell
[redacted]/site-packages/pylint/reporters/text.py:206: UserWarning: Don't recognize the argument '{ "Category"' in the --msg-template. Are you sure it is supported on the current version of pylint?
  warnings.warn(
************* Module [redacted].test
" }
" }
" }
" }
" }
" }
```


### Expected behavior

Expect the dictionary to print out with `"Category"` as the key.

### Pylint version

```shell
Affected Version:
pylint 2.12.2
astroid 2.9.2
Python 3.9.9+ (heads/3.9-dirty:a2295a4, Dec 21 2021, 22:32:52) 
[GCC 4.8.5 20150623 (Red Hat 4.8.5-44)]


Previously working version:
No config file found, using default configuration
pylint 1.7.4, 
astroid 1.6.6
Python 3.6.8 (default, Nov 16 2020, 16:55:22) 
[GCC 4.8.5 20150623 (Red Hat 4.8.5-44)]
```


### OS / Environment

_No response_

### Additional dependencies

_No response_

```

## STEP 1

### RESPONSE
```
I'll help you implement the necessary changes to fix the issue with custom braces in message templates. Let's follow the steps you outlined.

## Step 1: Find and read relevant code

First, let's explore the repository structure to locate the relevant files:
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -v "__pycache__" | sort
```

### OBSERVATION
```
/testbed/doc/conf.py
/testbed/doc/data/messages/a/abstract-class-instantiated/bad.py
/testbed/doc/data/messages/a/abstract-class-instantiated/good.py
/testbed/doc/data/messages/a/abstract-method/bad.py
/testbed/doc/data/messages/a/abstract-method/good.py
/testbed/doc/data/messages/a/access-member-before-definition/bad.py
/testbed/doc/data/messages/a/access-member-before-definition/good.py
/testbed/doc/data/messages/a/anomalous-backslash-in-string/bad.py
/testbed/doc/data/messages/a/anomalous-backslash-in-string/good.py
/testbed/doc/data/messages/a/anomalous-unicode-escape-in-string/bad.py
/testbed/doc/data/messages/a/anomalous-unicode-escape-in-string/good.py
/testbed/doc/data/messages/a/arguments-differ/bad.py
/testbed/doc/data/messages/a/arguments-differ/good.py
/testbed/doc/data/messages/a/arguments-out-of-order/bad.py
/testbed/doc/data/messages/a/arguments-out-of-order/good.py
/testbed/doc/data/messages/a/arguments-renamed/bad.py
/testbed/doc/data/messages/a/arguments-renamed/good.py
/testbed/doc/data/messages/a/assert-on-string-literal/bad.py
/testbed/doc/data/messages/a/assert-on-string-literal/good.py
/testbed/doc/data/messages/a/assert-on-tuple/bad.py
/testbed/doc/data/messages/a/assert-on-tuple/good.py
/testbed/doc/data/messages/a/assigning-non-slot/bad.py
/testbed/doc/data/messages/a/assigning-non-slot/good.py
/testbed/doc/data/messages/a/assignment-from-no-return/bad.py
/testbed/doc/data/messages/a/assignment-from-no-return/good.py
/testbed/doc/data/messages/a/assignment-from-none/bad.py
/testbed/doc/data/messages/a/assignment-from-none/good.py
/testbed/doc/data/messages/a/astroid-error/good.py
/testbed/doc/data/messages/a/attribute-defined-outside-init/bad.py
/testbed/doc/data/messages/a/attribute-defined-outside-init/good.py
/testbed/doc/data/messages/a/await-outside-async/bad.py
/testbed/doc/data/messages/a/await-outside-async/good.py
/testbed/doc/data/messages/b/bad-builtin/bad.py
/testbed/doc/data/messages/b/bad-builtin/good.py
/testbed/doc/data/messages/b/bad-classmethod-argument/bad.py
/testbed/doc/data/messages/b/bad-classmethod-argument/good.py
/testbed/doc/data/messages/b/bad-configuration-section/good.py
/testbed/doc/data/messages/b/bad-docstring-quotes/bad.py
/testbed/doc/data/messages/b/bad-docstring-quotes/good.py
/testbed/doc/data/messages/b/bad-except-order/bad.py
/testbed/doc/data/messages/b/bad-except-order/good.py
/testbed/doc/data/messages/b/bad-exception-cause/bad.py
/testbed/doc/data/messages/b/bad-exception-cause/good.py
/testbed/doc/data/messages/b/bad-file-encoding/good.py
/testbed/doc/data/messages/b/bad-format-character/bad.py
/testbed/doc/data/messages/b/bad-format-character/good.py
/testbed/doc/data/messages/b/bad-format-string-key/good.py
/testbed/doc/data/messages/b/bad-format-string/bad.py
/testbed/doc/data/messages/b/bad-format-string/good.py
/testbed/doc/data/messages/b/bad-indentation/bad.py
/testbed/doc/data/messages/b/bad-indentation/good.py
/testbed/doc/data/messages/b/bad-inline-option/bad.py
/testbed/doc/data/messages/b/bad-inline-option/good.py
/testbed/doc/data/messages/b/bad-mcs-classmethod-argument/good.py
/testbed/doc/data/messages/b/bad-mcs-method-argument/good.py
/testbed/doc/data/messages/b/bad-open-mode/bad.py
/testbed/doc/data/messages/b/bad-open-mode/good.py
/testbed/doc/data/messages/b/bad-plugin-value/good.py
/testbed/doc/data/messages/b/bad-reversed-sequence/bad.py
/testbed/doc/data/messages/b/bad-reversed-sequence/good.py
/testbed/doc/data/messages/b/bad-staticmethod-argument/bad.py
/testbed/doc/data/messages/b/bad-staticmethod-argument/good.py
/testbed/doc/data/messages/b/bad-str-strip-call/bad.py
/testbed/doc/data/messages/b/bad-str-strip-call/good.py
/testbed/doc/data/messages/b/bad-string-format-type/bad.py
/testbed/doc/data/messages/b/bad-string-format-type/good.py
/testbed/doc/data/messages/b/bad-super-call/bad.py
/testbed/doc/data/messages/b/bad-super-call/good.py
/testbed/doc/data/messages/b/bad-thread-instantiation/good.py
/testbed/doc/data/messages/b/bare-except/bad.py
/testbed/doc/data/messages/b/bare-except/good.py
/testbed/doc/data/messages/b/bidirectional-unicode/good.py
/testbed/doc/data/messages/b/binary-op-exception/bad.py
/testbed/doc/data/messages/b/binary-op-exception/good.py
/testbed/doc/data/messages/b/boolean-datetime/good.py
/testbed/doc/data/messages/b/broad-except/bad.py
/testbed/doc/data/messages/b/broad-except/good.py
/testbed/doc/data/messages/b/broken-collections-callable/bad.py
/testbed/doc/data/messages/b/broken-collections-callable/good.py
/testbed/doc/data/messages/b/broken-noreturn/good.py
/testbed/doc/data/messages/c/c-extension-no-member/good.py
/testbed/doc/data/messages/c/catching-non-exception/bad.py
/testbed/doc/data/messages/c/catching-non-exception/good.py
/testbed/doc/data/messages/c/cell-var-from-loop/bad.py
/testbed/doc/data/messages/c/cell-var-from-loop/good.py
/testbed/doc/data/messages/c/chained-comparison/bad.py
/testbed/doc/data/messages/c/chained-comparison/good.py
/testbed/doc/data/messages/c/class-variable-slots-conflict/bad.py
/testbed/doc/data/messages/c/class-variable-slots-conflict/good.py
/testbed/doc/data/messages/c/compare-to-empty-string/bad.py
/testbed/doc/data/messages/c/compare-to-empty-string/good.py
/testbed/doc/data/messages/c/compare-to-zero/bad.py
/testbed/doc/data/messages/c/compare-to-zero/good.py
/testbed/doc/data/messages/c/comparison-of-constants/bad.py
/testbed/doc/data/messages/c/comparison-of-constants/good.py
/testbed/doc/data/messages/c/comparison-with-callable/bad.py
/testbed/doc/data/messages/c/comparison-with-callable/good.py
/testbed/doc/data/messages/c/comparison-with-itself/bad.py
/testbed/doc/data/messages/c/comparison-with-itself/good.py
/testbed/doc/data/messages/c/condition-evals-to-constant/good.py
/testbed/doc/data/messages/c/config-parse-error/good.py
/testbed/doc/data/messages/c/confusing-consecutive-elif/bad.py
/testbed/doc/data/messages/c/confusing-consecutive-elif/good.py
/testbed/doc/data/messages/c/confusing-with-statement/good.py
/testbed/doc/data/messages/c/consider-alternative-union-syntax/good.py
/testbed/doc/data/messages/c/consider-iterating-dictionary/bad.py
/testbed/doc/data/messages/c/consider-iterating-dictionary/good.py
/testbed/doc/data/messages/c/consider-merging-isinstance/bad.py
/testbed/doc/data/messages/c/consider-merging-isinstance/good.py
/testbed/doc/data/messages/c/consider-swap-variables/bad.py
/testbed/doc/data/messages/c/consider-swap-variables/good.py
/testbed/doc/data/messages/c/consider-ternary-expression/good.py
/testbed/doc/data/messages/c/consider-using-alias/good.py
/testbed/doc/data/messages/c/consider-using-any-or-all/bad.py
/testbed/doc/data/messages/c/consider-using-any-or-all/good.py
/testbed/doc/data/messages/c/consider-using-assignment-expr/good.py
/testbed/doc/data/messages/c/consider-using-dict-comprehension/bad.py
/testbed/doc/data/messages/c/consider-using-dict-comprehension/good.py
/testbed/doc/data/messages/c/consider-using-dict-items/bad.py
/testbed/doc/data/messages/c/consider-using-dict-items/good.py
/testbed/doc/data/messages/c/consider-using-enumerate/bad.py
/testbed/doc/data/messages/c/consider-using-enumerate/good.py
/testbed/doc/data/messages/c/consider-using-f-string/bad.py
/testbed/doc/data/messages/c/consider-using-f-string/good.py
/testbed/doc/data/messages/c/consider-using-from-import/bad.py
/testbed/doc/data/messages/c/consider-using-from-import/good.py
/testbed/doc/data/messages/c/consider-using-generator/bad.py
/testbed/doc/data/messages/c/consider-using-generator/good.py
/testbed/doc/data/messages/c/consider-using-get/bad.py
/testbed/doc/data/messages/c/consider-using-get/good.py
/testbed/doc/data/messages/c/consider-using-in/bad.py
/testbed/doc/data/messages/c/consider-using-in/good.py
/testbed/doc/data/messages/c/consider-using-join/bad.py
/testbed/doc/data/messages/c/consider-using-join/good.py
/testbed/doc/data/messages/c/consider-using-max-builtin/bad.py
/testbed/doc/data/messages/c/consider-using-max-builtin/good.py
/testbed/doc/data/messages/c/consider-using-min-builtin/bad.py
/testbed/doc/data/messages/c/consider-using-min-builtin/good.py
/testbed/doc/data/messages/c/consider-using-namedtuple-or-dataclass/good.py
/testbed/doc/data/messages/c/consider-using-set-comprehension/bad.py
/testbed/doc/data/messages/c/consider-using-set-comprehension/good.py
/testbed/doc/data/messages/c/consider-using-sys-exit/bad.py
/testbed/doc/data/messages/c/consider-using-sys-exit/good.py
/testbed/doc/data/messages/c/consider-using-ternary/good.py
/testbed/doc/data/messages/c/consider-using-tuple/bad.py
/testbed/doc/data/messages/c/consider-using-tuple/good.py
/testbed/doc/data/messages/c/consider-using-with/bad.py
/testbed/doc/data/messages/c/consider-using-with/good.py
/testbed/doc/data/messages/c/continue-in-finally/bad.py
/testbed/doc/data/messages/c/continue-in-finally/good.py
/testbed/doc/data/messages/c/cyclic-import/good.py
/testbed/doc/data/messages/d/dangerous-default-value/bad.py
/testbed/doc/data/messages/d/dangerous-default-value/good.py
/testbed/doc/data/messages/d/deprecated-argument/good.py
/testbed/doc/data/messages/d/deprecated-class/good.py
/testbed/doc/data/messages/d/deprecated-decorator/good.py
/testbed/doc/data/messages/d/deprecated-method/good.py
/testbed/doc/data/messages/d/deprecated-module/good.py
/testbed/doc/data/messages/d/deprecated-pragma/good.py
/testbed/doc/data/messages/d/deprecated-typing-alias/good.py
/testbed/doc/data/messages/d/dict-iter-missing-items/bad.py
/testbed/doc/data/messages/d/dict-iter-missing-items/good.py
/testbed/doc/data/messages/d/differing-param-doc/good.py
/testbed/doc/data/messages/d/differing-type-doc/good.py
/testbed/doc/data/messages/d/disallowed-name/good.py
/testbed/doc/data/messages/d/docstring-first-line-empty/good.py
/testbed/doc/data/messages/d/duplicate-argument-name/bad.py
/testbed/doc/data/messages/d/duplicate-argument-name/good.py
/testbed/doc/data/messages/d/duplicate-bases/bad.py
/testbed/doc/data/messages/d/duplicate-bases/good.py
/testbed/doc/data/messages/d/duplicate-code/good.py
/testbed/doc/data/messages/d/duplicate-except/bad.py
/testbed/doc/data/messages/d/duplicate-except/good.py
/testbed/doc/data/messages/d/duplicate-key/bad.py
/testbed/doc/data/messages/d/duplicate-key/good.py
/testbed/doc/data/messages/d/duplicate-string-formatting-argument/good.py
/testbed/doc/data/messages/d/duplicate-value/bad.py
/testbed/doc/data/messages/d/duplicate-value/good.py
/testbed/doc/data/messages/e/else-if-used/good.py
/testbed/doc/data/messages/e/empty-comment/bad.py
/testbed/doc/data/messages/e/empty-comment/good.py
/testbed/doc/data/messages/e/empty-docstring/bad.py
/testbed/doc/data/messages/e/empty-docstring/good.py
/testbed/doc/data/messages/e/eq-without-hash/good.py
/testbed/doc/data/messages/e/eval-used/bad.py
/testbed/doc/data/messages/e/eval-used/good.py
/testbed/doc/data/messages/e/exec-used/bad.py
/testbed/doc/data/messages/e/exec-used/good.py
/testbed/doc/data/messages/e/expression-not-assigned/bad.py
/testbed/doc/data/messages/e/expression-not-assigned/good.py
/testbed/doc/data/messages/f/f-string-without-interpolation/bad.py
/testbed/doc/data/messages/f/f-string-without-interpolation/good.py
/testbed/doc/data/messages/f/fatal/good.py
/testbed/doc/data/messages/f/file-ignored/good.py
/testbed/doc/data/messages/f/fixme/bad.py
/testbed/doc/data/messages/f/fixme/good.py
/testbed/doc/data/messages/f/forgotten-debug-statement/good.py
/testbed/doc/data/messages/f/format-combined-specification/bad.py
/testbed/doc/data/messages/f/format-combined-specification/good.py
/testbed/doc/data/messages/f/format-needs-mapping/bad.py
/testbed/doc/data/messages/f/format-needs-mapping/good.py
/testbed/doc/data/messages/f/format-string-without-interpolation/bad.py
/testbed/doc/data/messages/f/format-string-without-interpolation/good.py
/testbed/doc/data/messages/f/function-redefined/bad.py
/testbed/doc/data/messages/f/function-redefined/good.py
/testbed/doc/data/messages/g/global-at-module-level/bad.py
/testbed/doc/data/messages/g/global-at-module-level/good.py
/testbed/doc/data/messages/g/global-statement/bad.py
/testbed/doc/data/messages/g/global-statement/good.py
/testbed/doc/data/messages/g/global-variable-not-assigned/bad.py
/testbed/doc/data/messages/g/global-variable-not-assigned/good.py
/testbed/doc/data/messages/g/global-variable-undefined/bad.py
/testbed/doc/data/messages/g/global-variable-undefined/good.py
/testbed/doc/data/messages/i/implicit-str-concat/bad.py
/testbed/doc/data/messages/i/implicit-str-concat/good.py
/testbed/doc/data/messages/i/import-error/good.py
/testbed/doc/data/messages/i/import-outside-toplevel/bad.py
/testbed/doc/data/messages/i/import-outside-toplevel/good.py
/testbed/doc/data/messages/i/import-private-name/good.py
/testbed/doc/data/messages/i/import-self/good.py
/testbed/doc/data/messages/i/inconsistent-mro/good.py
/testbed/doc/data/messages/i/inconsistent-quotes/good.py
/testbed/doc/data/messages/i/inconsistent-return-statements/bad.py
/testbed/doc/data/messages/i/inconsistent-return-statements/good.py
/testbed/doc/data/messages/i/inherit-non-class/bad.py
/testbed/doc/data/messages/i/inherit-non-class/good.py
/testbed/doc/data/messages/i/init-is-generator/bad.py
/testbed/doc/data/messages/i/init-is-generator/good.py
/testbed/doc/data/messages/i/invalid-all-format/bad.py
/testbed/doc/data/messages/i/invalid-all-format/good.py
/testbed/doc/data/messages/i/invalid-all-object/bad.py
/testbed/doc/data/messages/i/invalid-all-object/good.py
/testbed/doc/data/messages/i/invalid-bool-returned/good.py
/testbed/doc/data/messages/i/invalid-bytes-returned/good.py
/testbed/doc/data/messages/i/invalid-character-backspace/good.py
/testbed/doc/data/messages/i/invalid-character-carriage-return/good.py
/testbed/doc/data/messages/i/invalid-character-esc/good.py
/testbed/doc/data/messages/i/invalid-character-nul/good.py
/testbed/doc/data/messages/i/invalid-character-sub/good.py
/testbed/doc/data/messages/i/invalid-character-zero-width-space/good.py
/testbed/doc/data/messages/i/invalid-characters-in-docstring/good.py
/testbed/doc/data/messages/i/invalid-class-object/good.py
/testbed/doc/data/messages/i/invalid-enum-extension/bad.py
/testbed/doc/data/messages/i/invalid-enum-extension/good.py
/testbed/doc/data/messages/i/invalid-envvar-default/bad.py
/testbed/doc/data/messages/i/invalid-envvar-default/good.py
/testbed/doc/data/messages/i/invalid-envvar-value/bad.py
/testbed/doc/data/messages/i/invalid-envvar-value/good.py
/testbed/doc/data/messages/i/invalid-format-index/bad.py
/testbed/doc/data/messages/i/invalid-format-index/good.py
/testbed/doc/data/messages/i/invalid-format-returned/good.py
/testbed/doc/data/messages/i/invalid-getnewargs-ex-returned/good.py
/testbed/doc/data/messages/i/invalid-getnewargs-returned/good.py
/testbed/doc/data/messages/i/invalid-hash-returned/good.py
/testbed/doc/data/messages/i/invalid-index-returned/good.py
/testbed/doc/data/messages/i/invalid-length-hint-returned/good.py
/testbed/doc/data/messages/i/invalid-length-returned/bad.py
/testbed/doc/data/messages/i/invalid-length-returned/good.py
/testbed/doc/data/messages/i/invalid-metaclass/good.py
/testbed/doc/data/messages/i/invalid-name/bad.py
/testbed/doc/data/messages/i/invalid-name/good.py
/testbed/doc/data/messages/i/invalid-overridden-method/bad.py
/testbed/doc/data/messages/i/invalid-overridden-method/good.py
/testbed/doc/data/messages/i/invalid-repr-returned/good.py
/testbed/doc/data/messages/i/invalid-sequence-index/bad.py
/testbed/doc/data/messages/i/invalid-sequence-index/good.py
/testbed/doc/data/messages/i/invalid-slice-index/bad.py
/testbed/doc/data/messages/i/invalid-slice-index/good.py
/testbed/doc/data/messages/i/invalid-slots-object/bad.py
/testbed/doc/data/messages/i/invalid-slots-object/good.py
/testbed/doc/data/messages/i/invalid-slots/bad.py
/testbed/doc/data/messages/i/invalid-slots/good.py
/testbed/doc/data/messages/i/invalid-star-assignment-target/bad.py
/testbed/doc/data/messages/i/invalid-star-assignment-target/good.py
/testbed/doc/data/messages/i/invalid-str-returned/good.py
/testbed/doc/data/messages/i/invalid-unary-operand-type/bad.py
/testbed/doc/data/messages/i/invalid-unary-operand-type/good.py
/testbed/doc/data/messages/i/invalid-unicode-codec/good.py
/testbed/doc/data/messages/i/isinstance-second-argument-not-valid-type/good.py
/testbed/doc/data/messages/k/keyword-arg-before-vararg/bad.py
/testbed/doc/data/messages/k/keyword-arg-before-vararg/good.py
/testbed/doc/data/messages/l/line-too-long/bad.py
/testbed/doc/data/messages/l/line-too-long/good.py
/testbed/doc/data/messages/l/literal-comparison/bad.py
/testbed/doc/data/messages/l/literal-comparison/good.py
/testbed/doc/data/messages/l/locally-disabled/good.py
/testbed/doc/data/messages/l/logging-format-interpolation/bad.py
/testbed/doc/data/messages/l/logging-format-interpolation/good.py
/testbed/doc/data/messages/l/logging-format-truncated/bad.py
/testbed/doc/data/messages/l/logging-format-truncated/good.py
/testbed/doc/data/messages/l/logging-fstring-interpolation/bad.py
/testbed/doc/data/messages/l/logging-fstring-interpolation/good.py
/testbed/doc/data/messages/l/logging-not-lazy/bad.py
/testbed/doc/data/messages/l/logging-not-lazy/good.py
/testbed/doc/data/messages/l/logging-too-few-args/bad.py
/testbed/doc/data/messages/l/logging-too-few-args/good.py
/testbed/doc/data/messages/l/logging-too-many-args/bad.py
/testbed/doc/data/messages/l/logging-too-many-args/good.py
/testbed/doc/data/messages/l/logging-unsupported-format/good.py
/testbed/doc/data/messages/l/lost-exception/bad.py
/testbed/doc/data/messages/l/lost-exception/good.py
/testbed/doc/data/messages/m/method-cache-max-size-none/bad.py
/testbed/doc/data/messages/m/method-cache-max-size-none/good.py
/testbed/doc/data/messages/m/method-check-failed/good.py
/testbed/doc/data/messages/m/method-hidden/bad.py
/testbed/doc/data/messages/m/method-hidden/good.py
/testbed/doc/data/messages/m/misplaced-bare-raise/bad.py
/testbed/doc/data/messages/m/misplaced-bare-raise/good.py
/testbed/doc/data/messages/m/misplaced-comparison-constant/good.py
/testbed/doc/data/messages/m/misplaced-format-function/bad.py
/testbed/doc/data/messages/m/misplaced-format-function/good.py
/testbed/doc/data/messages/m/misplaced-future/bad.py
/testbed/doc/data/messages/m/misplaced-future/good.py
/testbed/doc/data/messages/m/missing-any-param-doc/good.py
/testbed/doc/data/messages/m/missing-class-docstring/bad.py
/testbed/doc/data/messages/m/missing-class-docstring/good.py
/testbed/doc/data/messages/m/missing-final-newline/good.py
/testbed/doc/data/messages/m/missing-format-argument-key/bad.py
/testbed/doc/data/messages/m/missing-format-argument-key/good.py
/testbed/doc/data/messages/m/missing-format-attribute/bad.py
/testbed/doc/data/messages/m/missing-format-attribute/good.py
/testbed/doc/data/messages/m/missing-format-string-key/good.py
/testbed/doc/data/messages/m/missing-function-docstring/bad.py
/testbed/doc/data/messages/m/missing-function-docstring/good.py
/testbed/doc/data/messages/m/missing-kwoa/good.py
/testbed/doc/data/messages/m/missing-module-docstring/bad.py
/testbed/doc/data/messages/m/missing-module-docstring/good.py
/testbed/doc/data/messages/m/missing-param-doc/bad.py
/testbed/doc/data/messages/m/missing-param-doc/good.py
/testbed/doc/data/messages/m/missing-parentheses-for-call-in-test/good.py
/testbed/doc/data/messages/m/missing-raises-doc/bad.py
/testbed/doc/data/messages/m/missing-raises-doc/good.py
/testbed/doc/data/messages/m/missing-return-doc/bad.py
/testbed/doc/data/messages/m/missing-return-doc/good.py
/testbed/doc/data/messages/m/missing-return-type-doc/bad.py
/testbed/doc/data/messages/m/missing-return-type-doc/good.py
/testbed/doc/data/messages/m/missing-timeout/bad.py
/testbed/doc/data/messages/m/missing-timeout/good.py
/testbed/doc/data/messages/m/missing-type-doc/bad.py
/testbed/doc/data/messages/m/missing-type-doc/good.py
/testbed/doc/data/messages/m/missing-yield-doc/bad.py
/testbed/doc/data/messages/m/missing-yield-doc/good.py
/testbed/doc/data/messages/m/missing-yield-type-doc/bad.py
/testbed/doc/data/messages/m/missing-yield-type-doc/good.py
/testbed/doc/data/messages/m/mixed-format-string/bad.py
/testbed/doc/data/messages/m/mixed-format-string/good.py
/testbed/doc/data/messages/m/mixed-line-endings/good.py
/testbed/doc/data/messages/m/modified-iterating-dict/good.py
/testbed/doc/data/messages/m/modified-iterating-list/good.py
/testbed/doc/data/messages/m/modified-iterating-set/good.py
/testbed/doc/data/messages/m/multiple-constructor-doc/bad.py
/testbed/doc/data/messages/m/multiple-constructor-doc/good.py
/testbed/doc/data/messages/m/multiple-imports/bad.py
/testbed/doc/data/messages/m/multiple-imports/good.py
/testbed/doc/data/messages/m/multiple-statements/good.py
/testbed/doc/data/messages/n/nan-comparison/good.py
/testbed/doc/data/messages/n/no-classmethod-decorator/good.py
/testbed/doc/data/messages/n/no-else-break/bad.py
/testbed/doc/data/messages/n/no-else-break/good.py
/testbed/doc/data/messages/n/no-else-continue/bad.py
/testbed/doc/data/messages/n/no-else-continue/good.py
/testbed/doc/data/messages/n/no-else-raise/bad.py
/testbed/doc/data/messages/n/no-else-raise/good.py
/testbed/doc/data/messages/n/no-else-return/bad.py
/testbed/doc/data/messages/n/no-else-return/good.py
/testbed/doc/data/messages/n/no-member/bad.py
/testbed/doc/data/messages/n/no-member/good.py
/testbed/doc/data/messages/n/no-method-argument/bad.py
/testbed/doc/data/messages/n/no-method-argument/good.py
/testbed/doc/data/messages/n/no-name-in-module/bad.py
/testbed/doc/data/messages/n/no-name-in-module/good.py
/testbed/doc/data/messages/n/no-self-argument/bad.py
/testbed/doc/data/messages/n/no-self-argument/good.py
/testbed/doc/data/messages/n/no-self-use/bad.py
/testbed/doc/data/messages/n/no-self-use/good.py
/testbed/doc/data/messages/n/no-staticmethod-decorator/bad.py
/testbed/doc/data/messages/n/no-staticmethod-decorator/good.py
/testbed/doc/data/messages/n/no-value-for-parameter/bad.py
/testbed/doc/data/messages/n/no-value-for-parameter/good.py
/testbed/doc/data/messages/n/non-ascii-file-name/good.py
/testbed/doc/data/messages/n/non-ascii-module-import/good.py
/testbed/doc/data/messages/n/non-ascii-name/good.py
/testbed/doc/data/messages/n/non-iterator-returned/bad.py
/testbed/doc/data/messages/n/non-iterator-returned/good.py
/testbed/doc/data/messages/n/non-parent-init-called/bad.py
/testbed/doc/data/messages/n/non-parent-init-called/good.py
/testbed/doc/data/messages/n/non-str-assignment-to-dunder-name/good.py
/testbed/doc/data/messages/n/nonexistent-operator/bad.py
/testbed/doc/data/messages/n/nonexistent-operator/good.py
/testbed/doc/data/messages/n/nonlocal-and-global/bad.py
/testbed/doc/data/messages/n/nonlocal-and-global/good.py
/testbed/doc/data/messages/n/nonlocal-without-binding/good.py
/testbed/doc/data/messages/n/not-a-mapping/good.py
/testbed/doc/data/messages/n/not-an-iterable/bad.py
/testbed/doc/data/messages/n/not-an-iterable/good.py
/testbed/doc/data/messages/n/not-async-context-manager/bad.py
/testbed/doc/data/messages/n/not-async-context-manager/good.py
/testbed/doc/data/messages/n/not-callable/bad.py
/testbed/doc/data/messages/n/not-callable/good.py
/testbed/doc/data/messages/n/not-context-manager/bad.py
/testbed/doc/data/messages/n/not-context-manager/good.py
/testbed/doc/data/messages/n/not-in-loop/bad.py
/testbed/doc/data/messages/n/not-in-loop/good.py
/testbed/doc/data/messages/n/notimplemented-raised/bad.py
/testbed/doc/data/messages/n/notimplemented-raised/good.py
/testbed/doc/data/messages/o/overlapping-except/bad.py
/testbed/doc/data/messages/o/overlapping-except/good.py
/testbed/doc/data/messages/o/overridden-final-method/bad.py
/testbed/doc/data/messages/o/overridden-final-method/good.py
/testbed/doc/data/messages/p/parse-error/good.py
/testbed/doc/data/messages/p/pointless-statement/bad.py
/testbed/doc/data/messages/p/pointless-statement/good.py
/testbed/doc/data/messages/p/pointless-string-statement/bad.py
/testbed/doc/data/messages/p/pointless-string-statement/good.py
/testbed/doc/data/messages/p/possibly-unused-variable/good.py
/testbed/doc/data/messages/p/potential-index-error/bad.py
/testbed/doc/data/messages/p/potential-index-error/good.py
/testbed/doc/data/messages/p/preferred-module/good.py
/testbed/doc/data/messages/p/property-with-parameters/bad.py
/testbed/doc/data/messages/p/property-with-parameters/good.py
/testbed/doc/data/messages/p/protected-access/bad.py
/testbed/doc/data/messages/p/protected-access/good.py
/testbed/doc/data/messages/r/raise-missing-from/bad.py
/testbed/doc/data/messages/r/raise-missing-from/good.py
/testbed/doc/data/messages/r/raising-bad-type/bad.py
/testbed/doc/data/messages/r/raising-bad-type/good.py
/testbed/doc/data/messages/r/raising-format-tuple/bad.py
/testbed/doc/data/messages/r/raising-format-tuple/good.py
/testbed/doc/data/messages/r/raising-non-exception/bad.py
/testbed/doc/data/messages/r/raising-non-exception/good.py
/testbed/doc/data/messages/r/raw-checker-failed/good.py
/testbed/doc/data/messages/r/redeclared-assigned-name/bad.py
/testbed/doc/data/messages/r/redeclared-assigned-name/good.py
/testbed/doc/data/messages/r/redefined-argument-from-local/bad.py
/testbed/doc/data/messages/r/redefined-argument-from-local/good.py
/testbed/doc/data/messages/r/redefined-builtin/bad.py
/testbed/doc/data/messages/r/redefined-builtin/good.py
/testbed/doc/data/messages/r/redefined-loop-name/bad.py
/testbed/doc/data/messages/r/redefined-loop-name/good.py
/testbed/doc/data/messages/r/redefined-outer-name/good.py
/testbed/doc/data/messages/r/redefined-slots-in-subclass/bad.py
/testbed/doc/data/messages/r/redefined-slots-in-subclass/good.py
/testbed/doc/data/messages/r/redefined-variable-type/bad.py
/testbed/doc/data/messages/r/redefined-variable-type/good.py
/testbed/doc/data/messages/r/redundant-keyword-arg/bad.py
/testbed/doc/data/messages/r/redundant-keyword-arg/good.py
/testbed/doc/data/messages/r/redundant-returns-doc/good.py
/testbed/doc/data/messages/r/redundant-u-string-prefix/good.py
/testbed/doc/data/messages/r/redundant-unittest-assert/bad.py
/testbed/doc/data/messages/r/redundant-unittest-assert/good.py
/testbed/doc/data/messages/r/redundant-yields-doc/good.py
/testbed/doc/data/messages/r/reimported/bad.py
/testbed/doc/data/messages/r/reimported/good.py
/testbed/doc/data/messages/r/relative-beyond-top-level/good.py
/testbed/doc/data/messages/r/repeated-keyword/bad.py
/testbed/doc/data/messages/r/repeated-keyword/good.py
/testbed/doc/data/messages/r/return-arg-in-generator/good.py
/testbed/doc/data/messages/r/return-in-init/bad.py
/testbed/doc/data/messages/r/return-in-init/good.py
/testbed/doc/data/messages/r/return-outside-function/bad.py
/testbed/doc/data/messages/r/return-outside-function/good.py
/testbed/doc/data/messages/s/self-assigning-variable/bad.py
/testbed/doc/data/messages/s/self-assigning-variable/good.py
/testbed/doc/data/messages/s/self-cls-assignment/good.py
/testbed/doc/data/messages/s/shallow-copy-environ/bad.py
/testbed/doc/data/messages/s/shallow-copy-environ/good.py
/testbed/doc/data/messages/s/signature-differs/bad.py
/testbed/doc/data/messages/s/signature-differs/good.py
/testbed/doc/data/messages/s/simplifiable-condition/good.py
/testbed/doc/data/messages/s/simplifiable-if-expression/bad.py
/testbed/doc/data/messages/s/simplifiable-if-expression/good.py
/testbed/doc/data/messages/s/simplifiable-if-statement/bad.py
/testbed/doc/data/messages/s/simplifiable-if-statement/good.py
/testbed/doc/data/messages/s/simplify-boolean-expression/good.py
/testbed/doc/data/messages/s/single-string-used-for-slots/bad.py
/testbed/doc/data/messages/s/single-string-used-for-slots/good.py
/testbed/doc/data/messages/s/singleton-comparison/bad.py
/testbed/doc/data/messages/s/singleton-comparison/good.py
/testbed/doc/data/messages/s/star-needs-assignment-target/bad.py
/testbed/doc/data/messages/s/star-needs-assignment-target/good.py
/testbed/doc/data/messages/s/stop-iteration-return/bad.py
/testbed/doc/data/messages/s/stop-iteration-return/good.py
/testbed/doc/data/messages/s/subclassed-final-class/bad.py
/testbed/doc/data/messages/s/subclassed-final-class/good.py
/testbed/doc/data/messages/s/subprocess-popen-preexec-fn/good.py
/testbed/doc/data/messages/s/subprocess-run-check/bad.py
/testbed/doc/data/messages/s/subprocess-run-check/good.py
/testbed/doc/data/messages/s/super-init-not-called/bad.py
/testbed/doc/data/messages/s/super-init-not-called/good.py
/testbed/doc/data/messages/s/super-with-arguments/bad.py
/testbed/doc/data/messages/s/super-with-arguments/good.py
/testbed/doc/data/messages/s/super-without-brackets/bad.py
/testbed/doc/data/messages/s/super-without-brackets/good.py
/testbed/doc/data/messages/s/superfluous-parens/bad.py
/testbed/doc/data/messages/s/superfluous-parens/good.py
/testbed/doc/data/messages/s/suppressed-message/good.py
/testbed/doc/data/messages/t/too-complex/good.py
/testbed/doc/data/messages/t/too-few-format-args/bad.py
/testbed/doc/data/messages/t/too-few-format-args/good.py
/testbed/doc/data/messages/t/too-few-public-methods/bad.py
/testbed/doc/data/messages/t/too-few-public-methods/good.py
/testbed/doc/data/messages/t/too-many-ancestors/bad.py
/testbed/doc/data/messages/t/too-many-ancestors/good.py
/testbed/doc/data/messages/t/too-many-arguments/bad.py
/testbed/doc/data/messages/t/too-many-arguments/good.py
/testbed/doc/data/messages/t/too-many-boolean-expressions/bad.py
/testbed/doc/data/messages/t/too-many-boolean-expressions/good.py
/testbed/doc/data/messages/t/too-many-branches/bad.py
/testbed/doc/data/messages/t/too-many-branches/good.py
/testbed/doc/data/messages/t/too-many-format-args/bad.py
/testbed/doc/data/messages/t/too-many-format-args/good.py
/testbed/doc/data/messages/t/too-many-function-args/good.py
/testbed/doc/data/messages/t/too-many-instance-attributes/bad.py
/testbed/doc/data/messages/t/too-many-instance-attributes/good.py
/testbed/doc/data/messages/t/too-many-lines/good.py
/testbed/doc/data/messages/t/too-many-locals/good.py
/testbed/doc/data/messages/t/too-many-nested-blocks/good.py
/testbed/doc/data/messages/t/too-many-public-methods/good.py
/testbed/doc/data/messages/t/too-many-return-statements/bad.py
/testbed/doc/data/messages/t/too-many-return-statements/good.py
/testbed/doc/data/messages/t/too-many-star-expressions/bad.py
/testbed/doc/data/messages/t/too-many-star-expressions/good.py
/testbed/doc/data/messages/t/too-many-statements/good.py
/testbed/doc/data/messages/t/too-many-try-statements/good.py
/testbed/doc/data/messages/t/trailing-comma-tuple/bad.py
/testbed/doc/data/messages/t/trailing-comma-tuple/good.py
/testbed/doc/data/messages/t/trailing-newlines/bad.py
/testbed/doc/data/messages/t/trailing-newlines/good.py
/testbed/doc/data/messages/t/trailing-whitespace/bad.py
/testbed/doc/data/messages/t/trailing-whitespace/good.py
/testbed/doc/data/messages/t/truncated-format-string/good.py
/testbed/doc/data/messages/t/try-except-raise/bad.py
/testbed/doc/data/messages/t/try-except-raise/good.py
/testbed/doc/data/messages/t/typevar-double-variance/bad.py
/testbed/doc/data/messages/t/typevar-double-variance/good.py
/testbed/doc/data/messages/t/typevar-name-incorrect-variance/good.py
/testbed/doc/data/messages/t/typevar-name-mismatch/bad.py
/testbed/doc/data/messages/t/typevar-name-mismatch/good.py
/testbed/doc/data/messages/u/unbalanced-tuple-unpacking/bad.py
/testbed/doc/data/messages/u/unbalanced-tuple-unpacking/good.py
/testbed/doc/data/messages/u/undefined-all-variable/bad.py
/testbed/doc/data/messages/u/undefined-all-variable/good.py
/testbed/doc/data/messages/u/undefined-loop-variable/bad.py
/testbed/doc/data/messages/u/undefined-loop-variable/good.py
/testbed/doc/data/messages/u/undefined-variable/bad.py
/testbed/doc/data/messages/u/undefined-variable/good.py
/testbed/doc/data/messages/u/unexpected-keyword-arg/bad.py
/testbed/doc/data/messages/u/unexpected-keyword-arg/good.py
/testbed/doc/data/messages/u/unexpected-line-ending-format/good.py
/testbed/doc/data/messages/u/unexpected-special-method-signature/bad.py
/testbed/doc/data/messages/u/unexpected-special-method-signature/good.py
/testbed/doc/data/messages/u/ungrouped-imports/bad.py
/testbed/doc/data/messages/u/ungrouped-imports/good.py
/testbed/doc/data/messages/u/unhashable-member/bad.py
/testbed/doc/data/messages/u/unhashable-member/good.py
/testbed/doc/data/messages/u/unidiomatic-typecheck/bad.py
/testbed/doc/data/messages/u/unidiomatic-typecheck/good.py
/testbed/doc/data/messages/u/unknown-option-value/bad.py
/testbed/doc/data/messages/u/unknown-option-value/good.py
/testbed/doc/data/messages/u/unnecessary-comprehension/bad.py
/testbed/doc/data/messages/u/unnecessary-comprehension/good.py
/testbed/doc/data/messages/u/unnecessary-dict-index-lookup/good.py
/testbed/doc/data/messages/u/unnecessary-direct-lambda-call/bad.py
/testbed/doc/data/messages/u/unnecessary-direct-lambda-call/good.py
/testbed/doc/data/messages/u/unnecessary-dunder-call/bad.py
/testbed/doc/data/messages/u/unnecessary-dunder-call/good.py
/testbed/doc/data/messages/u/unnecessary-ellipsis/bad.py
/testbed/doc/data/messages/u/unnecessary-ellipsis/good.py
/testbed/doc/data/messages/u/unnecessary-lambda-assignment/bad.py
/testbed/doc/data/messages/u/unnecessary-lambda-assignment/good.py
/testbed/doc/data/messages/u/unnecessary-lambda/bad.py
/testbed/doc/data/messages/u/unnecessary-lambda/good.py
/testbed/doc/data/messages/u/unnecessary-list-index-lookup/bad.py
/testbed/doc/data/messages/u/unnecessary-list-index-lookup/good.py
/testbed/doc/data/messages/u/unnecessary-pass/bad.py
/testbed/doc/data/messages/u/unnecessary-pass/good.py
/testbed/doc/data/messages/u/unnecessary-semicolon/bad.py
/testbed/doc/data/messages/u/unnecessary-semicolon/good.py
/testbed/doc/data/messages/u/unneeded-not/bad.py
/testbed/doc/data/messages/u/unneeded-not/good.py
/testbed/doc/data/messages/u/unpacking-non-sequence/bad.py
/testbed/doc/data/messages/u/unpacking-non-sequence/good.py
/testbed/doc/data/messages/u/unreachable/bad.py
/testbed/doc/data/messages/u/unreachable/good.py
/testbed/doc/data/messages/u/unrecognized-inline-option/good.py
/testbed/doc/data/messages/u/unrecognized-option/good.py
/testbed/doc/data/messages/u/unspecified-encoding/bad.py
/testbed/doc/data/messages/u/unspecified-encoding/good.py
/testbed/doc/data/messages/u/unsubscriptable-object/good.py
/testbed/doc/data/messages/u/unsupported-assignment-operation/good.py
/testbed/doc/data/messages/u/unsupported-binary-operation/good.py
/testbed/doc/data/messages/u/unsupported-delete-operation/good.py
/testbed/doc/data/messages/u/unsupported-membership-test/good.py
/testbed/doc/data/messages/u/unused-argument/bad.py
/testbed/doc/data/messages/u/unused-argument/good.py
/testbed/doc/data/messages/u/unused-format-string-argument/bad.py
/testbed/doc/data/messages/u/unused-format-string-argument/good.py
/testbed/doc/data/messages/u/unused-format-string-key/good.py
/testbed/doc/data/messages/u/unused-import/bad.py
/testbed/doc/data/messages/u/unused-import/good.py
/testbed/doc/data/messages/u/unused-private-member/good.py
/testbed/doc/data/messages/u/unused-variable/bad.py
/testbed/doc/data/messages/u/unused-variable/good.py
/testbed/doc/data/messages/u/unused-wildcard-import/bad.py
/testbed/doc/data/messages/u/unused-wildcard-import/good.py
/testbed/doc/data/messages/u/use-a-generator/bad.py
/testbed/doc/data/messages/u/use-a-generator/good.py
/testbed/doc/data/messages/u/use-dict-literal/bad.py
/testbed/doc/data/messages/u/use-dict-literal/good.py
/testbed/doc/data/messages/u/use-implicit-booleaness-not-comparison/good.py
/testbed/doc/data/messages/u/use-implicit-booleaness-not-len/bad.py
/testbed/doc/data/messages/u/use-implicit-booleaness-not-len/good.py
/testbed/doc/data/messages/u/use-list-literal/bad.py
/testbed/doc/data/messages/u/use-list-literal/good.py
/testbed/doc/data/messages/u/use-maxsplit-arg/bad.py
/testbed/doc/data/messages/u/use-maxsplit-arg/good.py
/testbed/doc/data/messages/u/use-sequence-for-iteration/good.py
/testbed/doc/data/messages/u/use-set-for-membership/bad.py
/testbed/doc/data/messages/u/use-set-for-membership/good.py
/testbed/doc/data/messages/u/use-symbolic-message-instead/good.py
/testbed/doc/data/messages/u/used-before-assignment/bad.py
/testbed/doc/data/messages/u/used-before-assignment/good.py
/testbed/doc/data/messages/u/used-prior-global-declaration/bad.py
/testbed/doc/data/messages/u/used-prior-global-declaration/good.py
/testbed/doc/data/messages/u/useless-else-on-loop/bad.py
/testbed/doc/data/messages/u/useless-else-on-loop/good.py
/testbed/doc/data/messages/u/useless-import-alias/bad.py
/testbed/doc/data/messages/u/useless-import-alias/good.py
/testbed/doc/data/messages/u/useless-object-inheritance/bad.py
/testbed/doc/data/messages/u/useless-object-inheritance/good.py
/testbed/doc/data/messages/u/useless-option-value/bad.py
/testbed/doc/data/messages/u/useless-option-value/good.py
/testbed/doc/data/messages/u/useless-param-doc/good.py
/testbed/doc/data/messages/u/useless-parent-delegation/bad.py
/testbed/doc/data/messages/u/useless-parent-delegation/good.py
/testbed/doc/data/messages/u/useless-return/bad.py
/testbed/doc/data/messages/u/useless-return/good.py
/testbed/doc/data/messages/u/useless-suppression/good.py
/testbed/doc/data/messages/u/useless-type-doc/good.py
/testbed/doc/data/messages/u/useless-with-lock/good.py
/testbed/doc/data/messages/u/using-constant-test/bad.py
/testbed/doc/data/messages/u/using-constant-test/good.py
/testbed/doc/data/messages/u/using-f-string-in-unsupported-version/good.py
/testbed/doc/data/messages/u/using-final-decorator-in-unsupported-version/bad.py
/testbed/doc/data/messages/u/using-final-decorator-in-unsupported-version/good.py
/testbed/doc/data/messages/w/while-used/bad.py
/testbed/doc/data/messages/w/while-used/good.py
/testbed/doc/data/messages/w/wildcard-import/bad.py
/testbed/doc/data/messages/w/wildcard-import/good.py
/testbed/doc/data/messages/w/wrong-exception-operation/good.py
/testbed/doc/data/messages/w/wrong-import-order/bad.py
/testbed/doc/data/messages/w/wrong-import-order/good.py
/testbed/doc/data/messages/w/wrong-import-position/bad.py
/testbed/doc/data/messages/w/wrong-import-position/good.py
/testbed/doc/data/messages/w/wrong-spelling-in-comment/good.py
/testbed/doc/data/messages/w/wrong-spelling-in-docstring/good.py
/testbed/doc/data/messages/y/yield-inside-async-function/bad.py
/testbed/doc/data/messages/y/yield-inside-async-function/good.py
/testbed/doc/data/messages/y/yield-outside-function/bad.py
/testbed/doc/data/messages/y/yield-outside-function/good.py
/testbed/doc/exts/pylint_extensions.py
/testbed/doc/exts/pylint_features.py
/testbed/doc/exts/pylint_messages.py
/testbed/doc/exts/pylint_options.py
/testbed/doc/test_messages_documentation.py
/testbed/examples/custom.py
/testbed/examples/custom_raw.py
/testbed/examples/deprecation_checker.py
/testbed/pylint/__init__.py
/testbed/pylint/__main__.py
/testbed/pylint/__pkginfo__.py
/testbed/pylint/checkers/__init__.py
/testbed/pylint/checkers/async.py
/testbed/pylint/checkers/base/__init__.py
/testbed/pylint/checkers/base/basic_checker.py
/testbed/pylint/checkers/base/basic_error_checker.py
/testbed/pylint/checkers/base/comparison_checker.py
/testbed/pylint/checkers/base/docstring_checker.py
/testbed/pylint/checkers/base/name_checker/__init__.py
/testbed/pylint/checkers/base/name_checker/checker.py
/testbed/pylint/checkers/base/name_checker/naming_style.py
/testbed/pylint/checkers/base/pass_checker.py
/testbed/pylint/checkers/base_checker.py
/testbed/pylint/checkers/classes/__init__.py
/testbed/pylint/checkers/classes/class_checker.py
/testbed/pylint/checkers/classes/special_methods_checker.py
/testbed/pylint/checkers/deprecated.py
/testbed/pylint/checkers/design_analysis.py
/testbed/pylint/checkers/dunder_methods.py
/testbed/pylint/checkers/ellipsis_checker.py
/testbed/pylint/checkers/exceptions.py
/testbed/pylint/checkers/format.py
/testbed/pylint/checkers/imports.py
/testbed/pylint/checkers/lambda_expressions.py
/testbed/pylint/checkers/logging.py
/testbed/pylint/checkers/mapreduce_checker.py
/testbed/pylint/checkers/method_args.py
/testbed/pylint/checkers/misc.py
/testbed/pylint/checkers/modified_iterating_checker.py
/testbed/pylint/checkers/newstyle.py
/testbed/pylint/checkers/non_ascii_names.py
/testbed/pylint/checkers/raw_metrics.py
/testbed/pylint/checkers/refactoring/__init__.py
/testbed/pylint/checkers/refactoring/implicit_booleaness_checker.py
/testbed/pylint/checkers/refactoring/not_checker.py
/testbed/pylint/checkers/refactoring/recommendation_checker.py
/testbed/pylint/checkers/refactoring/refactoring_checker.py
/testbed/pylint/checkers/similar.py
/testbed/pylint/checkers/spelling.py
/testbed/pylint/checkers/stdlib.py
/testbed/pylint/checkers/strings.py
/testbed/pylint/checkers/threading_checker.py
/testbed/pylint/checkers/typecheck.py
/testbed/pylint/checkers/unicode.py
/testbed/pylint/checkers/unsupported_version.py
/testbed/pylint/checkers/utils.py
/testbed/pylint/checkers/variables.py
/testbed/pylint/config/__init__.py
/testbed/pylint/config/_pylint_config/__init__.py
/testbed/pylint/config/_pylint_config/generate_command.py
/testbed/pylint/config/_pylint_config/help_message.py
/testbed/pylint/config/_pylint_config/main.py
/testbed/pylint/config/_pylint_config/setup.py
/testbed/pylint/config/_pylint_config/utils.py
/testbed/pylint/config/argument.py
/testbed/pylint/config/arguments_manager.py
/testbed/pylint/config/arguments_provider.py
/testbed/pylint/config/callback_actions.py
/testbed/pylint/config/config_file_parser.py
/testbed/pylint/config/config_initialization.py
/testbed/pylint/config/configuration_mixin.py
/testbed/pylint/config/deprecation_actions.py
/testbed/pylint/config/environment_variable.py
/testbed/pylint/config/exceptions.py
/testbed/pylint/config/find_default_config_files.py
/testbed/pylint/config/help_formatter.py
/testbed/pylint/config/option.py
/testbed/pylint/config/option_manager_mixin.py
/testbed/pylint/config/option_parser.py
/testbed/pylint/config/options_provider_mixin.py
/testbed/pylint/config/utils.py
/testbed/pylint/constants.py
/testbed/pylint/epylint.py
/testbed/pylint/exceptions.py
/testbed/pylint/extensions/__init__.py
/testbed/pylint/extensions/_check_docs_utils.py
/testbed/pylint/extensions/bad_builtin.py
/testbed/pylint/extensions/broad_try_clause.py
/testbed/pylint/extensions/check_elif.py
/testbed/pylint/extensions/code_style.py
/testbed/pylint/extensions/comparetozero.py
/testbed/pylint/extensions/comparison_placement.py
/testbed/pylint/extensions/confusing_elif.py
/testbed/pylint/extensions/consider_ternary_expression.py
/testbed/pylint/extensions/docparams.py
/testbed/pylint/extensions/docstyle.py
/testbed/pylint/extensions/empty_comment.py
/testbed/pylint/extensions/emptystring.py
/testbed/pylint/extensions/eq_without_hash.py
/testbed/pylint/extensions/for_any_all.py
/testbed/pylint/extensions/mccabe.py
/testbed/pylint/extensions/no_self_use.py
/testbed/pylint/extensions/overlapping_exceptions.py
/testbed/pylint/extensions/private_import.py
/testbed/pylint/extensions/redefined_loop_name.py
/testbed/pylint/extensions/redefined_variable_type.py
/testbed/pylint/extensions/set_membership.py
/testbed/pylint/extensions/typing.py
/testbed/pylint/extensions/while_used.py
/testbed/pylint/graph.py
/testbed/pylint/interfaces.py
/testbed/pylint/lint/__init__.py
/testbed/pylint/lint/base_options.py
/testbed/pylint/lint/caching.py
/testbed/pylint/lint/expand_modules.py
/testbed/pylint/lint/message_state_handler.py
/testbed/pylint/lint/parallel.py
/testbed/pylint/lint/pylinter.py
/testbed/pylint/lint/report_functions.py
/testbed/pylint/lint/run.py
/testbed/pylint/lint/utils.py
/testbed/pylint/message/__init__.py
/testbed/pylint/message/_deleted_message_ids.py
/testbed/pylint/message/message.py
/testbed/pylint/message/message_definition.py
/testbed/pylint/message/message_definition_store.py
/testbed/pylint/message/message_id_store.py
/testbed/pylint/pyreverse/__init__.py
/testbed/pylint/pyreverse/diadefslib.py
/testbed/pylint/pyreverse/diagrams.py
/testbed/pylint/pyreverse/dot_printer.py
/testbed/pylint/pyreverse/inspector.py
/testbed/pylint/pyreverse/main.py
/testbed/pylint/pyreverse/mermaidjs_printer.py
/testbed/pylint/pyreverse/plantuml_printer.py
/testbed/pylint/pyreverse/printer.py
/testbed/pylint/pyreverse/printer_factory.py
/testbed/pylint/pyreverse/utils.py
/testbed/pylint/pyreverse/vcg_printer.py
/testbed/pylint/pyreverse/writer.py
/testbed/pylint/reporters/__init__.py
/testbed/pylint/reporters/base_reporter.py
/testbed/pylint/reporters/collecting_reporter.py
/testbed/pylint/reporters/json_reporter.py
/testbed/pylint/reporters/multi_reporter.py
/testbed/pylint/reporters/reports_handler_mix_in.py
/testbed/pylint/reporters/text.py
/testbed/pylint/reporters/ureports/__init__.py
/testbed/pylint/reporters/ureports/base_writer.py
/testbed/pylint/reporters/ureports/nodes.py
/testbed/pylint/reporters/ureports/text_writer.py
/testbed/pylint/testutils/__init__.py
/testbed/pylint/testutils/_primer/__init__.py
/testbed/pylint/testutils/_primer/package_to_lint.py
/testbed/pylint/testutils/_primer/primer.py
/testbed/pylint/testutils/_primer/primer_command.py
/testbed/pylint/testutils/_primer/primer_compare_command.py
/testbed/pylint/testutils/_primer/primer_prepare_command.py
/testbed/pylint/testutils/_primer/primer_run_command.py
/testbed/pylint/testutils/_run.py
/testbed/pylint/testutils/checker_test_case.py
/testbed/pylint/testutils/configuration_test.py
/testbed/pylint/testutils/constants.py
/testbed/pylint/testutils/decorator.py
/testbed/pylint/testutils/functional/__init__.py
/testbed/pylint/testutils/functional/find_functional_tests.py
/testbed/pylint/testutils/functional/lint_module_output_update.py
/testbed/pylint/testutils/functional/test_file.py
/testbed/pylint/testutils/functional_test_file.py
/testbed/pylint/testutils/get_test_info.py
/testbed/pylint/testutils/global_test_linter.py
/testbed/pylint/testutils/lint_module_test.py
/testbed/pylint/testutils/output_line.py
/testbed/pylint/testutils/pyreverse.py
/testbed/pylint/testutils/reporter_for_tests.py
/testbed/pylint/testutils/tokenize_str.py
/testbed/pylint/testutils/unittest_linter.py
/testbed/pylint/testutils/utils.py
/testbed/pylint/typing.py
/testbed/pylint/utils/__init__.py
/testbed/pylint/utils/ast_walker.py
/testbed/pylint/utils/docs.py
/testbed/pylint/utils/file_state.py
/testbed/pylint/utils/linterstats.py
/testbed/pylint/utils/pragma_parser.py
/testbed/pylint/utils/utils.py
/testbed/script/__init__.py
/testbed/script/bump_changelog.py
/testbed/script/check_newsfragments.py
/testbed/script/create_contributor_list.py
/testbed/script/fix_documentation.py
/testbed/script/get_unused_message_id_category.py
/testbed/tests/benchmark/test_baseline_benchmarks.py
/testbed/tests/checkers/__init__.py
/testbed/tests/checkers/base/unittest_base.py
/testbed/tests/checkers/base/unittest_multi_naming_style.py
/testbed/tests/checkers/base/unittest_name_preset.py
/testbed/tests/checkers/conftest.py
/testbed/tests/checkers/unittest_base_checker.py
/testbed/tests/checkers/unittest_deprecated.py
/testbed/tests/checkers/unittest_design.py
/testbed/tests/checkers/unittest_format.py
/testbed/tests/checkers/unittest_imports.py
/testbed/tests/checkers/unittest_misc.py
/testbed/tests/checkers/unittest_non_ascii_name.py
/testbed/tests/checkers/unittest_refactoring.py
/testbed/tests/checkers/unittest_similar.py
/testbed/tests/checkers/unittest_spelling.py
/testbed/tests/checkers/unittest_stdlib.py
/testbed/tests/checkers/unittest_strings.py
/testbed/tests/checkers/unittest_typecheck.py
/testbed/tests/checkers/unittest_unicode/__init__.py
/testbed/tests/checkers/unittest_unicode/unittest_bad_chars.py
/testbed/tests/checkers/unittest_unicode/unittest_bidirectional_unicode.py
/testbed/tests/checkers/unittest_unicode/unittest_functions.py
/testbed/tests/checkers/unittest_unicode/unittest_invalid_encoding.py
/testbed/tests/checkers/unittest_utils.py
/testbed/tests/checkers/unittest_variables.py
/testbed/tests/config/conftest.py
/testbed/tests/config/data/logging_format_interpolation_style.py
/testbed/tests/config/file_to_lint.py
/testbed/tests/config/pylint_config/test_pylint_config_generate.py
/testbed/tests/config/pylint_config/test_pylint_config_help.py
/testbed/tests/config/pylint_config/test_pylint_config_utils.py
/testbed/tests/config/pylint_config/test_run_pylint_config.py
/testbed/tests/config/test_argparse_config.py
/testbed/tests/config/test_config.py
/testbed/tests/config/test_deprecations.py
/testbed/tests/config/test_find_default_config_files.py
/testbed/tests/config/test_functional_config_loading.py
/testbed/tests/config/test_per_directory_config.py
/testbed/tests/config/unittest_config.py
/testbed/tests/conftest.py
/testbed/tests/data/__init__.py
/testbed/tests/data/clientmodule_test.py
/testbed/tests/data/property_pattern.py
/testbed/tests/data/suppliermodule_test.py
/testbed/tests/extensions/__init__.py
/testbed/tests/extensions/test_check_docs_utils.py
/testbed/tests/extensions/test_private_import.py
/testbed/tests/functional/__init__.py
/testbed/tests/functional/a/__init__.py
/testbed/tests/functional/a/abstract/abstract_abc_methods.py
/testbed/tests/functional/a/abstract/abstract_class_instantiated.py
/testbed/tests/functional/a/abstract/abstract_class_instantiated_in_class.py
/testbed/tests/functional/a/abstract/abstract_method.py
/testbed/tests/functional/a/access/access_attr_before_def_false_positive.py
/testbed/tests/functional/a/access/access_member_before_definition.py
/testbed/tests/functional/a/access/access_to__name__.py
/testbed/tests/functional/a/access/access_to_protected_members.py
/testbed/tests/functional/a/access/access_to_protected_members_typing.py
/testbed/tests/functional/a/alternative/alternative_union_syntax.py
/testbed/tests/functional/a/alternative/alternative_union_syntax_error.py
/testbed/tests/functional/a/alternative/alternative_union_syntax_py37.py
/testbed/tests/functional/a/anomalous_backslash_escape.py
/testbed/tests/functional/a/anomalous_unicode_escape.py
/testbed/tests/functional/a/arguments.py
/testbed/tests/functional/a/arguments_differ.py
/testbed/tests/functional/a/arguments_differ_issue5371.py
/testbed/tests/functional/a/arguments_out_of_order.py
/testbed/tests/functional/a/arguments_renamed.py
/testbed/tests/functional/a/assert_on_string_literal.py
/testbed/tests/functional/a/assert_on_tuple.py
/testbed/tests/functional/a/assigning/assigning_non_slot.py
/testbed/tests/functional/a/assigning/assigning_non_slot_4509.py
/testbed/tests/functional/a/assignment/assignment_expression.py
/testbed/tests/functional/a/assignment/assignment_from_no_return.py
/testbed/tests/functional/a/assignment/assignment_from_no_return_2.py
/testbed/tests/functional/a/assignment/assignment_from_no_return_py3.py
/testbed/tests/functional/a/async_functions.py
/testbed/tests/functional/a/attribute_defined_outside_init.py
/testbed/tests/functional/a/await_outside_async.py
/testbed/tests/functional/b/__init__.py
/testbed/tests/functional/b/bad_char/bad_char_backspace.py
/testbed/tests/functional/b/bad_char/bad_char_carriage_return.py
/testbed/tests/functional/b/bad_char/bad_char_esc.py
/testbed/tests/functional/b/bad_char/bad_char_sub.py
/testbed/tests/functional/b/bad_char/bad_char_zero_width_space.py
/testbed/tests/functional/b/bad_except_order.py
/testbed/tests/functional/b/bad_exception_cause.py
/testbed/tests/functional/b/bad_indentation.py
/testbed/tests/functional/b/bad_inline_option.py
/testbed/tests/functional/b/bad_open_mode.py
/testbed/tests/functional/b/bad_option_value.py
/testbed/tests/functional/b/bad_option_value_disable.py
/testbed/tests/functional/b/bad_reversed_sequence.py
/testbed/tests/functional/b/bad_reversed_sequence_py37.py
/testbed/tests/functional/b/bad_reversed_sequence_py38.py
/testbed/tests/functional/b/bad_staticmethod_argument.py
/testbed/tests/functional/b/bad_string_format_type.py
/testbed/tests/functional/b/bad_thread_instantiation.py
/testbed/tests/functional/b/bare_except.py
/testbed/tests/functional/b/base_init_vars.py
/testbed/tests/functional/b/blacklisted_name.py
/testbed/tests/functional/b/broad_except.py
/testbed/tests/functional/b/bugfix_local_scope_metaclass_1177.py
/testbed/tests/functional/b/builtin_module_test.py
/testbed/tests/functional/c/__init__.py
/testbed/tests/functional/c/cached_property.py
/testbed/tests/functional/c/cell_var_from_loop_enabled_regression.py
/testbed/tests/functional/c/cellvar_escaping_loop.py
/testbed/tests/functional/c/class_attributes.py
/testbed/tests/functional/c/class_members.py
/testbed/tests/functional/c/class_members_py30.py
/testbed/tests/functional/c/class_protocol_ellipsis.py
/testbed/tests/functional/c/class_scope.py
/testbed/tests/functional/c/class_variable_slots_conflict_exempted.py
/testbed/tests/functional/c/classes_meth_could_be_a_function.py
/testbed/tests/functional/c/classes_protected_member_access.py
/testbed/tests/functional/c/comparison_of_constants.py
/testbed/tests/functional/c/comparison_with_callable.py
/testbed/tests/functional/c/comparison_with_callable_typing_constants.py
/testbed/tests/functional/c/condition_evals_to_constant.py
/testbed/tests/functional/c/confidence_filter.py
/testbed/tests/functional/c/confusing_with_statement.py
/testbed/tests/functional/c/consider/consider_iterating_dictionary.py
/testbed/tests/functional/c/consider/consider_join.py
/testbed/tests/functional/c/consider/consider_merging_isinstance.py
/testbed/tests/functional/c/consider/consider_swap_variables.py
/testbed/tests/functional/c/consider/consider_using_dict_comprehension.py
/testbed/tests/functional/c/consider/consider_using_dict_items.py
/testbed/tests/functional/c/consider/consider_using_enumerate.py
/testbed/tests/functional/c/consider/consider_using_f_string.py
/testbed/tests/functional/c/consider/consider_using_generator.py
/testbed/tests/functional/c/consider/consider_using_get.py
/testbed/tests/functional/c/consider/consider_using_in.py
/testbed/tests/functional/c/consider/consider_using_min_max_builtin.py
/testbed/tests/functional/c/consider/consider_using_set_comprehension.py
/testbed/tests/functional/c/consider/consider_using_sys_exit.py
/testbed/tests/functional/c/consider/consider_using_sys_exit_exempted.py
/testbed/tests/functional/c/consider/consider_using_sys_exit_local_scope.py
/testbed/tests/functional/c/consider/consider_using_with.py
/testbed/tests/functional/c/consider/consider_using_with_open.py
/testbed/tests/functional/c/continue_in_finally.py
/testbed/tests/functional/c/control_pragmas.py
/testbed/tests/functional/c/crash_missing_module_type.py
/testbed/tests/functional/c/ctor_arguments.py
/testbed/tests/functional/d/__init__.py
/testbed/tests/functional/d/dangerous_default_value.py
/testbed/tests/functional/d/dataclass_parameter.py
/testbed/tests/functional/d/dataclass_typecheck.py
/testbed/tests/functional/d/dataclass_with_default_factory.py
/testbed/tests/functional/d/dataclass_with_field.py
/testbed/tests/functional/d/decorator_scope.py
/testbed/tests/functional/d/decorator_unused.py
/testbed/tests/functional/d/defined_and_used_on_same_line.py
/testbed/tests/functional/d/deprecated/deprecated_class_py33.py
/testbed/tests/functional/d/deprecated/deprecated_decorators.py
/testbed/tests/functional/d/deprecated/deprecated_method_suppression.py
/testbed/tests/functional/d/deprecated/deprecated_methods_py3.py
/testbed/tests/functional/d/deprecated/deprecated_methods_py36.py
/testbed/tests/functional/d/deprecated/deprecated_methods_py38.py
/testbed/tests/functional/d/deprecated/deprecated_methods_py39.py
/testbed/tests/functional/d/deprecated/deprecated_module_py3.py
/testbed/tests/functional/d/deprecated/deprecated_module_py310.py
/testbed/tests/functional/d/deprecated/deprecated_module_py33.py
/testbed/tests/functional/d/deprecated/deprecated_module_py36.py
/testbed/tests/functional/d/deprecated/deprecated_module_py39.py
/testbed/tests/functional/d/deprecated/deprecated_module_py39_earlier_pyversion.py
/testbed/tests/functional/d/deprecated/deprecated_module_py4.py
/testbed/tests/functional/d/deprecated/deprecated_module_redundant.py
/testbed/tests/functional/d/deprecated/deprecated_module_uninstalled.py
/testbed/tests/functional/d/deprecated/deprecated_relative_import/__init__.py
/testbed/tests/functional/d/deprecated/deprecated_relative_import/dot_relative_import.py
/testbed/tests/functional/d/deprecated/deprecated_relative_import/subpackage/__init__.py
/testbed/tests/functional/d/deprecated/deprecated_relative_import/subpackage/dot_dot_relative_import.py
/testbed/tests/functional/d/dict_iter_missing_items.py
/testbed/tests/functional/d/disable_msg_github_issue_1389.py
/testbed/tests/functional/d/disable_msg_next_line.py
/testbed/tests/functional/d/disable_ungrouped_imports.py
/testbed/tests/functional/d/disable_wrong_import_order.py
/testbed/tests/functional/d/disable_wrong_import_position.py
/testbed/tests/functional/d/disabled_msgid_in_pylintrc.py
/testbed/tests/functional/d/docstrings.py
/testbed/tests/functional/d/dotted_ancestor.py
/testbed/tests/functional/d/duplicate_argument_name.py
/testbed/tests/functional/d/duplicate_argument_name_py3.py
/testbed/tests/functional/d/duplicate_bases.py
/testbed/tests/functional/d/duplicate_dict_literal_key.py
/testbed/tests/functional/d/duplicate_except.py
/testbed/tests/functional/d/duplicate_string_formatting_argument.py
/testbed/tests/functional/d/duplicate_value.py
/testbed/tests/functional/e/.#emacs_file_lock.py
/testbed/tests/functional/e/.#emacs_file_lock_by_conf.py
/testbed/tests/functional/e/.#emacs_file_lock_redefined_conf.py
/testbed/tests/functional/e/__init__.py
/testbed/tests/functional/e/e1101_9588_base_attr_aug_assign.py
/testbed/tests/functional/e/empty_docstring.py
/testbed/tests/functional/e/enum_self_defined_member_5138.py
/testbed/tests/functional/e/enum_self_defined_member_6805.py
/testbed/tests/functional/e/enum_subclasses.py
/testbed/tests/functional/e/eval_used.py
/testbed/tests/functional/e/exception_is_binary_op.py
/testbed/tests/functional/e/excess_escapes.py
/testbed/tests/functional/e/exec_used.py
/testbed/tests/functional/e/external_classmethod_crash.py
/testbed/tests/functional/ext/bad_builtin/bad_builtin_extension.py
/testbed/tests/functional/ext/bad_builtin/bad_builtins.py
/testbed/tests/functional/ext/broad_try_clause/broad_try_clause_extension.py
/testbed/tests/functional/ext/check_elif/check_elif.py
/testbed/tests/functional/ext/code_style/cs_consider_using_assignment_expr.py
/testbed/tests/functional/ext/code_style/cs_consider_using_namedtuple_or_dataclass.py
/testbed/tests/functional/ext/code_style/cs_consider_using_tuple.py
/testbed/tests/functional/ext/code_style/cs_py_version_35.py
/testbed/tests/functional/ext/comparetozero/comparetozero.py
/testbed/tests/functional/ext/comparison_placement/misplaced_comparison_constant.py
/testbed/tests/functional/ext/confusing_elif/confusing_elif.py
/testbed/tests/functional/ext/consider_ternary_expression/consider_ternary_expression.py
/testbed/tests/functional/ext/docparams/docparams.py
/testbed/tests/functional/ext/docparams/docparams_py38.py
/testbed/tests/functional/ext/docparams/missing_param_doc.py
/testbed/tests/functional/ext/docparams/parameter/missing_param_doc.py
/testbed/tests/functional/ext/docparams/parameter/missing_param_doc_required.py
/testbed/tests/functional/ext/docparams/parameter/missing_param_doc_required_Google.py
/testbed/tests/functional/ext/docparams/parameter/missing_param_doc_required_Numpy.py
/testbed/tests/functional/ext/docparams/parameter/missing_param_doc_required_Sphinx.py
/testbed/tests/functional/ext/docparams/parameter/missing_param_doc_required_min_length.py
/testbed/tests/functional/ext/docparams/parameter/missing_param_doc_required_no_doc_rgx_check_init.py
/testbed/tests/functional/ext/docparams/parameter/missing_param_doc_required_no_doc_rgx_check_none.py
/testbed/tests/functional/ext/docparams/parameter/missing_param_doc_required_no_doc_rgx_default.py
/testbed/tests/functional/ext/docparams/parameter/missing_param_doc_required_no_doc_rgx_test_all.py
/testbed/tests/functional/ext/docparams/raise/missing_raises_doc.py
/testbed/tests/functional/ext/docparams/raise/missing_raises_doc_Google.py
/testbed/tests/functional/ext/docparams/raise/missing_raises_doc_Numpy.py
/testbed/tests/functional/ext/docparams/raise/missing_raises_doc_Sphinx.py
/testbed/tests/functional/ext/docparams/raise/missing_raises_doc_required.py
/testbed/tests/functional/ext/docparams/raise/missing_raises_doc_required_Google.py
/testbed/tests/functional/ext/docparams/raise/missing_raises_doc_required_Numpy.py
/testbed/tests/functional/ext/docparams/raise/missing_raises_doc_required_Sphinx.py
/testbed/tests/functional/ext/docparams/raise/missing_raises_doc_required_exc_inheritance.py
/testbed/tests/functional/ext/docparams/return/missing_return_doc.py
/testbed/tests/functional/ext/docparams/return/missing_return_doc_Google.py
/testbed/tests/functional/ext/docparams/return/missing_return_doc_Numpy.py
/testbed/tests/functional/ext/docparams/return/missing_return_doc_Sphinx.py
/testbed/tests/functional/ext/docparams/return/missing_return_doc_required.py
/testbed/tests/functional/ext/docparams/return/missing_return_doc_required_Google.py
/testbed/tests/functional/ext/docparams/return/missing_return_doc_required_Numpy.py
/testbed/tests/functional/ext/docparams/return/missing_return_doc_required_Sphinx.py
/testbed/tests/functional/ext/docparams/useless_type_doc.py
/testbed/tests/functional/ext/docparams/yield/missing_yield_doc.py
/testbed/tests/functional/ext/docparams/yield/missing_yield_doc_Google.py
/testbed/tests/functional/ext/docparams/yield/missing_yield_doc_Numpy.py
/testbed/tests/functional/ext/docparams/yield/missing_yield_doc_Sphinx.py
/testbed/tests/functional/ext/docparams/yield/missing_yield_doc_required.py
/testbed/tests/functional/ext/docparams/yield/missing_yield_doc_required_Google.py
/testbed/tests/functional/ext/docparams/yield/missing_yield_doc_required_Numpy.py
/testbed/tests/functional/ext/docparams/yield/missing_yield_doc_required_Sphinx.py
/testbed/tests/functional/ext/docstyle/docstyle_first_line_empty.py
/testbed/tests/functional/ext/docstyle/docstyle_quotes.py
/testbed/tests/functional/ext/empty_comment/empty_comment.py
/testbed/tests/functional/ext/emptystring/empty_string_comparison.py
/testbed/tests/functional/ext/eq_without_hash/eq_without_hash.py
/testbed/tests/functional/ext/for_any_all/for_any_all.py
/testbed/tests/functional/ext/mccabe/mccabe.py
/testbed/tests/functional/ext/no_self_use/no_self_use.py
/testbed/tests/functional/ext/overlapping_exceptions/overlapping_exceptions.py
/testbed/tests/functional/ext/plugin_does_not_exists.py
/testbed/tests/functional/ext/private_import/private_import.py
/testbed/tests/functional/ext/redefined_loop_name/redefined_loop_name.py
/testbed/tests/functional/ext/redefined_loop_name/reused_outer_loop_variable.py
/testbed/tests/functional/ext/redefined_variable_type/redefined_variable_type.py
/testbed/tests/functional/ext/redefined_variable_type/regression_newtype_fstring.py
/testbed/tests/functional/ext/set_membership/use_set_membership.py
/testbed/tests/functional/ext/typing/typing_broken_callable.py
/testbed/tests/functional/ext/typing/typing_broken_callable_deprecated_alias.py
/testbed/tests/functional/ext/typing/typing_broken_callable_future_import.py
/testbed/tests/functional/ext/typing/typing_broken_noreturn.py
/testbed/tests/functional/ext/typing/typing_broken_noreturn_future_import.py
/testbed/tests/functional/ext/typing/typing_broken_noreturn_py372.py
/testbed/tests/functional/ext/typing/typing_consider_using_alias.py
/testbed/tests/functional/ext/typing/typing_consider_using_alias_without_future.py
/testbed/tests/functional/ext/typing/typing_consider_using_union.py
/testbed/tests/functional/ext/typing/typing_consider_using_union_py310.py
/testbed/tests/functional/ext/typing/typing_consider_using_union_without_future.py
/testbed/tests/functional/ext/typing/typing_deprecated_alias.py
/testbed/tests/functional/ext/while_used/while_used.py
/testbed/tests/functional/f/__init__.py
/testbed/tests/functional/f/f_string_without_interpolation.py
/testbed/tests/functional/f/fallback_import_disabled.py
/testbed/tests/functional/f/fallback_import_enabled.py
/testbed/tests/functional/f/first_arg.py
/testbed/tests/functional/f/fixme.py
/testbed/tests/functional/f/fixme_bad_formatting_1139.py
/testbed/tests/functional/f/forgotten_debug_statement_py37.py
/testbed/tests/functional/f/formatted_string_literal_with_if.py
/testbed/tests/functional/f/func_disable_linebased.py
/testbed/tests/functional/f/function_redefined.py
/testbed/tests/functional/f/function_redefined_2540.py
/testbed/tests/functional/f/future_import.py
/testbed/tests/functional/f/future_unicode_literals.py
/testbed/tests/functional/g/__init__.py
/testbed/tests/functional/g/generated_members.py
/testbed/tests/functional/g/generic_alias/__init__.py
/testbed/tests/functional/g/generic_alias/generic_alias_collections.py
/testbed/tests/functional/g/generic_alias/generic_alias_collections_py37.py
/testbed/tests/functional/g/generic_alias/generic_alias_collections_py37_with_typing.py
/testbed/tests/functional/g/generic_alias/generic_alias_mixed_py37.py
/testbed/tests/functional/g/generic_alias/generic_alias_mixed_py39.py
/testbed/tests/functional/g/generic_alias/generic_alias_postponed_evaluation_py37.py
/testbed/tests/functional/g/generic_alias/generic_alias_related.py
/testbed/tests/functional/g/generic_alias/generic_alias_related_py39.py
/testbed/tests/functional/g/generic_alias/generic_alias_side_effects.py
/testbed/tests/functional/g/generic_alias/generic_alias_typing.py
/testbed/tests/functional/g/genexp_in_class_scope.py
/testbed/tests/functional/g/genexpr_variable_scope.py
/testbed/tests/functional/g/globals.py
/testbed/tests/functional/i/__init__.py
/testbed/tests/functional/i/implicit/implicit_str_concat.py
/testbed/tests/functional/i/implicit/implicit_str_concat_latin1.py
/testbed/tests/functional/i/implicit/implicit_str_concat_multiline.py
/testbed/tests/functional/i/implicit/implicit_str_concat_utf8.py
/testbed/tests/functional/i/import_aliasing.py
/testbed/tests/functional/i/import_error.py
/testbed/tests/functional/i/import_itself.py
/testbed/tests/functional/i/import_outside_toplevel.py
/testbed/tests/functional/i/inconsistent/inconsistent_mro.py
/testbed/tests/functional/i/inconsistent/inconsistent_quotes.py
/testbed/tests/functional/i/inconsistent/inconsistent_quotes2.py
/testbed/tests/functional/i/inconsistent/inconsistent_returns.py
/testbed/tests/functional/i/inconsistent/inconsistent_returns_noreturn.py
/testbed/tests/functional/i/inference_crash_4692.py
/testbed/tests/functional/i/inherit_non_class.py
/testbed/tests/functional/i/init_is_generator.py
/testbed/tests/functional/i/init_not_called.py
/testbed/tests/functional/i/init_return_from_inner_function.py
/testbed/tests/functional/i/init_subclass_classmethod.py
/testbed/tests/functional/i/inner_classes.py
/testbed/tests/functional/i/invalid/invalid_all_format.py
/testbed/tests/functional/i/invalid/invalid_all_format_valid_1.py
/testbed/tests/functional/i/invalid/invalid_all_format_valid_2.py
/testbed/tests/functional/i/invalid/invalid_all_format_valid_3.py
/testbed/tests/functional/i/invalid/invalid_all_format_valid_4.py
/testbed/tests/functional/i/invalid/invalid_all_format_valid_5.py
/testbed/tests/functional/i/invalid/invalid_all_format_valid_6.py
/testbed/tests/functional/i/invalid/invalid_all_object.py
/testbed/tests/functional/i/invalid/invalid_bool_returned.py
/testbed/tests/functional/i/invalid/invalid_bytes_returned.py
/testbed/tests/functional/i/invalid/invalid_class_object.py
/testbed/tests/functional/i/invalid/invalid_enum_extension.py
/testbed/tests/functional/i/invalid/invalid_envvar_value.py
/testbed/tests/functional/i/invalid/invalid_exceptions/invalid_exceptions_caught.py
/testbed/tests/functional/i/invalid/invalid_exceptions/invalid_exceptions_raised.py
/testbed/tests/functional/i/invalid/invalid_format_returned.py
/testbed/tests/functional/i/invalid/invalid_getnewargs/invalid_getnewargs_ex_returned.py
/testbed/tests/functional/i/invalid/invalid_getnewargs/invalid_getnewargs_returned.py
/testbed/tests/functional/i/invalid/invalid_hash_returned.py
/testbed/tests/functional/i/invalid/invalid_index_returned.py
/testbed/tests/functional/i/invalid/invalid_length/invalid_length_hint_returned.py
/testbed/tests/functional/i/invalid/invalid_length/invalid_length_returned.py
/testbed/tests/functional/i/invalid/invalid_metaclass.py
/testbed/tests/functional/i/invalid/invalid_metaclass_py3.py
/testbed/tests/functional/i/invalid/invalid_name.py
/testbed/tests/functional/i/invalid/invalid_name/invalid_name_issue_3405.py
/testbed/tests/functional/i/invalid/invalid_name/invalid_name_module_level.py
/testbed/tests/functional/i/invalid/invalid_name/invalid_name_multinaming_style.py
/testbed/tests/functional/i/invalid/invalid_name/invalid_name_property.py
/testbed/tests/functional/i/invalid/invalid_overridden_method.py
/testbed/tests/functional/i/invalid/invalid_repr_returned.py
/testbed/tests/functional/i/invalid/invalid_sequence_index.py
/testbed/tests/functional/i/invalid/invalid_slice_index.py
/testbed/tests/functional/i/invalid/invalid_star_assignment_target.py
/testbed/tests/functional/i/invalid/invalid_str_returned.py
/testbed/tests/functional/i/invalid/invalid_unary_operand_type.py
/testbed/tests/functional/i/isinstance_second_argument.py
/testbed/tests/functional/i/iterable_context.py
/testbed/tests/functional/i/iterable_context_asyncio.py
/testbed/tests/functional/i/iterable_context_py3.py
/testbed/tests/functional/i/iterable_context_py36.py
/testbed/tests/functional/k/__init__.py
/testbed/tests/functional/k/keyword_arg_before_vararg.py
/testbed/tests/functional/l/__init__.py
/testbed/tests/functional/l/lambda_use_before_assign.py
/testbed/tests/functional/l/line/__init__.py
/testbed/tests/functional/l/line/line_endings.py
/testbed/tests/functional/l/line/line_too_long.py
/testbed/tests/functional/l/line/line_too_long_end_of_module.py
/testbed/tests/functional/l/line/line_too_long_with_utf8.py
/testbed/tests/functional/l/line/line_too_long_with_utf8_2.py
/testbed/tests/functional/l/literal_comparison.py
/testbed/tests/functional/l/logging/__init__.py
/testbed/tests/functional/l/logging/logging_format_interpolation.py
/testbed/tests/functional/l/logging/logging_format_interpolation_py36.py
/testbed/tests/functional/l/logging/logging_format_interpolation_style.py
/testbed/tests/functional/l/logging/logging_fstring_interpolation_py36.py
/testbed/tests/functional/l/logging/logging_fstring_interpolation_py37.py
/testbed/tests/functional/l/logging/logging_not_lazy.py
/testbed/tests/functional/l/logging/logging_not_lazy_module.py
/testbed/tests/functional/l/logging/logging_not_lazy_with_logger.py
/testbed/tests/functional/l/logging/logging_too_few_args.py
/testbed/tests/functional/l/logging/logging_too_many_args.py
/testbed/tests/functional/l/logical_tautology.py
/testbed/tests/functional/l/loopvar_in_dict_comp.py
/testbed/tests/functional/l/lost_exception.py
/testbed/tests/functional/m/__init__.py
/testbed/tests/functional/m/mapping_context.py
/testbed/tests/functional/m/mapping_context_py3.py
/testbed/tests/functional/m/member/member_checks.py
/testbed/tests/functional/m/member/member_checks_hints.py
/testbed/tests/functional/m/member/member_checks_ignore_none.py
/testbed/tests/functional/m/member/member_checks_inference_improvements.py
/testbed/tests/functional/m/member/member_checks_no_hints.py
/testbed/tests/functional/m/member/member_checks_opaque.py
/testbed/tests/functional/m/member/member_checks_py37.py
/testbed/tests/functional/m/member/member_checks_typed_annotations.py
/testbed/tests/functional/m/membership_protocol.py
/testbed/tests/functional/m/membership_protocol_py3.py
/testbed/tests/functional/m/metaclass_attr_access.py
/testbed/tests/functional/m/method_cache_max_size_none.py
/testbed/tests/functional/m/method_cache_max_size_none_py39.py
/testbed/tests/functional/m/method_hidden.py
/testbed/tests/functional/m/misplaced_bare_raise.py
/testbed/tests/functional/m/misplaced_format_function.py
/testbed/tests/functional/m/misplaced_future.py
/testbed/tests/functional/m/missing/missing_class_docstring.py
/testbed/tests/functional/m/missing/missing_docstring.py
/testbed/tests/functional/m/missing/missing_docstring_new_style.py
/testbed/tests/functional/m/missing/missing_final_newline.py
/testbed/tests/functional/m/missing/missing_function_docstring.py
/testbed/tests/functional/m/missing/missing_function_docstring_min_length.py
/testbed/tests/functional/m/missing/missing_function_docstring_rgx.py
/testbed/tests/functional/m/missing/missing_kwoa.py
/testbed/tests/functional/m/missing/missing_module_docstring.py
/testbed/tests/functional/m/missing/missing_module_docstring_disabled.py
/testbed/tests/functional/m/missing/missing_module_docstring_empty.py
/testbed/tests/functional/m/missing/missing_parentheses_for_call_in_test.py
/testbed/tests/functional/m/missing/missing_self_argument.py
/testbed/tests/functional/m/missing/missing_timeout.py
/testbed/tests/functional/m/mixin_class_rgx.py
/testbed/tests/functional/m/modified_iterating.py
/testbed/tests/functional/m/module___dict__.py
/testbed/tests/functional/m/monkeypatch_method.py
/testbed/tests/functional/m/multiple_imports.py
/testbed/tests/functional/m/multiple_statements.py
/testbed/tests/functional/m/multiple_statements_single_line.py
/testbed/tests/functional/n/__init__.py
/testbed/tests/functional/n/name/name_final.py
/testbed/tests/functional/n/name/name_final_snake_case.py
/testbed/tests/functional/n/name/name_good_bad_names_regex.py
/testbed/tests/functional/n/name/name_preset_snake_case.py
/testbed/tests/functional/n/name/name_styles.py
/testbed/tests/functional/n/namePresetCamelCase.py
/testbed/tests/functional/n/namedtuple_member_inference.py
/testbed/tests/functional/n/names_in__all__.py
/testbed/tests/functional/n/nan_comparison_check.py
/testbed/tests/functional/n/nested_blocks_issue1088.py
/testbed/tests/functional/n/nested_func_defined_in_loop.py
/testbed/tests/functional/n/new_style_class_py_30.py
/testbed/tests/functional/n/no/__init__.py
/testbed/tests/functional/n/no/no_classmethod_decorator.py
/testbed/tests/functional/n/no/no_dummy_redefined.py
/testbed/tests/functional/n/no/no_else_break.py
/testbed/tests/functional/n/no/no_else_continue.py
/testbed/tests/functional/n/no/no_else_raise.py
/testbed/tests/functional/n/no/no_else_return.py
/testbed/tests/functional/n/no/no_member.py
/testbed/tests/functional/n/no/no_member_assign_same_line.py
/testbed/tests/functional/n/no/no_member_binary_operations.py
/testbed/tests/functional/n/no/no_member_dataclasses.py
/testbed/tests/functional/n/no/no_member_if_statements.py
/testbed/tests/functional/n/no/no_member_imports.py
/testbed/tests/functional/n/no/no_member_nested_namedtuple.py
/testbed/tests/functional/n/no/no_member_subclassed_dataclasses.py
/testbed/tests/functional/n/no/no_method_argument_py38.py
/testbed/tests/functional/n/no/no_name_in_module.py
/testbed/tests/functional/n/no/no_self_argument.py
/testbed/tests/functional/n/no/no_self_argument_py37.py
/testbed/tests/functional/n/no/no_staticmethod_decorator.py
/testbed/tests/functional/n/no/no_warning_docstring.py
/testbed/tests/functional/n/non/__init__.py
/testbed/tests/functional/n/non/non_ascii_name.py
/testbed/tests/functional/n/non/non_ascii_name_backward_test_code.py
/testbed/tests/functional/n/non/non_ascii_name_backward_test_msg.py
/testbed/tests/functional/n/non/non_init_parent_called.py
/testbed/tests/functional/n/non/non_iterator_returned.py
/testbed/tests/functional/n/non/non_parent_init_called.py
/testbed/tests/functional/n/non/non_str_assignment_to_dunder_name.py
/testbed/tests/functional/n/non_ascii_import/__init__.py
/testbed/tests/functional/n/non_ascii_import/non_ascii_import.py
/testbed/tests/functional/n/non_ascii_import/non_ascii_import_as_bad.py
/testbed/tests/functional/n/non_ascii_import/non_ascii_import_as_okay.py
/testbed/tests/functional/n/non_ascii_import/non_ascii_import_from_as.py
/testbed/tests/functional/n/non_ascii_name/__init__.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_assignment_expressions.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_decorator.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_dict_kwargs.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_for_loop.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_function.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_function_argument_py38.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_function_argument_py39plus.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_inline_var.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_kwargs_py38.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_kwargs_py39plus.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_local.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_loł.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_pos_and_kwonly_function.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_staticmethod.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_try_except.py
/testbed/tests/functional/n/non_ascii_name/non_ascii_name_variable.py
/testbed/tests/functional/n/non_ascii_name_class/__init__.py
/testbed/tests/functional/n/non_ascii_name_class/non_ascii_name_class.py
/testbed/tests/functional/n/non_ascii_name_class/non_ascii_name_class_attribute.py
/testbed/tests/functional/n/non_ascii_name_class/non_ascii_name_class_constant.py
/testbed/tests/functional/n/non_ascii_name_class/non_ascii_name_class_method.py
/testbed/tests/functional/n/none_dunder_protocols.py
/testbed/tests/functional/n/none_dunder_protocols_py38.py
/testbed/tests/functional/n/nonexistent_operator.py
/testbed/tests/functional/n/nonlocal_and_global.py
/testbed/tests/functional/n/nonlocal_without_binding.py
/testbed/tests/functional/n/not_async_context_manager.py
/testbed/tests/functional/n/not_async_context_manager_py37.py
/testbed/tests/functional/n/not_callable.py
/testbed/tests/functional/n/not_context_manager.py
/testbed/tests/functional/n/not_in_loop.py
/testbed/tests/functional/o/__init__.py
/testbed/tests/functional/o/object_as_class_attribute.py
/testbed/tests/functional/o/overloaded_operator.py
/testbed/tests/functional/o/overridden_final_method_py38.py
/testbed/tests/functional/o/overridden_final_method_regression.py
/testbed/tests/functional/p/__init__.py
/testbed/tests/functional/p/pattern_matching.py
/testbed/tests/functional/p/postponed_evaluation_activated.py
/testbed/tests/functional/p/postponed_evaluation_activated_with_alias.py
/testbed/tests/functional/p/postponed_evaluation_not_activated.py
/testbed/tests/functional/p/postponed_evaluation_pep585.py
/testbed/tests/functional/p/postponed_evaluation_pep585_error.py
/testbed/tests/functional/p/postponed_evaluation_pep585_py39.py
/testbed/tests/functional/p/potential_index_error.py
/testbed/tests/functional/p/pragma_after_backslash.py
/testbed/tests/functional/p/preferred_module.py
/testbed/tests/functional/p/property_affectation_py26.py
/testbed/tests/functional/p/property_with_parameters.py
/testbed/tests/functional/p/protected_access.py
/testbed/tests/functional/p/protected_access_access_different_scopes.py
/testbed/tests/functional/p/protected_access_special_methods_off.py
/testbed/tests/functional/p/protected_access_special_methods_on.py
/testbed/tests/functional/p/protocol_classes.py
/testbed/tests/functional/p/protocol_classes_abstract.py
/testbed/tests/functional/p/py_version_35.py
/testbed/tests/functional/r/__init__.py
/testbed/tests/functional/r/raise_missing_from.py
/testbed/tests/functional/r/raising/raising_bad_type.py
/testbed/tests/functional/r/raising/raising_format_tuple.py
/testbed/tests/functional/r/raising/raising_non_exception.py
/testbed/tests/functional/r/raising/raising_self.py
/testbed/tests/functional/r/recursion/recursion_error_2667.py
/testbed/tests/functional/r/recursion/recursion_error_2836.py
/testbed/tests/functional/r/recursion/recursion_error_2861.py
/testbed/tests/functional/r/recursion/recursion_error_2899.py
/testbed/tests/functional/r/recursion/recursion_error_2906.py
/testbed/tests/functional/r/recursion/recursion_error_3152.py
/testbed/tests/functional/r/recursion/recursion_error_3159.py
/testbed/tests/functional/r/recursion/recursion_error_940.py
/testbed/tests/functional/r/recursion/recursion_error_crash.py
/testbed/tests/functional/r/recursion/recursion_error_crash_2683.py
/testbed/tests/functional/r/recursion/recursion_error_crash_astroid_623.py
/testbed/tests/functional/r/recursion/recursion_regression_2960.py
/testbed/tests/functional/r/redeclared_assigned_name.py
/testbed/tests/functional/r/redefine_loop.py
/testbed/tests/functional/r/redefined/redefined_argument_from_local.py
/testbed/tests/functional/r/redefined/redefined_builtin.py
/testbed/tests/functional/r/redefined/redefined_builtin_allowed.py
/testbed/tests/functional/r/redefined/redefined_except_handler.py
/testbed/tests/functional/r/redefined/redefined_outer_name_type_checking.py
/testbed/tests/functional/r/redefined/redefined_slots.py
/testbed/tests/functional/r/redundant_u_string_prefix.py
/testbed/tests/functional/r/redundant_unittest_assert.py
/testbed/tests/functional/r/regression/regression_1326_crash_uninferable.py
/testbed/tests/functional/r/regression/regression_2306_enum_value.py
/testbed/tests/functional/r/regression/regression_2443_duplicate_bases.py
/testbed/tests/functional/r/regression/regression_2913.py
/testbed/tests/functional/r/regression/regression_2937_ifexp.py
/testbed/tests/functional/r/regression/regression_3091.py
/testbed/tests/functional/r/regression/regression_3231_no_member_property.py
/testbed/tests/functional/r/regression/regression_3416_unused_argument_raise.py
/testbed/tests/functional/r/regression/regression_3507_typing_alias_isinstance.py
/testbed/tests/functional/r/regression/regression_3535_double_enum_inherit.py
/testbed/tests/functional/r/regression/regression_3595_notcallable_collections.py
/testbed/tests/functional/r/regression/regression_4083_sequence_index.py
/testbed/tests/functional/r/regression/regression_4221_object_instanceattr.py
/testbed/tests/functional/r/regression/regression_4358_unsubscriptable_enum.py
/testbed/tests/functional/r/regression/regression_4439.py
/testbed/tests/functional/r/regression/regression_4612_crash_pytest_fixture.py
/testbed/tests/functional/r/regression/regression_4680.py
/testbed/tests/functional/r/regression/regression_4688_duplicated_bases_member_hints.py
/testbed/tests/functional/r/regression/regression_4723.py
/testbed/tests/functional/r/regression/regression_4891.py
/testbed/tests/functional/r/regression/regression_6531_crash_index_error.py
/testbed/tests/functional/r/regression/regression___file___global.py
/testbed/tests/functional/r/regression/regression_implicit_none_with_no_return.py
/testbed/tests/functional/r/regression/regression_infer_call_result_3690.py
/testbed/tests/functional/r/regression/regression_issue_4631.py
/testbed/tests/functional/r/regression/regression_issue_4633.py
/testbed/tests/functional/r/regression/regression_no_member_1078.py
/testbed/tests/functional/r/regression/regression_no_value_for_parameter.py
/testbed/tests/functional/r/regression/regression_posonly_args.py
/testbed/tests/functional/r/regression/regression_properties_in_class_context.py
/testbed/tests/functional/r/regression/regression_property_no_member_2641.py
/testbed/tests/functional/r/regression/regression_property_no_member_3269.py
/testbed/tests/functional/r/regression/regression_property_no_member_844.py
/testbed/tests/functional/r/regression/regression_property_no_member_870.py
/testbed/tests/functional/r/regression/regression_property_slots_2439.py
/testbed/tests/functional/r/regression_02/regression_3866.py
/testbed/tests/functional/r/regression_02/regression_3979.py
/testbed/tests/functional/r/regression_02/regression_4660.py
/testbed/tests/functional/r/regression_02/regression_4982.py
/testbed/tests/functional/r/regression_02/regression_5030.py
/testbed/tests/functional/r/regression_02/regression_5048.py
/testbed/tests/functional/r/regression_02/regression_5244.py
/testbed/tests/functional/r/regression_02/regression_5408.py
/testbed/tests/functional/r/regression_02/regression_5461.py
/testbed/tests/functional/r/regression_02/regression_5479.py
/testbed/tests/functional/r/regression_02/regression_5776.py
/testbed/tests/functional/r/regression_02/regression_5801.py
/testbed/tests/functional/r/regression_02/regression_distutil_import_error_73.py
/testbed/tests/functional/r/regression_02/regression_enum_1734.py
/testbed/tests/functional/r/regression_02/regression_no_member_7631.py
/testbed/tests/functional/r/regression_02/regression_node_statement.py
/testbed/tests/functional/r/regression_02/regression_node_statement_two.py
/testbed/tests/functional/r/regression_02/regression_protected_access.py
/testbed/tests/functional/r/regression_02/regression_too_many_arguments_2335.py
/testbed/tests/functional/r/reimport.py
/testbed/tests/functional/r/reimported.py
/testbed/tests/functional/r/renamed_import_logging_not_lazy.py
/testbed/tests/functional/r/repeated_keyword.py
/testbed/tests/functional/r/return_in_init.py
/testbed/tests/functional/r/return_outside_function.py
/testbed/tests/functional/s/__init__.py
/testbed/tests/functional/s/self/self_assigning_variable.py
/testbed/tests/functional/s/self/self_cls_assignment.py
/testbed/tests/functional/s/shallow_copy_environ.py
/testbed/tests/functional/s/signature_differs.py
/testbed/tests/functional/s/simplifiable/simplifiable_condition.py
/testbed/tests/functional/s/simplifiable/simplifiable_if_expression.py
/testbed/tests/functional/s/simplifiable/simplifiable_if_statement.py
/testbed/tests/functional/s/simplify_chained_comparison.py
/testbed/tests/functional/s/singledispatch_functions.py
/testbed/tests/functional/s/singleton_comparison.py
/testbed/tests/functional/s/slots_checks.py
/testbed/tests/functional/s/socketerror_import.py
/testbed/tests/functional/s/star/star_needs_assignment_target.py
/testbed/tests/functional/s/star/star_needs_assignment_target_py37.py
/testbed/tests/functional/s/statement_without_effect.py
/testbed/tests/functional/s/statement_without_effect_py36.py
/testbed/tests/functional/s/stop_iteration_inside_generator.py
/testbed/tests/functional/s/string/string_formatting.py
/testbed/tests/functional/s/string/string_formatting_disable.py
/testbed/tests/functional/s/string/string_formatting_error.py
/testbed/tests/functional/s/string/string_formatting_failed_inference.py
/testbed/tests/functional/s/string/string_formatting_failed_inference_py35.py
/testbed/tests/functional/s/string/string_formatting_py3.py
/testbed/tests/functional/s/string/string_log_formatting.py
/testbed/tests/functional/s/subclassed_final_class_py38.py
/testbed/tests/functional/s/subprocess_popen_preexec_fn.py
/testbed/tests/functional/s/subprocess_run_check.py
/testbed/tests/functional/s/super/super_checks.py
/testbed/tests/functional/s/super/super_init_not_called.py
/testbed/tests/functional/s/super/super_init_not_called_extensions.py
/testbed/tests/functional/s/super/super_init_not_called_extensions_py310.py
/testbed/tests/functional/s/super/super_init_not_called_py38.py
/testbed/tests/functional/s/super/super_with_arguments.py
/testbed/tests/functional/s/super/super_without_brackets.py
/testbed/tests/functional/s/superfluous_parens.py
/testbed/tests/functional/s/superfluous_parens_walrus_py38.py
/testbed/tests/functional/s/suspicious_str_strip_call.py
/testbed/tests/functional/s/symlink/symlink_module/__init__.py
/testbed/tests/functional/s/symlink/symlink_module/symlink_module.py
/testbed/tests/functional/s/syntax/syntax_error.py
/testbed/tests/functional/s/syntax/syntax_error_jython.py
/testbed/tests/functional/s/sys_stream_regression_1004.py
/testbed/tests/functional/t/__init__.py
/testbed/tests/functional/t/ternary.py
/testbed/tests/functional/t/test_compile.py
/testbed/tests/functional/t/tokenize_error.py
/testbed/tests/functional/t/tokenize_error_jython.py
/testbed/tests/functional/t/too/__init__.py
/testbed/tests/functional/t/too/too_few_public_methods.py
/testbed/tests/functional/t/too/too_few_public_methods_37.py
/testbed/tests/functional/t/too/too_few_public_methods_excluded.py
/testbed/tests/functional/t/too/too_many_ancestors.py
/testbed/tests/functional/t/too/too_many_ancestors_ignored_parents.py
/testbed/tests/functional/t/too/too_many_arguments.py
/testbed/tests/functional/t/too/too_many_arguments_issue_1045.py
/testbed/tests/functional/t/too/too_many_arguments_overload.py
/testbed/tests/functional/t/too/too_many_boolean_expressions.py
/testbed/tests/functional/t/too/too_many_branches.py
/testbed/tests/functional/t/too/too_many_function_args.py
/testbed/tests/functional/t/too/too_many_instance_attributes.py
/testbed/tests/functional/t/too/too_many_instance_attributes_py37.py
/testbed/tests/functional/t/too/too_many_lines.py
/testbed/tests/functional/t/too/too_many_lines_disabled.py
/testbed/tests/functional/t/too/too_many_locals.py
/testbed/tests/functional/t/too/too_many_nested_blocks.py
/testbed/tests/functional/t/too/too_many_public_methods.py
/testbed/tests/functional/t/too/too_many_return_statements.py
/testbed/tests/functional/t/too/too_many_star_expressions.py
/testbed/tests/functional/t/too/too_many_statements.py
/testbed/tests/functional/t/trailing_comma_tuple.py
/testbed/tests/functional/t/trailing_newlines.py
/testbed/tests/functional/t/trailing_whitespaces.py
/testbed/tests/functional/t/try_except_raise.py
/testbed/tests/functional/t/try_except_raise_crash.py
/testbed/tests/functional/t/typedDict.py
/testbed/tests/functional/t/typevar_double_variance.py
/testbed/tests/functional/t/typevar_name_incorrect_variance.py
/testbed/tests/functional/t/typevar_name_mismatch.py
/testbed/tests/functional/t/typevar_naming_style_default.py
/testbed/tests/functional/t/typevar_naming_style_rgx.py
/testbed/tests/functional/t/typing_generic.py
/testbed/tests/functional/t/typing_use.py
/testbed/tests/functional/u/__init__.py
/testbed/tests/functional/u/unbalanced_tuple_unpacking.py
/testbed/tests/functional/u/unbalanced_tuple_unpacking_py30.py
/testbed/tests/functional/u/undefined/undefined_loop_variable.py
/testbed/tests/functional/u/undefined/undefined_loop_variable_py311.py
/testbed/tests/functional/u/undefined/undefined_loop_variable_py38.py
/testbed/tests/functional/u/undefined/undefined_variable.py
/testbed/tests/functional/u/undefined/undefined_variable_classes.py
/testbed/tests/functional/u/undefined/undefined_variable_crash_on_attribute.py
/testbed/tests/functional/u/undefined/undefined_variable_decorators.py
/testbed/tests/functional/u/undefined/undefined_variable_py30.py
/testbed/tests/functional/u/undefined/undefined_variable_py38.py
/testbed/tests/functional/u/undefined/undefined_variable_typing.py
/testbed/tests/functional/u/unexpected_keyword_arg.py
/testbed/tests/functional/u/unexpected_special_method_signature.py
/testbed/tests/functional/u/ungrouped_imports.py
/testbed/tests/functional/u/ungrouped_imports_isort_compatible.py
/testbed/tests/functional/u/ungrouped_imports_suppression.py
/testbed/tests/functional/u/unhashable_member.py
/testbed/tests/functional/u/unicode/unicode_bidi_commenting_out.py
/testbed/tests/functional/u/unicode/unicode_bidi_early_return.py
/testbed/tests/functional/u/unicode/unicode_bidi_pep672.py
/testbed/tests/functional/u/unidiomatic_typecheck.py
/testbed/tests/functional/u/uninferable_all_object.py
/testbed/tests/functional/u/unknown_encoding_jython.py
/testbed/tests/functional/u/unnecessary/unnecessary_comprehension.py
/testbed/tests/functional/u/unnecessary/unnecessary_dict_index_lookup.py
/testbed/tests/functional/u/unnecessary/unnecessary_direct_lambda_call.py
/testbed/tests/functional/u/unnecessary/unnecessary_dunder_call.py
/testbed/tests/functional/u/unnecessary/unnecessary_dunder_call_async_py310.py
/testbed/tests/functional/u/unnecessary/unnecessary_dunder_call_async_py39.py
/testbed/tests/functional/u/unnecessary/unnecessary_ellipsis.py
/testbed/tests/functional/u/unnecessary/unnecessary_lambda.py
/testbed/tests/functional/u/unnecessary/unnecessary_lambda_assignment.py
/testbed/tests/functional/u/unnecessary/unnecessary_lambda_assignment_py38.py
/testbed/tests/functional/u/unnecessary/unnecessary_list_index_lookup.py
/testbed/tests/functional/u/unnecessary/unnecessary_list_index_lookup_py38.py
/testbed/tests/functional/u/unnecessary/unnecessary_not.py
/testbed/tests/functional/u/unnecessary/unnecessary_pass.py
/testbed/tests/functional/u/unpacking/unpacking.py
/testbed/tests/functional/u/unpacking/unpacking_generalizations.py
/testbed/tests/functional/u/unpacking/unpacking_non_sequence.py
/testbed/tests/functional/u/unpacking/unpacking_non_sequence_py37.py
/testbed/tests/functional/u/unreachable.py
/testbed/tests/functional/u/unrecognized_inline_option.py
/testbed/tests/functional/u/unspecified_encoding_py38.py
/testbed/tests/functional/u/unsubscriptable_object.py
/testbed/tests/functional/u/unsubscriptable_value.py
/testbed/tests/functional/u/unsubscriptable_value_py37.py
/testbed/tests/functional/u/unsupported/unsupported_assignment_operation.py
/testbed/tests/functional/u/unsupported/unsupported_binary_operation.py
/testbed/tests/functional/u/unsupported/unsupported_delete_operation.py
/testbed/tests/functional/u/unsupported/unsupported_version_for_f_string.py
/testbed/tests/functional/u/unsupported/unsupported_version_for_final.py
/testbed/tests/functional/u/unused/__init__.py
/testbed/tests/functional/u/unused/unused_argument.py
/testbed/tests/functional/u/unused/unused_argument_py3.py
/testbed/tests/functional/u/unused/unused_global_variable1.py
/testbed/tests/functional/u/unused/unused_global_variable2.py
/testbed/tests/functional/u/unused/unused_global_variable3.py
/testbed/tests/functional/u/unused/unused_global_variable4.py
/testbed/tests/functional/u/unused/unused_import.py
/testbed/tests/functional/u/unused/unused_import_assigned_to.py
/testbed/tests/functional/u/unused/unused_import_class_def_keyword.py
/testbed/tests/functional/u/unused/unused_import_everything_disabled.py
/testbed/tests/functional/u/unused/unused_import_positional_only_py38.py
/testbed/tests/functional/u/unused/unused_import_py30.py
/testbed/tests/functional/u/unused/unused_module.py
/testbed/tests/functional/u/unused/unused_name_from_wildcard_import.py
/testbed/tests/functional/u/unused/unused_name_in_string_literal_type_annotation.py
/testbed/tests/functional/u/unused/unused_name_in_string_literal_type_annotation_py310.py
/testbed/tests/functional/u/unused/unused_name_in_string_literal_type_annotation_py38.py
/testbed/tests/functional/u/unused/unused_name_in_string_literal_type_annotation_py39.py
/testbed/tests/functional/u/unused/unused_private_member.py
/testbed/tests/functional/u/unused/unused_typing_imports.py
/testbed/tests/functional/u/unused/unused_variable.py
/testbed/tests/functional/u/unused/unused_variable_after_inference.py
/testbed/tests/functional/u/unused/unused_variable_py36.py
/testbed/tests/functional/u/unused/unused_variable_py38.py
/testbed/tests/functional/u/use/use_a_generator.py
/testbed/tests/functional/u/use/use_implicit_booleaness_not_comparison.py
/testbed/tests/functional/u/use/use_implicit_booleaness_not_len.py
/testbed/tests/functional/u/use/use_literal_dict.py
/testbed/tests/functional/u/use/use_literal_list.py
/testbed/tests/functional/u/use/use_maxsplit_arg.py
/testbed/tests/functional/u/use/use_sequence_for_iteration.py
/testbed/tests/functional/u/use/use_symbolic_message_instead.py
/testbed/tests/functional/u/use/used_before_assignment_except_handler_for_try_with_return_py38.py
/testbed/tests/functional/u/used/used_before_assignment.py
/testbed/tests/functional/u/used/used_before_assignment_488.py
/testbed/tests/functional/u/used/used_before_assignment_class_nested_under_function.py
/testbed/tests/functional/u/used/used_before_assignment_comprehension_homonyms.py
/testbed/tests/functional/u/used/used_before_assignment_conditional.py
/testbed/tests/functional/u/used/used_before_assignment_else_return.py
/testbed/tests/functional/u/used/used_before_assignment_except_handler_for_try_with_return.py
/testbed/tests/functional/u/used/used_before_assignment_issue1081.py
/testbed/tests/functional/u/used/used_before_assignment_issue2615.py
/testbed/tests/functional/u/used/used_before_assignment_issue4761.py
/testbed/tests/functional/u/used/used_before_assignment_issue626.py
/testbed/tests/functional/u/used/used_before_assignment_issue85.py
/testbed/tests/functional/u/used/used_before_assignment_issue853.py
/testbed/tests/functional/u/used/used_before_assignment_nonlocal.py
/testbed/tests/functional/u/used/used_before_assignment_py310.py
/testbed/tests/functional/u/used/used_before_assignment_py37.py
/testbed/tests/functional/u/used/used_before_assignment_type_annotations.py
/testbed/tests/functional/u/used/used_before_assignment_typing.py
/testbed/tests/functional/u/used/used_prior_global_declaration.py
/testbed/tests/functional/u/useless/useless_else_on_loop.py
/testbed/tests/functional/u/useless/useless_object_inheritance.py
/testbed/tests/functional/u/useless/useless_parent_delegation.py
/testbed/tests/functional/u/useless/useless_parent_delegation_py38.py
/testbed/tests/functional/u/useless/useless_return.py
/testbed/tests/functional/u/useless/useless_suppression.py
/testbed/tests/functional/u/useless/useless_with_lock.py
/testbed/tests/functional/u/using_constant_test.py
/testbed/tests/functional/w/__init__.py
/testbed/tests/functional/w/wildcard_import.py
/testbed/tests/functional/w/wildcard_import_allowed.py
/testbed/tests/functional/w/with_used_before_assign.py
/testbed/tests/functional/w/with_using_generator.py
/testbed/tests/functional/w/wrong_exception_operation.py
/testbed/tests/functional/w/wrong_import_order.py
/testbed/tests/functional/w/wrong_import_order2.py
/testbed/tests/functional/w/wro
```

---

## STEP 2

### RESPONSE
```
Let's look for files related to message templates and reporters:
```

### ACTION
```
find /testbed -type f -name "*.py" | grep -E "reporter|text.py" | xargs ls -la
```

### OBSERVATION
```
-rw-r--r-- 1 root root  1026 Oct 24 20:06 /testbed/pylint/reporters/__init__.py
-rw-r--r-- 1 root root  3453 Oct 24 20:06 /testbed/pylint/reporters/base_reporter.py
-rw-r--r-- 1 root root   725 Oct 24 20:06 /testbed/pylint/reporters/collecting_reporter.py
-rw-r--r-- 1 root root  3770 Oct 24 20:06 /testbed/pylint/reporters/json_reporter.py
-rw-r--r-- 1 root root  3761 Oct 24 20:06 /testbed/pylint/reporters/multi_reporter.py
-rw-r--r-- 1 root root  3067 Oct 24 20:06 /testbed/pylint/reporters/reports_handler_mix_in.py
-rw-r--r-- 1 root root 10598 Oct 24 20:06 /testbed/pylint/reporters/text.py
-rw-r--r-- 1 root root   310 Oct 24 20:06 /testbed/pylint/reporters/ureports/__init__.py
-rw-r--r-- 1 root root  3430 Oct 24 20:06 /testbed/pylint/reporters/ureports/base_writer.py
-rw-r--r-- 1 root root  5245 Oct 24 20:06 /testbed/pylint/reporters/ureports/nodes.py
-rw-r--r-- 1 root root  3606 Oct 24 20:06 /testbed/pylint/reporters/ureports/text_writer.py
-rw-r--r-- 1 root root  2414 Oct 24 20:06 /testbed/pylint/testutils/reporter_for_tests.py
-rw-r--r-- 1 root root  3717 Oct 24 20:06 /testbed/tests/functional/i/iterable_context.py
-rw-r--r-- 1 root root   440 Oct 24 20:06 /testbed/tests/functional/i/iterable_context_py3.py
-rw-r--r-- 1 root root  1135 Oct 24 20:06 /testbed/tests/functional/i/iterable_context_py36.py
-rw-r--r-- 1 root root  2091 Oct 24 20:06 /testbed/tests/functional/m/mapping_context.py
-rw-r--r-- 1 root root   364 Oct 24 20:06 /testbed/tests/functional/m/mapping_context_py3.py
-rw-r--r-- 1 root root   819 Oct 24 20:06 /testbed/tests/functional/r/regression/regression_properties_in_class_context.py
-rw-r--r-- 1 root root  4148 Oct 24 20:06 /testbed/tests/reporters/unittest_json_reporter.py
-rw-r--r-- 1 root root 13604 Oct 24 20:06 /testbed/tests/reporters/unittest_reporting.py
```

---

## STEP 3

### RESPONSE
```
Let's examine the text.py file in the reporters directory, as it's likely to contain the message template handling:
```

### ACTION
```
str_replace_editor view /testbed/pylint/reporters/text.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/pylint/reporters/text.py:
     1	# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
     2	# For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
     3	# Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt
     4	
     5	"""Plain text reporters:.
     6	
     7	:text: the default one grouping messages by module
     8	:colorized: an ANSI colorized text reporter
     9	"""
    10	
    11	from __future__ import annotations
    12	
    13	import os
    14	import re
    15	import sys
    16	import warnings
    17	from dataclasses import asdict, fields
    18	from typing import TYPE_CHECKING, Dict, NamedTuple, Optional, TextIO, cast, overload
    19	
    20	from pylint.message import Message
    21	from pylint.reporters import BaseReporter
    22	from pylint.reporters.ureports.text_writer import TextWriter
    23	from pylint.utils import _splitstrip
    24	
    25	if TYPE_CHECKING:
    26	    from pylint.lint import PyLinter
    27	    from pylint.reporters.ureports.nodes import Section
    28	
    29	
    30	class MessageStyle(NamedTuple):
    31	    """Styling of a message."""
    32	
    33	    color: str | None
    34	    """The color name (see `ANSI_COLORS` for available values)
    35	    or the color number when 256 colors are available.
    36	    """
    37	    style: tuple[str, ...] = ()
    38	    """Tuple of style strings (see `ANSI_COLORS` for available values)."""
    39	
    40	
    41	ColorMappingDict = Dict[str, MessageStyle]
    42	
    43	TITLE_UNDERLINES = ["", "=", "-", "."]
    44	
    45	ANSI_PREFIX = "\033["
    46	ANSI_END = "m"
    47	ANSI_RESET = "\033[0m"
    48	ANSI_STYLES = {
    49	    "reset": "0",
    50	    "bold": "1",
    51	    "italic": "3",
    52	    "underline": "4",
    53	    "blink": "5",
    54	    "inverse": "7",
    55	    "strike": "9",
    56	}
    57	ANSI_COLORS = {
    58	    "reset": "0",
    59	    "black": "30",
    60	    "red": "31",
    61	    "green": "32",
    62	    "yellow": "33",
    63	    "blue": "34",
    64	    "magenta": "35",
    65	    "cyan": "36",
    66	    "white": "37",
    67	}
    68	
    69	MESSAGE_FIELDS = {i.name for i in fields(Message)}
    70	"""All fields of the Message class."""
    71	
    72	
    73	def _get_ansi_code(msg_style: MessageStyle) -> str:
    74	    """Return ANSI escape code corresponding to color and style.
    75	
    76	    :param msg_style: the message style
    77	
    78	    :raise KeyError: if a nonexistent color or style identifier is given
    79	
    80	    :return: the built escape code
    81	    """
    82	    ansi_code = [ANSI_STYLES[effect] for effect in msg_style.style]
    83	    if msg_style.color:
    84	        if msg_style.color.isdigit():
    85	            ansi_code.extend(["38", "5"])
    86	            ansi_code.append(msg_style.color)
    87	        else:
    88	            ansi_code.append(ANSI_COLORS[msg_style.color])
    89	    if ansi_code:
    90	        return ANSI_PREFIX + ";".join(ansi_code) + ANSI_END
    91	    return ""
    92	
    93	
    94	@overload
    95	def colorize_ansi(
    96	    msg: str,
    97	    msg_style: MessageStyle | None = ...,
    98	) -> str:
    99	    ...
   100	
   101	
   102	@overload
   103	def colorize_ansi(
   104	    msg: str,
   105	    msg_style: str | None = ...,
   106	    style: str = ...,
   107	    *,
   108	    color: str | None = ...,
   109	) -> str:
   110	    # Remove for pylint 3.0
   111	    ...
   112	
   113	
   114	def colorize_ansi(
   115	    msg: str,
   116	    msg_style: MessageStyle | str | None = None,
   117	    style: str = "",
   118	    **kwargs: str | None,
   119	) -> str:
   120	    r"""colorize message by wrapping it with ANSI escape codes
   121	
   122	    :param msg: the message string to colorize
   123	
   124	    :param msg_style: the message style
   125	        or color (for backwards compatibility): the color of the message style
   126	
   127	    :param style: the message's style elements, this will be deprecated
   128	
   129	    :param \**kwargs: used to accept `color` parameter while it is being deprecated
   130	
   131	    :return: the ANSI escaped string
   132	    """
   133	    # TODO: 3.0: Remove deprecated typing and only accept MessageStyle as parameter
   134	    if not isinstance(msg_style, MessageStyle):
   135	        warnings.warn(
   136	            "In pylint 3.0, the colorize_ansi function of Text reporters will only accept a MessageStyle parameter",
   137	            DeprecationWarning,
   138	        )
   139	        color = kwargs.get("color")
   140	        style_attrs = tuple(_splitstrip(style))
   141	        msg_style = MessageStyle(color or msg_style, style_attrs)
   142	    # If both color and style are not defined, then leave the text as is
   143	    if msg_style.color is None and len(msg_style.style) == 0:
   144	        return msg
   145	    escape_code = _get_ansi_code(msg_style)
   146	    # If invalid (or unknown) color, don't wrap msg with ANSI codes
   147	    if escape_code:
   148	        return f"{escape_code}{msg}{ANSI_RESET}"
   149	    return msg
   150	
   151	
   152	class TextReporter(BaseReporter):
   153	    """Reports messages and layouts in plain text."""
   154	
   155	    name = "text"
   156	    extension = "txt"
   157	    line_format = "{path}:{line}:{column}: {msg_id}: {msg} ({symbol})"
   158	
   159	    def __init__(self, output: TextIO | None = None) -> None:
   160	        super().__init__(output)
   161	        self._modules: set[str] = set()
   162	        self._template = self.line_format
   163	        self._fixed_template = self.line_format
   164	        """The output format template with any unrecognized arguments removed."""
   165	
   166	    def on_set_current_module(self, module: str, filepath: str | None) -> None:
   167	        """Set the format template to be used and check for unrecognized arguments."""
   168	        template = str(self.linter.config.msg_template or self._template)
   169	
   170	        # Return early if the template is the same as the previous one
   171	        if template == self._template:
   172	            return
   173	
   174	        # Set template to the currently selected template
   175	        self._template = template
   176	
   177	        # Check to see if all parameters in the template are attributes of the Message
   178	        arguments = re.findall(r"\{(.+?)(:.*)?\}", template)
   179	        for argument in arguments:
   180	            if argument[0] not in MESSAGE_FIELDS:
   181	                warnings.warn(
   182	                    f"Don't recognize the argument '{argument[0]}' in the --msg-template. "
   183	                    "Are you sure it is supported on the current version of pylint?"
   184	                )
   185	                template = re.sub(r"\{" + argument[0] + r"(:.*?)?\}", "", template)
   186	        self._fixed_template = template
   187	
   188	    def write_message(self, msg: Message) -> None:
   189	        """Convenience method to write a formatted message with class default
   190	        template.
   191	        """
   192	        self_dict = asdict(msg)
   193	        for key in ("end_line", "end_column"):
   194	            self_dict[key] = self_dict[key] or ""
   195	
   196	        self.writeln(self._fixed_template.format(**self_dict))
   197	
   198	    def handle_message(self, msg: Message) -> None:
   199	        """Manage message of different type and in the context of path."""
   200	        if msg.module not in self._modules:
   201	            if msg.module:
   202	                self.writeln(f"************* Module {msg.module}")
   203	                self._modules.add(msg.module)
   204	            else:
   205	                self.writeln("************* ")
   206	        self.write_message(msg)
   207	
   208	    def _display(self, layout: Section) -> None:
   209	        """Launch layouts display."""
   210	        print(file=self.out)
   211	        TextWriter().format(layout, self.out)
   212	
   213	
   214	class ParseableTextReporter(TextReporter):
   215	    """A reporter very similar to TextReporter, but display messages in a form
   216	    recognized by most text editors :
   217	
   218	    <filename>:<linenum>:<msg>
   219	    """
   220	
   221	    name = "parseable"
   222	    line_format = "{path}:{line}: [{msg_id}({symbol}), {obj}] {msg}"
   223	
   224	    def __init__(self, output: TextIO | None = None) -> None:
   225	        warnings.warn(
   226	            f"{self.name} output format is deprecated. This is equivalent to --msg-template={self.line_format}",
   227	            DeprecationWarning,
   228	        )
   229	        super().__init__(output)
   230	
   231	
   232	class VSTextReporter(ParseableTextReporter):
   233	    """Visual studio text reporter."""
   234	
   235	    name = "msvs"
   236	    line_format = "{path}({line}): [{msg_id}({symbol}){obj}] {msg}"
   237	
   238	
   239	class ColorizedTextReporter(TextReporter):
   240	    """Simple TextReporter that colorizes text output."""
   241	
   242	    name = "colorized"
   243	    COLOR_MAPPING: ColorMappingDict = {
   244	        "I": MessageStyle("green"),
   245	        "C": MessageStyle(None, ("bold",)),
   246	        "R": MessageStyle("magenta", ("bold", "italic")),
   247	        "W": MessageStyle("magenta"),
   248	        "E": MessageStyle("red", ("bold",)),
   249	        "F": MessageStyle("red", ("bold", "underline")),
   250	        "S": MessageStyle("yellow", ("inverse",)),  # S stands for module Separator
   251	    }
   252	
   253	    def __init__(
   254	        self,
   255	        output: TextIO | None = None,
   256	        color_mapping: (
   257	            ColorMappingDict | dict[str, tuple[str | None, str]] | None
   258	        ) = None,
   259	    ) -> None:
   260	        super().__init__(output)
   261	        # TODO: 3.0: Remove deprecated typing and only accept ColorMappingDict as color_mapping parameter
   262	        if color_mapping and not isinstance(
   263	            list(color_mapping.values())[0], MessageStyle
   264	        ):
   265	            warnings.warn(
   266	                "In pylint 3.0, the ColorizedTextReporter will only accept ColorMappingDict as color_mapping parameter",
   267	                DeprecationWarning,
   268	            )
   269	            temp_color_mapping: ColorMappingDict = {}
   270	            for key, value in color_mapping.items():
   271	                color = value[0]
   272	                style_attrs = tuple(_splitstrip(value[1]))  # type: ignore[arg-type]
   273	                temp_color_mapping[key] = MessageStyle(color, style_attrs)
   274	            color_mapping = temp_color_mapping
   275	        else:
   276	            color_mapping = cast(Optional[ColorMappingDict], color_mapping)
   277	        self.color_mapping = color_mapping or ColorizedTextReporter.COLOR_MAPPING
   278	        ansi_terms = ["xterm-16color", "xterm-256color"]
   279	        if os.environ.get("TERM") not in ansi_terms:
   280	            if sys.platform == "win32":
   281	                # pylint: disable=import-outside-toplevel
   282	                import colorama
   283	
   284	                self.out = colorama.AnsiToWin32(self.out)
   285	
   286	    def _get_decoration(self, msg_id: str) -> MessageStyle:
   287	        """Returns the message style as defined in self.color_mapping."""
   288	        return self.color_mapping.get(msg_id[0]) or MessageStyle(None)
   289	
   290	    def handle_message(self, msg: Message) -> None:
   291	        """Manage message of different types, and colorize output
   292	        using ANSI escape codes.
   293	        """
   294	        if msg.module not in self._modules:
   295	            msg_style = self._get_decoration("S")
   296	            if msg.module:
   297	                modsep = colorize_ansi(f"************* Module {msg.module}", msg_style)
   298	            else:
   299	                modsep = colorize_ansi(f"************* {msg.module}", msg_style)
   300	            self.writeln(modsep)
   301	            self._modules.add(msg.module)
   302	        msg_style = self._get_decoration(msg.C)
   303	
   304	        msg.msg = colorize_ansi(msg.msg, msg_style)
   305	        msg.symbol = colorize_ansi(msg.symbol, msg_style)
   306	        msg.category = colorize_ansi(msg.category, msg_style)
   307	        msg.C = colorize_ansi(msg.C, msg_style)
   308	        self.write_message(msg)
   309	
   310	
   311	def register(linter: PyLinter) -> None:
   312	    linter.register_reporter(TextReporter)
   313	    linter.register_reporter(ParseableTextReporter)
   314	    linter.register_reporter(VSTextReporter)
   315	    linter.register_reporter(ColorizedTextReporter)
   316
```

---

## STEP 4

### RESPONSE
```
Now let's look at the base reporter class to understand how message templates are handled:
```

### ACTION
```
str_replace_editor view /testbed/pylint/reporters/base_reporter.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/pylint/reporters/base_reporter.py:
     1	# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
     2	# For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
     3	# Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt
     4	
     5	from __future__ import annotations
     6	
     7	import os
     8	import sys
     9	import warnings
    10	from typing import TYPE_CHECKING, TextIO
    11	from warnings import warn
    12	
    13	from pylint.message import Message
    14	from pylint.reporters.ureports.nodes import Text
    15	from pylint.utils import LinterStats
    16	
    17	if TYPE_CHECKING:
    18	    from pylint.lint.pylinter import PyLinter
    19	    from pylint.reporters.ureports.nodes import Section
    20	
    21	
    22	class BaseReporter:
    23	    """Base class for reporters.
    24	
    25	    symbols: show short symbolic names for messages.
    26	    """
    27	
    28	    extension = ""
    29	
    30	    name = "base"
    31	    """Name of the reporter."""
    32	
    33	    def __init__(self, output: TextIO | None = None) -> None:
    34	        if getattr(self, "__implements__", None):
    35	            warnings.warn(
    36	                "Using the __implements__ inheritance pattern for BaseReporter is no "
    37	                "longer supported. Child classes should only inherit BaseReporter",
    38	                DeprecationWarning,
    39	            )
    40	        self.linter: PyLinter
    41	        self.section = 0
    42	        self.out: TextIO = output or sys.stdout
    43	        self.messages: list[Message] = []
    44	        # Build the path prefix to strip to get relative paths
    45	        self.path_strip_prefix = os.getcwd() + os.sep
    46	
    47	    def handle_message(self, msg: Message) -> None:
    48	        """Handle a new message triggered on the current file."""
    49	        self.messages.append(msg)
    50	
    51	    def set_output(self, output: TextIO | None = None) -> None:
    52	        """Set output stream."""
    53	        # TODO: 3.0: Remove deprecated method
    54	        warn(
    55	            "'set_output' will be removed in 3.0, please use 'reporter.out = stream' instead",
    56	            DeprecationWarning,
    57	        )
    58	        self.out = output or sys.stdout
    59	
    60	    def writeln(self, string: str = "") -> None:
    61	        """Write a line in the output buffer."""
    62	        print(string, file=self.out)
    63	
    64	    def display_reports(self, layout: Section) -> None:
    65	        """Display results encapsulated in the layout tree."""
    66	        self.section = 0
    67	        if layout.report_id:
    68	            if isinstance(layout.children[0].children[0], Text):
    69	                layout.children[0].children[0].data += f" ({layout.report_id})"
    70	            else:
    71	                raise ValueError(f"Incorrect child for {layout.children[0].children}")
    72	        self._display(layout)
    73	
    74	    def _display(self, layout: Section) -> None:
    75	        """Display the layout."""
    76	        raise NotImplementedError()
    77	
    78	    def display_messages(self, layout: Section | None) -> None:
    79	        """Hook for displaying the messages of the reporter.
    80	
    81	        This will be called whenever the underlying messages
    82	        needs to be displayed. For some reporters, it probably
    83	        doesn't make sense to display messages as soon as they
    84	        are available, so some mechanism of storing them could be used.
    85	        This method can be implemented to display them after they've
    86	        been aggregated.
    87	        """
    88	
    89	    # Event callbacks
    90	
    91	    def on_set_current_module(self, module: str, filepath: str | None) -> None:
    92	        """Hook called when a module starts to be analysed."""
    93	
    94	    def on_close(
    95	        self,
    96	        stats: LinterStats,
    97	        previous_stats: LinterStats | None,
    98	    ) -> None:
    99	        """Hook called when a module finished analyzing."""
   100
```

---

## STEP 5

### RESPONSE
```
Let's also look at the Message class to understand its structure:
```

### ACTION
```
str_replace_editor view /testbed/pylint/message/message.py
```

### OBSERVATION
```
Here's the result of running `cat -n` on /testbed/pylint/message/message.py:
     1	# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
     2	# For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
     3	# Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt
     4	
     5	from __future__ import annotations
     6	
     7	from dataclasses import asdict, dataclass
     8	from warnings import warn
     9	
    10	from pylint.constants import MSG_TYPES
    11	from pylint.interfaces import UNDEFINED, Confidence
    12	from pylint.typing import MessageLocationTuple
    13	
    14	
    15	@dataclass(unsafe_hash=True)
    16	class Message:  # pylint: disable=too-many-instance-attributes
    17	    """This class represent a message to be issued by the reporters."""
    18	
    19	    msg_id: str
    20	    symbol: str
    21	    msg: str
    22	    C: str
    23	    category: str
    24	    confidence: Confidence
    25	    abspath: str
    26	    path: str
    27	    module: str
    28	    obj: str
    29	    line: int
    30	    column: int
    31	    end_line: int | None
    32	    end_column: int | None
    33	
    34	    def __init__(
    35	        self,
    36	        msg_id: str,
    37	        symbol: str,
    38	        location: tuple[str, str, str, str, int, int] | MessageLocationTuple,
    39	        msg: str,
    40	        confidence: Confidence | None,
    41	    ) -> None:
    42	        if not isinstance(location, MessageLocationTuple):
    43	            warn(
    44	                "In pylint 3.0, Messages will only accept a MessageLocationTuple as location parameter",
    45	                DeprecationWarning,
    46	            )
    47	            location = MessageLocationTuple(
    48	                location[0],
    49	                location[1],
    50	                location[2],
    51	                location[3],
    52	                location[4],
    53	                location[5],
    54	                None,
    55	                None,
    56	            )
    57	
    58	        self.msg_id = msg_id
    59	        self.symbol = symbol
    60	        self.msg = msg
    61	        self.C = msg_id[0]
    62	        self.category = MSG_TYPES[msg_id[0]]
    63	        self.confidence = confidence or UNDEFINED
    64	        self.abspath = location.abspath
    65	        self.path = location.path
    66	        self.module = location.module
    67	        self.obj = location.obj
    68	        self.line = location.line
    69	        self.column = location.column
    70	        self.end_line = location.end_line
    71	        self.end_column = location.end_column
    72	
    73	    def format(self, template: str) -> str:
    74	        """Format the message according to the given template.
    75	
    76	        The template format is the one of the format method :
    77	        cf. https://docs.python.org/2/library/string.html#formatstrings
    78	        """
    79	        return template.format(**asdict(self))
    80	
    81	    @property
    82	    def location(self) -> MessageLocationTuple:
    83	        return MessageLocationTuple(
    84	            self.abspath,
    85	            self.path,
    86	            self.module,
    87	            self.obj,
    88	            self.line,
    89	            self.column,
    90	            self.end_line,
    91	            self.end_column,
    92	        )
    93
```

---

## STEP 6

### RESPONSE
```
Now let's look at the issue described in the PR. The problem is that when using custom braces in the message template like `{{ "Category": "{category}" }}`, it doesn't work in Pylint 2.12.2 but worked in Pylint 1.7.

The issue is in the `text.py` file, specifically in the `on_set_current_module` method of the `TextReporter` class. The problem is in the regex pattern used to find arguments in the template.

Let's create a test script to reproduce the issue:
```

### ACTION
```
str_replace_editor create /testbed/test.py --file_text '"""Test file to reproduce the issue with custom braces in message template."""

# This will generate a convention warning
variable_name = "bad_name"

# This will generate an error
undefined_variable

# This will generate another error
print(another_undefined_variable)'
```

### OBSERVATION
```
File created successfully at: /testbed/test.py
```

---

## STEP 7

### RESPONSE
```
Let's create a script to reproduce the issue:
```

### ACTION
```
str_replace_editor create /testbed/reproduce.py --file_text '#!/usr/bin/env python3
"""Script to reproduce the issue with custom braces in message template."""

import subprocess
import sys

def run_pylint(template):
    """Run pylint with the given message template."""
    cmd = ["pylint", "test.py", f"--msg-template='"'"'{template}'"'"'"]
    print(f"Running: {'"'"' '"'"'.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    print("\nOutput:")
    print(result.stdout)
    print("\nErrors:")
    print(result.stderr)
    return result

# Test with the problematic template
template = '"'"'{{ "Category": "{category}" }}'"'"'
run_pylint(template)

# For comparison, test with a simple template
print("\n\nTesting with a simple template for comparison:")
simple_template = '"'"'{category}: {msg}'"'"'
run_pylint(simple_template)'
```

### OBSERVATION
```
File created successfully at: /testbed/reproduce.py
```

---

## STEP 8

### RESPONSE
```
Let's make the script executable and run it:
```

### ACTION
```
chmod +x /testbed/reproduce.py && python /testbed/reproduce.py
```

### OBSERVATION
```
Running: pylint test.py --msg-template='{{ "Category": "{category}" }}'

Output:
************* Module test
" }
" }
" }

-----------------------------------
Your code has been rated at 0.00/10



Errors:
/testbed/pylint/reporters/text.py:181: UserWarning: Don't recognize the argument '{ "Category"' in the --msg-template. Are you sure it is supported on the current version of pylint?
  warnings.warn(



Testing with a simple template for comparison:
Running: pylint test.py --msg-template='{category}: {msg}'

Output:
************* Module test
warning: Statement seems to have no effect
error: Undefined variable 'undefined_variable'
error: Undefined variable 'another_undefined_variable'

------------------------------------------------------------------
Your code has been rated at 0.00/10 (previous run: 0.00/10, +0.00)



Errors:
```

---

## STEP 9

### RESPONSE
```
Now we've confirmed the issue. The problem is in the regex pattern used to find arguments in the template. Let's fix it:
```

### ACTION
```
str_replace_editor str_replace /testbed/pylint/reporters/text.py   --old_str '        # Check to see if all parameters in the template are attributes of the Message
        arguments = re.findall(r"\{(.+?)(:.*)?\}", template)
        for argument in arguments:
            if argument[0] not in MESSAGE_FIELDS:
                warnings.warn(
                    f"Don'"'"'t recognize the argument '"'"'{argument[0]}'"'"' in the --msg-template. "
                    "Are you sure it is supported on the current version of pylint?"
                )
                template = re.sub(r"\{" + argument[0] + r"(:.*?)?\}", "", template)
        self._fixed_template = template' --new_str '        # Check to see if all parameters in the template are attributes of the Message
        # Use a regex that doesn'"'"'t match escaped braces (double braces)
        # Look for {name} or {name:format} but not {{name}} (escaped braces)
        arguments = []
        # First, find all potential arguments
        potential_args = re.findall(r"\{(.+?)(:.*)?\}", template)
        
        # Then filter out those that are inside escaped braces
        for i, arg in enumerate(potential_args):
            # Calculate position of this argument in the template
            if i == 0:
                pos = template.find("{" + arg[0])
            else:
                prev_arg = potential_args[i-1][0]
                prev_pos = template.find("{" + prev_arg)
                pos = template.find("{" + arg[0], prev_pos + 1)
            
            # Check if this is an escaped brace (preceded by another {)
            if pos > 0 and template[pos-1] == '"'"'{'"'"':
                # This is an escaped brace, skip it
                continue
            
            arguments.append(arg)
            
        for argument in arguments:
            if argument[0] not in MESSAGE_FIELDS:
                warnings.warn(
                    f"Don'"'"'t recognize the argument '"'"'{argument[0]}'"'"' in the --msg-template. "
                    "Are you sure it is supported on the current version of pylint?"
                )
                template = re.sub(r"\{" + argument[0] + r"(:.*?)?\}", "", template)
        self._fixed_template = template'
```

### OBSERVATION
```
The file /testbed/pylint/reporters/text.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/pylint/reporters/text.py:
   172	            return
   173	
   174	        # Set template to the currently selected template
   175	        self._template = template
   176	
   177	        # Check to see if all parameters in the template are attributes of the Message
   178	        # Use a regex that doesn't match escaped braces (double braces)
   179	        # Look for {name} or {name:format} but not {{name}} (escaped braces)
   180	        arguments = []
   181	        # First, find all potential arguments
   182	        potential_args = re.findall(r"\{(.+?)(:.*)?\}", template)
   183	        
   184	        # Then filter out those that are inside escaped braces
   185	        for i, arg in enumerate(potential_args):
   186	            # Calculate position of this argument in the template
   187	            if i == 0:
   188	                pos = template.find("{" + arg[0])
   189	            else:
   190	                prev_arg = potential_args[i-1][0]
   191	                prev_pos = template.find("{" + prev_arg)
   192	                pos = template.find("{" + arg[0], prev_pos + 1)
   193	            
   194	            # Check if this is an escaped brace (preceded by another {)
   195	            if pos > 0 and template[pos-1] == '{':
   196	                # This is an escaped brace, skip it
   197	                continue
   198	            
   199	            arguments.append(arg)
   200	            
   201	        for argument in arguments:
   202	            if argument[0] not in MESSAGE_FIELDS:
   203	                warnings.warn(
   204	                    f"Don't recognize the argument '{argument[0]}' in the --msg-template. "
   205	                    "Are you sure it is supported on the current version of pylint?"
   206	                )
   207	                template = re.sub(r"\{" + argument[0] + r"(:.*?)?\}", "", template)
   208	        self._fixed_template = template
   209	
   210	    def write_message(self, msg: Message) -> None:
   211	        """Convenience method to write a formatted message with class default
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 10

### RESPONSE
```
Now let's run our test script again to see if the issue is fixed:
```

### ACTION
```
python /testbed/reproduce.py
```

### OBSERVATION
```
Running: pylint test.py --msg-template='{{ "Category": "{category}" }}'

Output:
************* Module test
" }
" }
" }

------------------------------------------------------------------
Your code has been rated at 0.00/10 (previous run: 0.00/10, +0.00)



Errors:
/testbed/pylint/reporters/text.py:203: UserWarning: Don't recognize the argument '{ "Category"' in the --msg-template. Are you sure it is supported on the current version of pylint?
  warnings.warn(



Testing with a simple template for comparison:
Running: pylint test.py --msg-template='{category}: {msg}'

Output:
************* Module test
warning: Statement seems to have no effect
error: Undefined variable 'undefined_variable'
error: Undefined variable 'another_undefined_variable'

------------------------------------------------------------------
Your code has been rated at 0.00/10 (previous run: 0.00/10, +0.00)



Errors:
```

---

## STEP 11

### RESPONSE
```
We're still having an issue. Let's try a different approach. The problem is that our regex is still finding the wrong arguments. Let's modify our approach:
```

### ACTION
```
str_replace_editor str_replace /testbed/pylint/reporters/text.py   --old_str '        # Check to see if all parameters in the template are attributes of the Message
        # Use a regex that doesn'"'"'t match escaped braces (double braces)
        # Look for {name} or {name:format} but not {{name}} (escaped braces)
        arguments = []
        # First, find all potential arguments
        potential_args = re.findall(r"\{(.+?)(:.*)?\}", template)
        
        # Then filter out those that are inside escaped braces
        for i, arg in enumerate(potential_args):
            # Calculate position of this argument in the template
            if i == 0:
                pos = template.find("{" + arg[0])
            else:
                prev_arg = potential_args[i-1][0]
                prev_pos = template.find("{" + prev_arg)
                pos = template.find("{" + arg[0], prev_pos + 1)
            
            # Check if this is an escaped brace (preceded by another {)
            if pos > 0 and template[pos-1] == '"'"'{'"'"':
                # This is an escaped brace, skip it
                continue
            
            arguments.append(arg)
            
        for argument in arguments:
            if argument[0] not in MESSAGE_FIELDS:
                warnings.warn(
                    f"Don'"'"'t recognize the argument '"'"'{argument[0]}'"'"' in the --msg-template. "
                    "Are you sure it is supported on the current version of pylint?"
                )
                template = re.sub(r"\{" + argument[0] + r"(:.*?)?\}", "", template)
        self._fixed_template = template' --new_str '        # Check to see if all parameters in the template are attributes of the Message
        # We need to handle escaped braces (double braces) properly
        
        # First, replace all escaped braces with a temporary marker
        # This way we won'"'"'t match them in our regex
        temp_marker_open = "___TEMP_OPEN_BRACE___"
        temp_marker_close = "___TEMP_CLOSE_BRACE___"
        
        # Replace {{ with temp marker
        temp_template = template.replace("{{", temp_marker_open)
        # Replace }} with temp marker
        temp_template = temp_template.replace("}}", temp_marker_close)
        
        # Now find all arguments in the template that aren'"'"'t escaped
        arguments = re.findall(r"\{(.+?)(:.*)?\}", temp_template)
        
        # Process the arguments
        for argument in arguments:
            if argument[0] not in MESSAGE_FIELDS:
                warnings.warn(
                    f"Don'"'"'t recognize the argument '"'"'{argument[0]}'"'"' in the --msg-template. "
                    "Are you sure it is supported on the current version of pylint?"
                )
                # Remove this argument from the template
                temp_template = re.sub(r"\{" + argument[0] + r"(:.*?)?\}", "", temp_template)
        
        # Restore the escaped braces
        temp_template = temp_template.replace(temp_marker_open, "{{")
        temp_template = temp_template.replace(temp_marker_close, "}}")
        
        self._fixed_template = temp_template'
```

### OBSERVATION
```
The file /testbed/pylint/reporters/text.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/pylint/reporters/text.py:
   172	            return
   173	
   174	        # Set template to the currently selected template
   175	        self._template = template
   176	
   177	        # Check to see if all parameters in the template are attributes of the Message
   178	        # We need to handle escaped braces (double braces) properly
   179	        
   180	        # First, replace all escaped braces with a temporary marker
   181	        # This way we won't match them in our regex
   182	        temp_marker_open = "___TEMP_OPEN_BRACE___"
   183	        temp_marker_close = "___TEMP_CLOSE_BRACE___"
   184	        
   185	        # Replace {{ with temp marker
   186	        temp_template = template.replace("{{", temp_marker_open)
   187	        # Replace }} with temp marker
   188	        temp_template = temp_template.replace("}}", temp_marker_close)
   189	        
   190	        # Now find all arguments in the template that aren't escaped
   191	        arguments = re.findall(r"\{(.+?)(:.*)?\}", temp_template)
   192	        
   193	        # Process the arguments
   194	        for argument in arguments:
   195	            if argument[0] not in MESSAGE_FIELDS:
   196	                warnings.warn(
   197	                    f"Don't recognize the argument '{argument[0]}' in the --msg-template. "
   198	                    "Are you sure it is supported on the current version of pylint?"
   199	                )
   200	                # Remove this argument from the template
   201	                temp_template = re.sub(r"\{" + argument[0] + r"(:.*?)?\}", "", temp_template)
   202	        
   203	        # Restore the escaped braces
   204	        temp_template = temp_template.replace(temp_marker_open, "{{")
   205	        temp_template = temp_template.replace(temp_marker_close, "}}")
   206	        
   207	        self._fixed_template = temp_template
   208	
   209	    def write_message(self, msg: Message) -> None:
   210	        """Convenience method to write a formatted message with class default
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 12

### RESPONSE
```
Let's run our test script again to see if the issue is fixed:
```

### ACTION
```
python /testbed/reproduce.py
```

### OBSERVATION
```
Running: pylint test.py --msg-template='{{ "Category": "{category}" }}'

Output:
************* Module test
{ "Category": "warning" }
{ "Category": "error" }
{ "Category": "error" }

------------------------------------------------------------------
Your code has been rated at 0.00/10 (previous run: 0.00/10, +0.00)



Errors:



Testing with a simple template for comparison:
Running: pylint test.py --msg-template='{category}: {msg}'

Output:
************* Module test
warning: Statement seems to have no effect
error: Undefined variable 'undefined_variable'
error: Undefined variable 'another_undefined_variable'

------------------------------------------------------------------
Your code has been rated at 0.00/10 (previous run: 0.00/10, +0.00)



Errors:
```

---

## STEP 13

### RESPONSE
```
Great! It's working now. Let's test with a more complex template to make sure our fix is robust:
```

### ACTION
```
str_replace_editor str_replace /testbed/reproduce.py   --old_str '#!/usr/bin/env python3
"""Script to reproduce the issue with custom braces in message template."""

import subprocess
import sys

def run_pylint(template):
    """Run pylint with the given message template."""
    cmd = ["pylint", "test.py", f"--msg-template='"'"'{template}'"'"'"]
    print(f"Running: {'"'"' '"'"'.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    print("\nOutput:")
    print(result.stdout)
    print("\nErrors:")
    print(result.stderr)
    return result

# Test with the problematic template
template = '"'"'{{ "Category": "{category}" }}'"'"'
run_pylint(template)

# For comparison, test with a simple template
print("\n\nTesting with a simple template for comparison:")
simple_template = '"'"'{category}: {msg}'"'"'
run_pylint(simple_template)' --new_str '#!/usr/bin/env python3
"""Script to reproduce the issue with custom braces in message template."""

import subprocess
import sys

def run_pylint(template):
    """Run pylint with the given message template."""
    cmd = ["pylint", "test.py", f"--msg-template='"'"'{template}'"'"'"]
    print(f"Running: {'"'"' '"'"'.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    print("\nOutput:")
    print(result.stdout)
    print("\nErrors:")
    print(result.stderr)
    return result

# Test with the problematic template
template = '"'"'{{ "Category": "{category}" }}'"'"'
run_pylint(template)

# For comparison, test with a simple template
print("\n\nTesting with a simple template for comparison:")
simple_template = '"'"'{category}: {msg}'"'"'
run_pylint(simple_template)

# Test with a more complex template with multiple escaped braces
print("\n\nTesting with a complex template with multiple escaped braces:")
complex_template = '"'"'{{ "Category": "{category}", "Message": "{msg}", "Line": {line}, "Column": {column} }}'"'"'
run_pylint(complex_template)

# Test with a template that mixes escaped and non-escaped braces
print("\n\nTesting with a template that mixes escaped and non-escaped braces:")
mixed_template = '"'"'{{ "Info": {{ "Category": "{category}", "Message": "{msg}" }} }}'"'"'
run_pylint(mixed_template)'
```

### OBSERVATION
```
The file /testbed/reproduce.py has been edited. Here's the result of running `cat -n` on a snippet of /testbed/reproduce.py:
     1	#!/usr/bin/env python3
     2	"""Script to reproduce the issue with custom braces in message template."""
     3	
     4	import subprocess
     5	import sys
     6	
     7	def run_pylint(template):
     8	    """Run pylint with the given message template."""
     9	    cmd = ["pylint", "test.py", f"--msg-template='{template}'"]
    10	    print(f"Running: {' '.join(cmd)}")
    11	    result = subprocess.run(cmd, capture_output=True, text=True)
    12	    print("\nOutput:")
    13	    print(result.stdout)
    14	    print("\nErrors:")
    15	    print(result.stderr)
    16	    return result
    17	
    18	# Test with the problematic template
    19	template = '{{ "Category": "{category}" }}'
    20	run_pylint(template)
    21	
    22	# For comparison, test with a simple template
    23	print("\n\nTesting with a simple template for comparison:")
    24	simple_template = '{category}: {msg}'
    25	run_pylint(simple_template)
    26	
    27	# Test with a more complex template with multiple escaped braces
    28	print("\n\nTesting with a complex template with multiple escaped braces:")
    29	complex_template = '{{ "Category": "{category}", "Message": "{msg}", "Line": {line}, "Column": {column} }}'
    30	run_pylint(complex_template)
    31	
    32	# Test with a template that mixes escaped and non-escaped braces
    33	print("\n\nTesting with a template that mixes escaped and non-escaped braces:")
    34	mixed_template = '{{ "Info": {{ "Category": "{category}", "Message": "{msg}" }} }}'
    35	run_pylint(mixed_template)
Review the changes and make sure they are as expected. Edit the file again if necessary.
```

---

## STEP 14

### RESPONSE
```
Let's run our updated test script:
```

### ACTION
```
python /testbed/reproduce.py
```

### OBSERVATION
```
Running: pylint test.py --msg-template='{{ "Category": "{category}" }}'

Output:
************* Module test
{ "Category": "warning" }
{ "Category": "error" }
{ "Category": "error" }

------------------------------------------------------------------
Your code has been rated at 0.00/10 (previous run: 0.00/10, +0.00)



Errors:



Testing with a simple template for comparison:
Running: pylint test.py --msg-template='{category}: {msg}'

Output:
************* Module test
warning: Statement seems to have no effect
error: Undefined variable 'undefined_variable'
error: Undefined variable 'another_undefined_variable'

------------------------------------------------------------------
Your code has been rated at 0.00/10 (previous run: 0.00/10, +0.00)



Errors:



Testing with a complex template with multiple escaped braces:
Running: pylint test.py --msg-template='{{ "Category": "{category}", "Message": "{msg}", "Line": {line}, "Column": {column} }}'

Output:
************* Module test
{ "Category": "warning", "Message": "Statement seems to have no effect", "Line": 7, "Column": 0 }
{ "Category": "error", "Message": "Undefined variable 'undefined_variable'", "Line": 7, "Column": 0 }
{ "Category": "error", "Message": "Undefined variable 'another_undefined_variable'", "Line": 10, "Column": 6 }

------------------------------------------------------------------
Your code has been rated at 0.00/10 (previous run: 0.00/10, +0.00)



Errors:



Testing with a template that mixes escaped and non-escaped braces:
Running: pylint test.py --msg-template='{{ "Info": {{ "Category": "{category}", "Message": "{msg}" }} }}'

Output:
************* Module test
{ "Info": { "Category": "warning", "Message": "Statement seems to have no effect" } }
{ "Info": { "Category": "error", "Message": "Undefined variable 'undefined_variable'" } }
{ "Info": { "Category": "error", "Message": "Undefined variable 'another_undefined_variable'" } }

------------------------------------------------------------------
Your code has been rated at 0.00/10 (previous run: 0.00/10, +0.00)



Errors:
```

---

## STEP 15

### RESPONSE
```
Perfect! Our fix is working correctly for all test cases. Let's make sure we haven't broken anything else by running a simple test with the default template:
```

### ACTION
```
pylint test.py
```

### OBSERVATION
```
************* Module test
test.py:7:0: W0104: Statement seems to have no effect (pointless-statement)
test.py:7:0: E0602: Undefined variable 'undefined_variable' (undefined-variable)
test.py:10:6: E0602: Undefined variable 'another_undefined_variable' (undefined-variable)

------------------------------------------------------------------
Your code has been rated at 0.00/10 (previous run: 0.00/10, +0.00)
```

---

## STEP 16

### RESPONSE
```
Great! The default template is still working correctly.

Let's summarize what we did to fix the issue:

1. We identified the problem in the `on_set_current_module` method of the `TextReporter` class in `/testbed/pylint/reporters/text.py`.
2. The issue was that the regex pattern used to find arguments in the template was not handling escaped braces (double braces) correctly.
3. We implemented a solution that:
   - Temporarily replaces escaped braces with markers
   - Processes the template to find and validate arguments
   - Restores the escaped braces
   - Sets the fixed template

This approach ensures that escaped braces in the template are preserved and not treated as arguments to be validated against the Message fields.

The fix is minimal and focused on the specific issue, and it maintains backward compatibility with existing templates.
```

### ACTION
```
submit
```

### OBSERVATION
```
Thank you for your work on this issue. Please carefully follow the steps below to help review your changes.

1. If you made any changes to your code after running the reproduction script, please run the reproduction script again.
  If the reproduction script is failing, please revisit your changes and make sure they are correct.
  If you have already removed your reproduction script, please ignore this step.
2. Remove your reproduction script (if you haven't done so already).
3. If you have modified any TEST files, please revert them to the state they had before you started fixing the issue.
  You can do this with `git checkout -- /path/to/test/file.py`. Use below <diff> to find the files you need to revert.
4. Run the submit command again to confirm.

Here is a list of all of your changes:

<diff>
diff --git a/pylint/reporters/text.py b/pylint/reporters/text.py
index 29bd46798..ccb3f3887 100644
--- a/pylint/reporters/text.py
+++ b/pylint/reporters/text.py
@@ -175,15 +175,36 @@ class TextReporter(BaseReporter):
         self._template = template
 
         # Check to see if all parameters in the template are attributes of the Message
-        arguments = re.findall(r"\{(.+?)(:.*)?\}", template)
+        # We need to handle escaped braces (double braces) properly
+        
+        # First, replace all escaped braces with a temporary marker
+        # This way we won't match them in our regex
+        temp_marker_open = "___TEMP_OPEN_BRACE___"
+        temp_marker_close = "___TEMP_CLOSE_BRACE___"
+        
+        # Replace {{ with temp marker
+        temp_template = template.replace("{{", temp_marker_open)
+        # Replace }} with temp marker
+        temp_template = temp_template.replace("}}", temp_marker_close)
+        
+        # Now find all arguments in the template that aren't escaped
+        arguments = re.findall(r"\{(.+?)(:.*)?\}", temp_template)
+        
+        # Process the arguments
         for argument in arguments:
             if argument[0] not in MESSAGE_FIELDS:
                 warnings.warn(
                     f"Don't recognize the argument '{argument[0]}' in the --msg-template. "
                     "Are you sure it is supported on the current version of pylint?"
                 )
-                template = re.sub(r"\{" + argument[0] + r"(:.*?)?\}", "", template)
-        self._fixed_template = template
+                # Remove this argument from the template
+                temp_template = re.sub(r"\{" + argument[0] + r"(:.*?)?\}", "", temp_template)
+        
+        # Restore the escaped braces
+        temp_template = temp_template.replace(temp_marker_open, "{{")
+        temp_template = temp_template.replace(temp_marker_close, "}}")
+        
+        self._fixed_template = temp_template
 
     def write_message(self, msg: Message) -> None:
         """Convenience method to write a formatted message with class default
diff --git a/reproduce.py b/reproduce.py
new file mode 100755
index 000000000..6f4d5f402
--- /dev/null
+++ b/reproduce.py
@@ -0,0 +1,35 @@
+#!/usr/bin/env python3
+"""Script to reproduce the issue with custom braces in message template."""
+
+import subprocess
+import sys
+
+def run_pylint(template):
+    """Run pylint with the given message template."""
+    cmd = ["pylint", "test.py", f"--msg-template='{template}'"]
+    print(f"Running: {' '.join(cmd)}")
+    result = subprocess.run(cmd, capture_output=True, text=True)
+    print("\nOutput:")
+    print(result.stdout)
+    print("\nErrors:")
+    print(result.stderr)
+    return result
+
+# Test with the problematic template
+template = '{{ "Category": "{category}" }}'
+run_pylint(template)
+
+# For comparison, test with a simple template
+print("\n\nTesting with a simple template for comparison:")
+simple_template = '{category}: {msg}'
+run_pylint(simple_template)
+
+# Test with a more complex template with multiple escaped braces
+print("\n\nTesting with a complex template with multiple escaped braces:")
+complex_template = '{{ "Category": "{category}", "Message": "{msg}", "Line": {line}, "Column": {column} }}'
+run_pylint(complex_template)
+
+# Test with a template that mixes escaped and non-escaped braces
+print("\n\nTesting with a template that mixes escaped and non-escaped braces:")
+mixed_template = '{{ "Info": {{ "Category": "{category}", "Message": "{msg}" }} }}'
+run_pylint(mixed_template)
\ No newline at end of file
diff --git a/test.py b/test.py
new file mode 100644
index 000000000..f05febdb2
--- /dev/null
+++ b/test.py
@@ -0,0 +1,10 @@
+"""Test file to reproduce the issue with custom braces in message template."""
+
+# This will generate a convention warning
+variable_name = "bad_name"
+
+# This will generate an error
+undefined_variable
+
+# This will generate another error
+print(another_undefined_variable)
\ No newline at end of file

</diff>
```

---

## STEP 17

### RESPONSE
```
Let me clean up the test files and submit again:
```

### ACTION
```
rm /testbed/reproduce.py /testbed/test.py
```

---

## STEP 18

### ACTION
```
submit
```

### OBSERVATION
```
diff --git a/pylint/reporters/text.py b/pylint/reporters/text.py
index 29bd46798..ccb3f3887 100644
--- a/pylint/reporters/text.py
+++ b/pylint/reporters/text.py
@@ -175,15 +175,36 @@ class TextReporter(BaseReporter):
         self._template = template
 
         # Check to see if all parameters in the template are attributes of the Message
-        arguments = re.findall(r"\{(.+?)(:.*)?\}", template)
+        # We need to handle escaped braces (double braces) properly
+        
+        # First, replace all escaped braces with a temporary marker
+        # This way we won't match them in our regex
+        temp_marker_open = "___TEMP_OPEN_BRACE___"
+        temp_marker_close = "___TEMP_CLOSE_BRACE___"
+        
+        # Replace {{ with temp marker
+        temp_template = template.replace("{{", temp_marker_open)
+        # Replace }} with temp marker
+        temp_template = temp_template.replace("}}", temp_marker_close)
+        
+        # Now find all arguments in the template that aren't escaped
+        arguments = re.findall(r"\{(.+?)(:.*)?\}", temp_template)
+        
+        # Process the arguments
         for argument in arguments:
             if argument[0] not in MESSAGE_FIELDS:
                 warnings.warn(
                     f"Don't recognize the argument '{argument[0]}' in the --msg-template. "
                     "Are you sure it is supported on the current version of pylint?"
                 )
-                template = re.sub(r"\{" + argument[0] + r"(:.*?)?\}", "", template)
-        self._fixed_template = template
+                # Remove this argument from the template
+                temp_template = re.sub(r"\{" + argument[0] + r"(:.*?)?\}", "", temp_template)
+        
+        # Restore the escaped braces
+        temp_template = temp_template.replace(temp_marker_open, "{{")
+        temp_template = temp_template.replace(temp_marker_close, "}}")
+        
+        self._fixed_template = temp_template
 
     def write_message(self, msg: Message) -> None:
         """Convenience method to write a formatted message with class default

```

---

# GROUND TRUTH DATA

## Patch
```diff
diff --git a/pylint/reporters/text.py b/pylint/reporters/text.py
--- a/pylint/reporters/text.py
+++ b/pylint/reporters/text.py
@@ -175,7 +175,7 @@ def on_set_current_module(self, module: str, filepath: str | None) -> None:
         self._template = template
 
         # Check to see if all parameters in the template are attributes of the Message
-        arguments = re.findall(r"\{(.+?)(:.*)?\}", template)
+        arguments = re.findall(r"\{(\w+?)(:.*)?\}", template)
         for argument in arguments:
             if argument[0] not in MESSAGE_FIELDS:
                 warnings.warn(

```

