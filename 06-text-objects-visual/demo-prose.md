# The History of Text Editing

## The Early Days

The first text editors were line editors. They worked on teleprinters and had no
concept of a screen. You would type a line number and a command, and the editor
would print back the result. It was primitive but revolutionary. Ed, the standard
Unix editor, is the grandfather of them all. Ken Thompson wrote it in 1969 as
part of the original Unix system at Bell Labs.

Bill Joy created ex in 1976 as an extended version of ed. It added many features
that we take for granted today. Then he built vi on top of ex, giving the world
its first full-screen editor on Unix. The name vi comes from the visual mode of
ex. Joy wrote vi in a weekend on a 300-baud modem connection. The slow connection
is why vi uses such short commands. Every keystroke had to count.

## The Modern Era

Bram Moolenaar released Vim in 1991 as an improved clone of vi. The name stands
for Vi IMproved. Over three decades, Vim accumulated an enormous feature set.
Text objects were added in Vim 5.2 in 1998. They changed everything. Suddenly
you could say "delete inside parentheses" or "change around quotes" and Vim
understood exactly what you meant. This was a paradigm shift in text editing.

Neovim forked from Vim in 2014 with the goal of modernizing the codebase. It
replaced the legacy scripting engine with Lua. It added a built-in LSP client
and tree-sitter integration. The community grew rapidly. Today Neovim is one
of the most popular editors among developers who value speed and extensibility.

## why text objects matter

text objects are the secret weapon of experienced vim users. they let you think
in terms of semantic units rather than character positions. instead of counting
how many characters to delete, you say "delete this word" or "change inside
these braces." THE COGNITIVE LOAD DROPS DRAMATICALLY.

CONSIDER THE DIFFERENCE: WITHOUT TEXT OBJECTS, YOU MIGHT TYPE `F"ldt"` TO DELETE
THE CONTENTS OF A QUOTED STRING. WITH TEXT OBJECTS, YOU SIMPLY TYPE `DI"`. THE
INTENT IS CLEARER AND THE COMMAND IS SHORTER. YOUR FINGERS LEARN THE GRAMMAR
AND YOUR BRAIN THINKS IN STRUCTURES, NOT POSITIONS.

## Paragraphs Are Text Objects Too

This is the first paragraph. It contains several sentences. Each sentence ends
with a period. Vim considers a sentence to end at a period, exclamation mark, or
question mark followed by whitespace. This is useful for prose editing.

This is the second paragraph. It is separated from the first by a blank line.
Vim treats blank-line-separated blocks as paragraphs. You can delete, yank, or
change entire paragraphs with `dap`, `yap`, or `cap`. Try it on this paragraph.

This is the third paragraph. Can you select just this paragraph with `vip`? Yes
you can! And then you can move to the other end of the selection with `o`. Or
you can reselect it after doing something else with `gv`. These motions compose
beautifully with text objects.

## Mixed Case Paragraph

The httpServer module exports a createServer function that returns an
HttpResponse object. The API_KEY and DATABASE_URL environment variables must be
set before calling initialize(). The XMLParser class handles both camelCase and
snake_case attribute names. Use the --verbose flag for DEBUG_MODE output.
