# Part I of the tutorial: the tools, on simpler algebras. Each entry: [style, text]
P1 = []
def T(s): P1.append(["Text", s])
def S(s): P1.append(["Section", s])
def SS(s): P1.append(["Subsection", s])
def I(s): P1.append(["Input", s])
def Item(s): P1.append(["Item", s])

S("Part I · The tools, on simpler algebras")
T("The Lab's language is nothing but definitions: each line tells the Wolfram kernel how to rewrite an expression of a certain shape. Five tools do all the work: = and := (store a rule), patterns (say which shapes a rule applies to), /: (attach a rule to the right symbol), attributes (change how the kernel treats arguments) and display rules (say how a result looks). Part I teaches each of them on an algebra far simpler than the paper's, so that the tool can be seen on its own. Part II then reads the language itself, block by block, with the same tools.")
I('''(* check: a claim and its test, printed as a line that ends True or False *)
check[label_String, test_] := Row[{Style[label, Bold], ":  ", TrueQ[test]}];''')

SS("0. The kernel's vocabulary, defined")
T("Short definitions of the Wolfram terms this notebook uses, for reference. Each is shown at work in the section named after it.")
T("Where rules are stored. Every definition is a rule lhs :> rhs (or lhs -> rhs) that the kernel files under one symbol. Which list it goes into depends only on where that symbol stands in lhs:")
Item("OwnValues[s]: rules whose left side is the symbol s itself. k = 3 stores HoldPattern[k] :> 3. (\u00a71)")
Item("DownValues[f]: rules whose left side has head f: f[x_] := x^2 stores HoldPattern[f[x_]] :> x^2. (\u00a71, \u00a73)")
Item("UpValues[g]: rules filed under a symbol g that appears inside the left side, as an argument or as the head of an argument: g /: h[g[x_]] := \u2026 is stored with g, not with h. This is how a rule for a protected function such as Plus is given to one's own symbol. (\u00a74)")
Item("SubValues[f]: rules whose left side has a compound head f[\u2026]: w[a_][b_] := a + b. The language's constructors gSE[2][x_, y_, t_] := \u2026 and lie[G_][c__] := \u2026 are sub-values. (Part II, \u00a72)")
Item("FormatValues[s]: display rules made by Format[\u2026] := \u2026; MakeBoxes rules are stored as up-values or down-values of MakeBoxes. (\u00a710)")
Item("Order of use: to evaluate h[a\u2081, \u2026, a\u2099], the kernel first tries the up-values of the symbols at the head of each argument, then the down-values (or sub-values) of the head h. Within one list, more specific rules come before more general ones. If no rule applies, the expression stays as it is.")
T("How rules are made. lhs = rhs (Set) evaluates rhs now and stores the result; lhs := rhs (SetDelayed) stores rhs unevaluated, to be evaluated at each use. g /: lhs = rhs and g /: lhs := rhs (TagSet, TagSetDelayed) do the same, filing the rule under g. lhs ^= rhs and lhs ^:= rhs (UpSet, UpSetDelayed) file it as an up-value of every symbol at the head of an argument of lhs. Clear[s] removes the rules of s; ClearAll[s] removes its rules and its attributes as well.")
T("Rules as data. a -> b (Rule) and a :> b (RuleDelayed) are expressions that store nothing until they are used: Replace[expr, rules] applies them to the whole of expr (or at a level given as a third argument), expr /. rules (ReplaceAll) to every part of expr. With :> the right side is evaluated only after the pattern has matched.")
T("Patterns. _ (Blank) matches one expression, __ (BlankSequence) one or more, ___ (BlankNullSequence) zero or more; _h matches an expression with head h. x_ names what it matches. p /; test (Condition) matches only if test is True; p?f (PatternTest) only if f[the match] is True; x_ : d (Optional) uses d when the argument is missing; p\u2081 | p\u2082 (Alternatives) matches either; name : p gives the whole match the name. HoldPattern[p] stops p from being evaluated before it is used. (\u00a72)")
T("Attributes, set with SetAttributes[s, \u2026] and read with Attributes[s], change how the kernel treats s. Protected: no new rules may be given to s (Plus, Times, D are protected). NHoldFirst: N does not touch the first argument (\u00a77). HoldAll, HoldFirst, HoldRest: the arguments are passed unevaluated. Flat and Orderless: s is associative and commutative (Plus and Times are both), so the kernel regroups and sorts its arguments before matching. Listable: s acts element by element on lists.")
T("Looking inside. FullForm[e] shows e without any display rules (a + b is Plus[a, b]); Head[e] is its head; Definition[s] prints every rule stored for s; Precedence[op] is how tightly an operator binds (the larger, the tighter).")
I('''ClearAll[k, f, g, h, w];
k = 3;                          (* an own-value of k *)
f[x_] := x^2;                   (* a down-value of f *)
g /: f[g[x_]] := "up-value";    (* an up-value of g, used when f meets g[...] *)
w[a_][b_] := a + b;             (* a sub-value of w *)
{OwnValues[k], DownValues[f], UpValues[g], SubValues[w]}''')
I('''{f[2], f[g[1]], w[1][2], h[g[1]], FullForm[x + 2 y]}''')
T("Expected: 4; \u201cup-value\u201d (the up-value of g is tried before the down-value of f, so f[g[1]] is not g[1]^2); 3; h[g[1]] left as it is (g's rule is for f only, and h has none); and Plus[x, Times[2, y]].")
I('''check["each kind of rule is stored in its own list", Length /@ {OwnValues[k], DownValues[f], UpValues[g], SubValues[w]} == {1, 1, 1, 1}]
check["up-values are tried before down-values", f[g[1]] === "up-value"]
check["an up-value applies only where it was written: h[g[1]] is left alone", h[g[1]] === Unevaluated[h[g[1]]] || MatchQ[h[g[1]], HoldPattern[h[g[_]]]]]
ClearAll[k, f, g, h, w];''')

SS("1. Set (=) and SetDelayed (:=): now, or every time")
T("Both store a rule of the form “when you see the left side, replace it by the right side”. The difference is when the right side is evaluated.")
Item("lhs = rhs (Set) evaluates rhs once, now, and stores the result.")
Item("lhs := rhs (SetDelayed) stores rhs unevaluated, and evaluates it afresh every time lhs is used.")
T("A counter makes the difference visible. Each evaluation of tick adds one to count:")
I('''count = 0;
tick := (count = count + 1);      (* := : the right side runs at every use *)
{tick, tick, tick}''')
T("Expected: {1, 2, 3}. The right side ran three times. Now the same with =:")
I('''count = 0;
once = (count = count + 1);       (* = : the right side ran once, here, and its value 1 was stored *)
{once, once, once}''')
T("Expected: {1, 1, 1}. The rules themselves can be inspected: OwnValues shows what is stored for a symbol. For tick it is the unevaluated expression (marked :>, RuleDelayed); for once it is the number 1 (marked ->, Rule).")
I('''{OwnValues[tick], OwnValues[once]}''')
T("For functions the same holds. f[x_] := Expand[(x + 1)^2] expands for each argument it is given; g[x_] = Expand[(x + 1)^2] expands once, when it is defined, with the symbol x, and stores the expanded polynomial. The results agree here, but the work is done at different times; when the right side depends on something that changes (a random number, the time, a global variable), they differ.")
I('''f[x_] := Expand[(x + 1)^2];
g[x_] = Expand[(x + 1)^2];
{DownValues[f], DownValues[g]}''')
I('''check["f and g agree at x = 3", f[3] == g[3] == 16]''')
T("Rule of thumb, followed throughout the language: definitions of functions use :=, so that each use computes with its own arguments; = is used only for data computed once, such as the table of groups.")

SS("2. Patterns: which shapes a rule applies to")
T("The left side of a definition is a pattern. A name followed by underscores matches a piece of an expression and gives it that name on the right side.")
Item("x_ matches exactly one argument; x__ one or more; x___ zero or more.")
Item("x_Integer matches only an integer (any head can follow the underscore: x_List, x_lieAlg).")
Item("x_?Positive matches only if Positive[x] is True (a test, after ?).")
Item("lhs /; condition matches only if the condition is True for the values found.")
Item("x_ : 3 gives x the default value 3 when the argument is missing.")
Item("A name used twice, as in same[x_, x_], matches only when both places hold the same expression.")
I('''{MatchQ[h[1, 2, 3], h[x__]], MatchQ[h[], h[x__]], MatchQ[h[], h[x___]],
 MatchQ[7, _Integer], MatchQ[-7, _?Positive], MatchQ[{1, 2}, {a_, b_} /; a < b]}''')
T("Expected: {True, False, True, True, False, True}. The head here is h, a symbol with no rules. With f it would go wrong: a pattern is itself evaluated before it is used, and f[x__] matches the rule f[x_] := … of §1 (its one argument is the pattern x__), so it would turn into Expand[(x__ + 1)^2] and the first answer would be False. HoldPattern[f[x__]] keeps a pattern from being evaluated (the check in §5 uses it, for the same reason). The repeated name and the default:")
I('''same[x_, x_] := "the same";
same[x_, y_] := "different";
area[r_, scale_ : 1] := scale Pi r^2;
{same[2, 2], same[2, 3], area[1], area[1, 2]}''')
T("Expected: {the same, different, π, 2π}. When several rules could apply, the kernel tries the more specific one first: same[x_, x_] is more specific than same[x_, y_], so it is tried first. The language relies on this ordering, and on conditions (/;), to choose between rules.")

SS("3. Down-values: rules stored with the head")
T("A definition f[x_] := … is stored as a down-value of f: a rule kept with the symbol at the head of the left side. DownValues[f] lists them. To evaluate f[3], the kernel looks among the down-values of f for a rule whose pattern matches.")
I('''ClearAll[fact];
fact[0] = 1;                                     (* a value for one argument: =, it never changes *)
fact[n_Integer?Positive] := n fact[n - 1];       (* the rule: :=, it runs for each n *)
{fact[5], fact[-1], DownValues[fact]}''')
T("Expected: 120, then fact[-1] left as it is (no rule matches a negative number, so nothing is rewritten), then the two stored rules, the specific one fact[0] first.")

SS("4. Up-values (/:): rules stored with the argument")
T("Now the tool this tutorial was written for. We want a small type of 2-vectors, vec[a, b], that can be added: vec[1, 2] + vec[3, 4] should become vec[4, 6]. The left side of that rule is a sum, whose head is Plus. A down-value would be stored with Plus, and Plus belongs to the system: it is Protected, so the kernel refuses.")
I('''Quiet@Check[vecA[a_, b_] + vecA[c_, d_] := vecA[a + c, b + d], "refused: Plus is Protected"]''')
T("Expected: refused: Plus is Protected (the kernel's message is SetDelayed::write). The way out is to store the rule with vec instead, the symbol that appears one level down in the left side. That is an up-value, and it is written with /: (TagSetDelayed):")
I('''ClearAll[vec];
vec /: vec[a_, b_] + vec[c_, d_] := vec[a + c, b + d];
{vec[1, 2] + vec[3, 4], UpValues[vec]}''')
T("Read vec /: lhs := rhs as “for vec, define lhs := rhs”. The tag, vec, says where the rule is stored. When the kernel meets vec[1, 2] + vec[3, 4], it looks first at the up-values of the arguments' heads, before the rules of Plus itself; it finds the rule with vec, and the sum becomes vec[4, 6]. Plus is never changed, and the rule is active only where a vec appears. This is how every operation of the language is defined: sums of Lie algebra elements, the bracket ⨯, the exponential, the wedge of forms, the group product ∘.")
T("Three further facts about up-values, each used by the language:")
Item("Plus is Flat and Orderless: a sum of three vectors is regrouped into pairs and sorted, so one rule for two summands adds any number of them.")
Item("lhs ^:= rhs (UpSetDelayed) is a shorter form that stores the rule with every head one level down; /: names the tag explicitly, which is clearer when several heads appear.")
Item("An up-value can be attached to any system function: D, Simplify, Exp, Cross, Equal. The language does exactly that.")
I('''check["three vectors add", vec[1, 2] + vec[3, 4] + vec[5, 6] == vec[9, 12]]''')

SS("5. Scalar multiplication, and why it needs a condition")
T("We want 2 vec[1, 3] to become vec[2, 6]. A first attempt:")
I('''ClearAll[vecB];
vecB /: vecB[a_, b_] + vecB[c_, d_] := vecB[a + c, b + d];
vecB /: c_ * vecB[a_, b_] := vecB[c a, c b];      (* first attempt: c can be anything *)
{2 vecB[1, 3], vecB[1, 2] vecB[3, 4]}''')
T("The first result is right. The second is wrong: a product of two vectors is not a scalar multiple, but the pattern c_ matched the first vector, and the kernel produced vecB[vecB[3, 4], 2 vecB[3, 4]], which the same rule then turned into vecB[vecB[3, 4], vecB[6, 8]]: nonsense. The cure is a condition saying that c must be free of vectors:")
I('''ClearAll[vec2];
vec2 /: vec2[a_, b_] + vec2[c_, d_] := vec2[a + c, b + d];
vec2 /: c_ * vec2[a_, b_] /; FreeQ[c, vec2] := vec2[c a, c b];
{2 vec2[1, 3], x vec2[1, 3], vec2[1, 2] vec2[3, 4]}''')
T("Expected: vec2[2, 6], vec2[x, 3 x], and the product of two vectors left alone. This is precisely the language's rule lieAlg /: c_ * lieAlg[G_, a_] /; FreeQ[c, lieAlg | gpForm | grpElem | Ad] := …; its condition also excludes forms, group elements and Ad, because a product with those means something else (a coefficient times ⅆp1, or Ad applied to a twist).")
I('''check["scalar multiples, and no false product", 2 vec2[1, 3] == vec2[2, 6] && MatchQ[vec2[1, 2] vec2[3, 4], HoldPattern[Times[_vec2, _vec2]]]]''')

SS("6. More up-values: equality, derivatives, simplification")
T("The same pattern of definition makes the vectors behave everywhere. Each line attaches one system function to vec2:")
I('''vec2 /: vec2[a_, b_] == vec2[c_, d_] := Simplify[a == c && b == d];
vec2 /: D[vec2[a_, b_], x__] := vec2[D[a, x], D[b, x]];
vec2 /: Simplify[vec2[a_, b_], o___] := vec2[Simplify[a, o], Simplify[b, o]];
{vec2[Sin[t]^2 + Cos[t]^2, 0] == vec2[1, 0], D[vec2[t^2, Sin[t]], t], Simplify[vec2[(x^2 - 1)/(x - 1), 0]]}''')
T("Expected: True; vec2[2 t, Cos[t]]; vec2[1 + x, 0]. The equality is mathematical, not literal: sin²t + cos²t equals 1. x__ in the derivative passes on any number of variables (D[v, t, t] is the second derivative), and o___ passes on options such as assumptions to Simplify.")

SS("7. Attributes: NHoldFirst")
T("N[…] turns exact numbers into decimals, everywhere in an expression, including in places where that does damage. Here a point carries the name of its group, grp[2] (a new name: g already has a rule from §1, and g[2] would evaluate to 9), and a list of coordinates:")
I('''ClearAll[pt, grp]; {N[pt[grp[2], {1/3, 2/3}]]}''')
T("Expected: pt[grp[2.], {0.333333, 0.666667}]. The name grp[2] has become grp[2.], a different expression: every rule written for grp[2] stops matching. The attribute NHoldFirst tells N to leave the first argument alone:")
I('''SetAttributes[pt, NHoldFirst];
{N[pt[grp[2], {1/3, 2/3}]], Attributes[pt]}''')
T("Expected: pt[grp[2], {0.333333, 0.666667}]. The language sets NHoldFirst on lieAlg, grpElem and gpForm for this reason: their first argument is a group's name (gSE[2]) or a form's degree (2), and must never become a decimal.")

SS("8. A toy Lie algebra, built the way the language builds \U0001D530\U0001D522(2)")
T("aff(1), the Lie algebra of the affine maps of the line x ↦ e^a x + b, is the smallest Lie algebra that is not commutative: its elements are pairs (a, b), and as matrices they are {{a, b}, {0, 0}}. Its bracket, the matrix commutator, is [(a₁, b₁), (a₂, b₂)] = (0, a₁ b₂ − a₂ b₁). The language builds \U0001D530\U0001D522(2) in exactly these steps: a head for elements, a hat (to the matrix), a vee (back), up-values for the vector space, the bracket as ⨯ through the commutator, and the exponential through the matrix exponential.")
I('''ClearAll[aff, affHat, affVee, affGroup];
SetAttributes[aff, NHoldFirst];
affHat[aff[a_, b_]] := {{a, b}, {0, 0}};                           (* the hat: element to matrix *)
affVee[m_?MatrixQ] := aff[m[[1, 1]], m[[1, 2]]];                   (* the vee: matrix to element *)
aff /: aff[a_, b_] + aff[c_, d_] := aff[a + c, b + d];
aff /: c_ * aff[a_, b_] /; FreeQ[c, aff] := aff[c a, c b];
aff /: Cross[x_aff, y_aff] := affVee[affHat[x] . affHat[y] - affHat[y] . affHat[x]];   (* the bracket *)
aff /: Exp[x_aff] := affGroup[Simplify[MatrixExp[affHat[x]]]];      (* to the group *)
X = aff[1, 0]; Y = aff[0, 1];
{X \\[Cross] Y, Y \\[Cross] X, Exp[t X], Exp[s Y]}''')
T("Expected: aff[0, 1] (that is, [X, Y] = Y), aff[0, −1], then the group elements: Exp[t X] is the scaling {{e^t, 0}, {0, 1}}, Exp[s Y] the translation {{1, s}, {0, 1}}. The checks are the laws every Lie bracket obeys:")
I('''Z = aff[p, q];
check["[X, Y] = Y", X \\[Cross] Y == Y]
check["antisymmetry: [X, Y] = -[Y, X]", X \\[Cross] Y == -1 (Y \\[Cross] X)]
check["Jacobi identity", Simplify[(X \\[Cross] (Y \\[Cross] Z)) + (Y \\[Cross] (Z \\[Cross] X)) + (Z \\[Cross] (X \\[Cross] Y))] == aff[0, 0]]
check["the group does not commute: scale then shift is not shift then scale",
  Exp[X][[1]] . Exp[Y][[1]] =!= Exp[Y][[1]] . Exp[X][[1]]]''')
T("Two notes on the code. Cross is the system function behind the operator ⨯ (typed Esc cross Esc); the up-value with aff gives it a meaning for these elements, as the language does for lieAlg. And the Jacobi check needs Simplify[…] before ==, because the bracket of symbolic elements returns unsimplified sums; the language's own Equal rule simplifies for this reason.")

SS("9. Pure functions, associations, and local names: Module, With, Block")
T("Three more constructions appear on almost every line of the language.")
Item("Pure functions. Function[{i, c}, body] is a function of two arguments without a name; #, #2 and & are its short form: (# + 1) & is the function that adds one. The language writes the table of each group with them, for example \"hat\" -> Function[c, {{0, -c[[3]], c[[1]]}, …}].")
Item("Associations. <|key -> value, …|> is a table looked up by key. A differential form is stored as one: ⅆx∧ⅆy is gpForm[2, <|{x, y} -> 1|>]. KeyValueMap[f, assoc] applies f to each key and value; Merge combines tables.")
Item("Local names. Module[{x, y}, body] makes x and y new, private names for the duration of body (the kernel renames them x$123, so that they can never collide with a name outside). With[{x = value}, body] puts a value in place of x before body is evaluated. Block[{x = value}, body] lends x a temporary value, and gives the old one back afterwards.")
I('''sq = Function[c, c^2]; add = #1 + #2 &;
table = <|{x, y} -> 1, {x} -> 3|>;
{sq[4], add[2, 5], table[{x, y}], KeyValueMap[Function[{k, v}, Length[k] v], table]}''')
I('''x = "outside";
{Module[{x = 1}, x + 1], x, With[{x = 2}, x^2], Block[{x = 3}, ToString[x]], x}''')
T("Expected: {16, 7, 1, {2, 3}} and {2, outside, 4, \u201c3\u201d, outside} (Block's answer is the string \u201c3\u201d, made by ToString while x was 3): the outside x is untouched each time. The word Module here means a scope of private names. In parametric L-systems (the companion notebook, Parametric grammars and modules) the same word means something different: a letter with its parameters, a(0, 1). The two meet when a production computes its successor with private intermediate values, inside a Module.")
I('''Clear[x];''')

SS("10. How results look: Format and MakeBoxes")
T("A result is an expression such as vec2[1, 2]; how it is shown on the screen is a separate rule. MakeBoxes says how to typeset it in a notebook; Format[…, InputForm] says how to write it as text, which is what a kernel answering in text (the Lab's kernel in the CCN Cloud) sends back. Both are up-values, and neither changes the expression itself.")
I('''vec2 /: MakeBoxes[vec2[a_, b_], fmt_] := RowBox[{"\\[LeftAngleBracket]", MakeBoxes[a, fmt], ",", MakeBoxes[b, fmt], "\\[RightAngleBracket]"}];
Format[vec2[a_, b_], InputForm] := OutputForm["<" <> ToString[a, InputForm] <> ", " <> ToString[b, InputForm] <> ">"];
{vec2[1, 2] + vec2[3, 4], ToString[vec2[1, 2], InputForm], FullForm[vec2[1, 2]]}''')
T("In a notebook the first result shows as ⟨4, 6⟩; as text it is <1, 2>; and FullForm shows what it really is, vec2[1, 2]. The language prints Lie algebra elements as (vx, vy, ω) with the algebra's name as a subscript, and forms as the paper writes them, in the same way.")
