import re
core = open('gram_core.wl').read()
blk = re.split(r'\n(?=\(\* ---- )', core.strip())
G = []
def T(s): G.append(["Text", s])
def S(s): G.append(["Section", s])
def SS(s): G.append(["Subsection", s])
def I(s): G.append(["Input", s])
def Item(s): G.append(["Item", s])

I('''(* check: a claim and its test, printed as a line that ends True or False *)
check[label_String, test_] := Row[{Style[label, Bold], ":  ", TrueQ[test]}];''')
S("1. What a parametric grammar is")
T("An L-system rewrites a word letter by letter, all letters at once. A parametric L-system attaches numbers to the letters. Lindenmayer proposed it in 1974, to let continuous quantities (a length, an age, a concentration) travel with the letters instead of being coded by long runs of symbols; Prusinkiewicz and Hanan gave the definition used today in 1990, and The Algorithmic Beauty of Plants presents it in §1.10 (pp. 40–50). The section “Parametric grammars” of the Wikipedia article on L-systems summarises the same definition.")
Item("A module is a letter with parameters: A(a₁, a₂, …, aₙ), with A from an alphabet V and the aᵢ real numbers. A letter with no parameters is a module too.")
Item("A parametric word is a string of modules, such as B(2)A(4, 4).")
Item("A parametric 0L-system is G = ⟨V, Σ, ω, P⟩: the alphabet V, a set Σ of formal parameters (names such as x, y, t), the axiom ω (the first word), and a finite set P of productions.")
Item("A production is written predecessor : condition → successor, for example A(t) : t > 5 → B(t + 1)CD(t^0.5, t − 2). The predecessor is a letter with formal parameters; the condition is a logical expression in them (an empty condition, written *, is always true); the successor is a word whose parameters are arithmetic expressions in them.")
T("A production matches a module when three things hold: the letters are the same, the module has as many parameters as the predecessor has formal parameters, and the condition is true once the actual values are put in place of the formal ones, by position. The matching module is then replaced by the successor, with the same values put into its expressions. A module that no production matches is replaced by itself. All modules of a word are rewritten in the same step, each from the old word: that is one derivation step, written μ ⇒ ν.")
T("In a 2L-system (context-sensitive), a production may also look at the neighbours: A(x) < B(y) > C(z) : x + y + z > 10 → E((x + y)/2)F((y + z)/2) rewrites a B(y) whose left neighbour is an A and whose right neighbour is a C, and its condition and successor may use all three modules' parameters.")

S("2. The word “module”")
T("The word has three uses that meet in this notebook, and it is worth keeping them apart.")
Item("In botany and in the plant-modelling papers of Prusinkiewicz and colleagues, a module is a discrete constructional unit of a plant that is repeated as the plant develops: an internode, a leaf, a bud, an apex, a flower. The plant is a collection of modules, and its development is the birth, growth and death of modules.")
Item("In the formalism, a module is the symbol for one such unit: a letter with its parameters, A(a₁, …, aₙ). The parameters carry the unit's state (its length, age, width, concentration). A parametric word is the whole plant, module by module.")
Item("In the modelling languages built on the formalism, L+C (Karwowski and Prusinkiewicz, 2003) and L-Py (Boudon et al., 2012), a module is declared before it is used, with the names of its parameters: module Apex(age), Internode(length, radius). The declaration fixes the letter and the number of its parameters, which is what matching requires.")
Item("In Wolfram Language, Module[{x, y}, body] is something else: a lexical scope. It makes x and y private names for the duration of body (the kernel renames them x$123, so that they never collide with names outside). It has nothing to do with plants.")
T("The two meet in §7 below: a production whose successor needs intermediate values computes them inside a Wolfram Module, the way L+C lets a production run a block of C++ code before it produces its successor. So the grammar's modules are the data, and Wolfram's Module is one of the tools for writing the productions.")

S("3. Modules and words as Wolfram expressions")
T("The natural representation: a module A(a₁, …, aₙ) is the expression \"A\"[a₁, …, aₙ], whose head is the letter written as a string, and a word is a list of modules. A module with no parameters is \"C\"[]. Strings as heads have two virtues. Any letter can be a head, including the turtle's symbols + − & ^ / [ ] and the letters C, D, E and N, which as symbols are already taken by the system (D is the derivative, E the number e, N numerical evaluation). And a string head has no rules of its own, so nothing evaluates a module behind our back: \"D\"[3, 7] stays as it is.")
I(blk[0])
T("Call by call:")
Item("moduleRE: a regular expression for one module: one letter or turtle symbol, then optionally a parenthesised list of parameters. Group 1 is the letter, group 3 the parameters.")
Item("parseWord[s_String]: StringDelete removes spaces; StringCases finds every module, from left to right; for each, StringSplit cuts the parameters at the commas and ToExpression reads each as a number or expression. Apply then builds \"A\"[a₁, …]. The detour through $letter is needed because a string head cannot be written as \"$1\"[…] directly in the rule (the string \"$1\" would be applied, not the letter it stands for); the final /. puts the letter in place.")
Item("showModule and showWord: back to the book's notation, A(4,4), one module at a time, then joined. ToString[#, InputForm] writes each parameter as it would be typed.")
I('''w0 = parseWord["B(2)A(4,4)"]
{showWord[w0], parseWord["F(1)[+A(0.5)][-A(1/2)]"], Head /@ parseWord["CD(3,7)E"]}''')
T("Expected: {\"B\"[2], \"A\"[4, 4]}; then the word written back, B(2)A(4,4); the branching word as nine modules (the brackets and the two turns are modules with no parameters); and the heads C, D, E as strings.")
I('''check["parse and show are inverse", showWord[parseWord["B(2)A(4,4)C"]] == "B(2)A(4,4)C"]
check["a module with no parameters is \\"C\\"[]", parseWord["C"] === {"C"[]}]
check["string heads do not evaluate: D is not the derivative here", parseWord["D(3,7)"] === {"D"[3, 7]}]''')

S("4. Productions as rules")
T("A production pred : cond → succ becomes a delayed rule, pattern /; condition :> successor. Each part of the book's definition of matching is a part of the Wolfram pattern:")
Item("the same letter: the head of the pattern, \"A\"[…];")
Item("the same number of parameters: one blank per formal parameter, \"A\"[x_, y_] matches only modules with exactly two parameters;")
Item("the condition: /; y <= 3, evaluated with the module's values in place of x and y;")
Item("substitution by position: the named blanks x_ and y_ take the values in order, and :> (RuleDelayed) evaluates the successor afresh with them, every time the rule is used (Part I of the tutorial, §1).")
T("The successor is a list of modules. For production (1.6) of the book, A(t) : t > 5 → B(t + 1)CD(t^0.5, t − 2):")
I('''p16 = {"A"[t_] /; t > 5 :> {"B"[t + 1], "C"[], "D"[t^0.5, t - 2]}};
Replace["A"[9], p16]''')
T("Expected: {\"B\"[10], \"C\"[], \"D\"[3., 7]}, the book's B(10)CD(3, 7). (The book writes 3; 9^0.5 is the decimal 3. in the kernel, because 0.5 is a decimal.)")
I('''{Replace["A"[4], p16], Replace["A"[9, 1], p16], Replace["B"[9], p16]}''')
T("Expected: all three unchanged. A(4) fails the condition, A(9, 1) has two parameters where the predecessor has one, B(9) has another letter: the three ways a production can fail to match.")

S("5. Derivation: every module at once")
I(blk[1])
T("Call by call:")
Item("derive[prods_List][w_List]: for each module of w (the /@ maps over the list), Replace tries the productions in order and uses the first that matches. Append[prods, m_ :> {m}] adds a last rule that matches anything and returns it unchanged: the book's “a module replaces itself if no matching production is found”. Each module becomes a list, and Flatten[…, 1] joins the lists into the new word.")
Item("Every module is rewritten from the old word w, never from a partly rewritten one: this is the parallel rewriting of L-systems, and it comes for free from /@.")
Item("derivation[prods, axiom, n]: NestList applies derive n times and keeps every word: μ₀ = ω, μ₁, …, μₙ.")
T("The Wikipedia example, a(x, y) : x == 0 → a(1, y + 1)b(2, 3):")
I('''pw = {"a"[x_, y_] /; x == 0 :> {"a"[1, y + 1], "b"[2, 3]}};
{showWord[derive[pw][parseWord["a(0,2)"]]], showWord[derive[pw][parseWord["a(1,2)"]]]}''')
T("Expected: a(1,3)b(2,3), and a(1,2) unchanged, because its first parameter is not 0.")
T("The book's example (1.7), with four productions and the axiom B(2)A(4,4):")
I('''p17 = {"A"[x_, y_] /; y <= 3 :> {"A"[x*2, x + y]},
   "A"[x_, y_] /; y > 3 :> {"B"[x], "A"[x/y, 0]},
   "B"[x_] /; x < 1 :> {"C"[]},
   "B"[x_] /; x >= 1 :> {"B"[x - 1]}};
Column[showWord /@ derivation[p17, parseWord["B(2)A(4,4)"], 5]]''')
T("Expected, the strings of the book's Figure 1.34 and two more: B(2)A(4,4); B(1)B(4)A(1,0); B(0)B(3)A(2,1); CB(2)A(4,3); CB(1)A(8,7); CB(0)B(8)A(8/7,0). In the first step A(4, 4) has y = 4 > 3, so p2 applies and the word grows by one module; B(2) has x ≥ 1, so p4 counts it down. C has no production and stays.")
I('''check["(1.6): A(9) gives B(10)CD(3,7)", showWord[derive[p16][{"A"[9]}]] == "B(10)CD(3.,7)"]
check["(1.7), step 2", showWord[derivation[p17, parseWord["B(2)A(4,4)"], 2][[3]]] == "B(0)B(3)A(2,1)"]
check["Wikipedia: a(0,2) gives a(1,3)b(2,3)", derive[pw][parseWord["a(0,2)"]] === parseWord["a(1,3)b(2,3)"]]
check["a module with no matching production replaces itself", derive[p17][{"C"[], "Q"[1, 2]}] === {"C"[], "Q"[1, 2]}]''')

S("6. Context: parametric 2L-systems")
I(blk[2])
T("Call by call:")
Item("neighbours[w, i, ignore]: the triple {left neighbour, module i, right neighbour}. The two While loops step over modules whose letters are in the ignore list (the book's #ignore statement: modules that do not count as context, such as turtle commands or shapes attached to a cell). At either end of the word the missing neighbour is None.")
Item("derive2L[prods, ignore][w]: the same as derive, but each production is a rule for a triple: {left, pred, right} /; cond :> succ. A context-free production is written with blanks for the context, {_, \"A\"[t_], _}. The last rule {_, m_, _} :> {m} keeps an unmatched module. ignore_List : {} is optional, with the empty list as default.")
I('''pctx = {{"A"[x_], "B"[y_], "C"[z_]} /; x + y + z > 10 :> {"E"[(x + y)/2], "F"[(y + z)/2]}};
showWord[derive2L[pctx][parseWord["A(4)B(5)C(6)"]]]''')
T("Expected: A(4)E(9/2)F(11/2)C(6): B(5) has an A on its left and a C on its right, and 4 + 5 + 6 > 10, so it becomes E(4.5)F(5.5) as in the book (written here as exact fractions, because the parameters are integers). A(4) and C(6) have no production and stay.")
I('''check["the context is required: B(5) between A(4) and D(6) is not rewritten", derive2L[pctx][parseWord["A(4)B(5)D(6)"]] === parseWord["A(4)B(5)D(6)"]]
check["the condition is required: A(1)B(1)C(1) is not rewritten", derive2L[pctx][parseWord["A(1)B(1)C(1)"]] === parseWord["A(1)B(1)C(1)"]]
check["ignored letters are skipped when looking for context", derive2L[pctx, {"f"}][parseWord["A(4)fB(5)fC(6)"]] === parseWord["A(4)fE(9/2)F(11/2)fC(6)"]]''')

SS("Anabaena catenula with heterocysts (L-system 1.1)")
T("The book's example of a 2L-system with parameters: a filament of cells F(s, t, c), with s the cell's length, t its type (0 a heterocyst, 1 and 2 two kinds of vegetative cell) and c the concentration of a nitrogen compound. Vegetative cells grow and divide unequally (p1, p2); the compound diffuses between neighbours and decays (p3); a young cell whose concentration falls below CT becomes a heterocyst (p4), drawn as a disk H that grows (p5). The constants are the book's: CH = 900, CT = 0.4, ST = 3.9. The productions, as written in the book:")
I('''{CH, CT, ST} = {900, 0.4, 3.9};
anabaena = {
   {_, "F"[s_, t_, c_], _} /; t == 1 && s >= 6 :> {"F"[s/3*2, 2, c], "f"[1], "F"[s/3, 1, c]},
   {_, "F"[s_, t_, c_], _} /; t == 2 && s >= 6 :> {"F"[s/3, 2, c], "f"[1], "F"[s/3*2, 1, c]},
   {"F"[h_, i_, k_], "F"[s_, t_, c_], "F"[o_, p_, r_]} /; (s > ST || c > CT) :> {"F"[s + .1, t, c + 0.25*(k + r - 3*c)]},
   {"F"[h_, i_, k_], "F"[s_, t_, c_], "F"[o_, p_, r_]} /; ! (s > ST || c > CT) :> {"F"[0, 0, CH], "~"[], "H"[1]},
   {_, "H"[s_], _} /; s < 3 :> {"H"[s*1.1]}};
axiomA = {"-"[90], "F"[0, 0, CH], "F"[4, 1, CH], "F"[0, 0, CH]};
runBook = NestList[derive2L[anabaena, {"f", "~", "H"}], axiomA, 250];
heterocysts[w_] := Count[w, "F"[_, 0, _]];
{heterocysts /@ runBook[[{101, 151, 201, 251}]], Count[runBook[[251]], "F"[_, 1 | 2, _]]}''')
T("p1 and p2 match any F of type 1 or 2 regardless of context, so they are written with blanks on both sides; p3 and p4 need two F neighbours, and the cells at the ends, whose outer neighbour is the turtle command −(90) or nothing, keep their values. The book's #ignore f ∼ H becomes the ignore list {\"f\", \"~\", \"H\"}: gaps and disks are not context.")
T("Read literally, this system lets a heterocyst decay too. A heterocyst F(0, 0, CH) is matched by p3 (its concentration is above CT), so its concentration falls like any cell's; when it drops below CT, p4 turns it into a heterocyst again and puts a second disk on the first. Meanwhile its neighbours receive less of the compound, so young cells near it differentiate as well: after 250 steps more than a third of the cells are heterocysts (the first number list above), not the sparse, regular pattern of the book's Figure 1.35. The model's own hypothesis, stated in the book, is that heterocysts produce the compound. Restricting p3 and p4 to vegetative cells (t > 0), so that a heterocyst keeps the concentration CH, gives the regular pattern:")
I('''anabaenaV = anabaena;
anabaenaV[[3]] = {"F"[h_, i_, k_], "F"[s_, t_, c_], "F"[o_, p_, r_]} /; t > 0 && (s > ST || c > CT) :> {"F"[s + .1, t, c + 0.25*(k + r - 3*c)]};
anabaenaV[[4]] = {"F"[h_, i_, k_], "F"[s_, t_, c_], "F"[o_, p_, r_]} /; t > 0 && ! (s > ST || c > CT) :> {"F"[0, 0, CH], "~"[], "H"[1]};
run = NestList[derive2L[anabaenaV, {"f", "~", "H"}], axiomA, 220];
spacing[w_] := Length /@ Select[Split[Cases[w, "F"[_, t_, _] :> t], #1 != 0 && #2 != 0 &], FreeQ[#, 0] &];
{heterocysts /@ run[[{101, 151, 201, 221}]], Median[spacing[run[[221]]]]}''')
T("Expected: two heterocysts (the ends) for a long time, then new ones in between as the filament grows: 2, 3, 8 and 10 at steps 100, 150, 200 and 220. The median number of vegetative cells between two heterocysts is between 10 and 20 and stays there as the filament grows. Whether the book's program treated heterocysts this way (for instance through the shape H attached to them) is not stated in the text; the restriction t > 0 is ours, and the cell above shows why it is needed.")
I(blk[4])
I('''filamentLength[w_] := Total[Cases[w, "F"[s_, __] | "f"[s_] :> s]];
inRows[w_, width_ : 60] := With[{pic = anabaenaPicture[w, 20]},
   Column[Table[Show[pic, PlotRange -> {{k width, (k + 1) width}, {-1.3, 1.3}}, ImageSize -> 520], {k, 0, Floor[filamentLength[w]/width]}]]];
{Show[anabaenaPicture[run[[120]], 20], ImageSize -> 520], inRows[run[[180]]]}''')
T("The filament at step 120 (about 75 units long; its two end cells are the axiom's heterocysts, of length 0 and without a disk), and at step 180 (about 290 units, cut into rows of 60 like lines of text). Vegetative cells are boxes, darker for more of the compound (white is low); heterocysts are red disks. anabaenaPicture walks along the word, adding each cell's length s to the position x; f(1) leaves a gap of 1; H(s) draws a disk where the walk stands. inRows shows windows of the same picture with PlotRange, so all rows have the same scale.")
I('''check["the book's productions, read literally, make heterocysts multiply", heterocysts[runBook[[251]]] > 50]
check["with heterocysts kept at CH, they are spaced 10 to 20 cells apart", 10 <= Median[spacing[run[[221]]]] <= 20]''')

S("7. Turtle interpretation, and Module inside a production")
T("A word can be drawn by a turtle: F(a) moves forward a step of length a and draws, f(a) moves without drawing, +(a) turns left by a degrees and −(a) right, [ pushes the turtle's state and ] pops it. A symbol without a parameter uses the default step and angle (§1.10.3 of the book). The three-dimensional symbols &, ^, / and \\ are left for the companion work on the whole book; here the turtle is in the plane.")
I(blk[3])
Item("turtle2D[w, delta, step, start]: the state is the position p, the heading a in degrees and a stack st. Do walks through the word; Switch acts on the module's letter. If[Length[m] > 0, First[m], step] takes the first parameter if there is one, the default otherwise. Every F adds a segment {p, q} to lines. The result is Graphics of the lines.")
T("The book's “row of trees” (§1.10.3, Figure 1.37): a Koch-like construction on the hypotenuse of a right triangle, with p = 0.3, q = c − p and h = (pq)^0.5, and the angle 86° instead of 90° to make the structure visible. Here is where Wolfram's Module meets the grammar's modules: the successor needs the derived constants q and h, and a Module computes them as private intermediates, as an L+C production would in a block of C++ before produce:")
I('''rowOfTrees[c_, p_] := {"F"[x_] :> Module[{q = c - p, h = (p (c - p))^0.5},
     {"F"[x p], "+"[], "F"[x h], "-"[], "-"[], "F"[x h], "+"[], "F"[x q]}]};
rowDelayed[c_, p_] := Module[{q = c - p, h = (p (c - p))^0.5}, {
    "F"[x_, t_] /; t == 0 :> {"F"[x p, 2], "+"[], "F"[x h, 1], "-"[], "-"[], "F"[x h, 1], "+"[], "F"[x q, 0]},
    "F"[x_, t_] /; t > 0 :> {"F"[x, t - 1]}}];
{Show[turtle2D[Nest[derive[rowOfTrees[1, 0.3]], {"F"[1]}, 5], 86, 1, {{0, 0}, 0}], ImageSize -> 240],
 Show[turtle2D[Nest[derive[rowDelayed[1, 0.3]], {"F"[1, 0]}, 10], 86, 1, {{0, 0}, 0}], ImageSize -> 240]}''')
T("Two ways of using Module, both legitimate. In rowOfTrees the Module is inside the successor, so q and h are computed each time the production is applied (cheap here, but in a real model the intermediate might depend on x). In rowDelayed the Module surrounds the productions and computes q and h once; Wolfram puts their values into the rules before they are stored. The second curve delays the rewriting of short segments with a second parameter t, a counter that p2 decreases, so that every edge is replaced only when its turn comes: it fills the triangle evenly (the book's Figure 1.37b).")
I('''check["after one step the row of trees has four segments, of lengths p, h, h, q", Cases[derive[rowOfTrees[1, 0.3]][{"F"[1]}], "F"[a_] :> a] == {0.3, Sqrt[0.21], Sqrt[0.21], 0.7}]
check["the segment lengths satisfy p + q = c and h^2 = p q", With[{p = 0.3, q = 0.7, h = Sqrt[0.21]}, p + q == 1 && Abs[h^2 - p q] < 10^-12]]''')
T("The branching pattern (1.9), A(s) → F(s)[+A(s/R)][−A(s/R)] with R = 1.456 and δ = 85°, and its developmental twin (1.10), A → F(1)[+A][−A], F(s) → F(s R), side by side for steps 1 to 6. In (1.9) each new segment is shorter; in (1.10) each new segment has length 1 and every old one grows by the factor R: the same shapes, at growing scales, which is how a tree grows.")
I('''R = 1.456;
p19 = {"A"[s_] :> {"F"[s], "["[], "+"[], "A"[s/R], "]"[], "["[], "-"[], "A"[s/R], "]"[]}};
p110 = {"A"[] :> {"F"[1], "["[], "+"[], "A"[], "]"[], "["[], "-"[], "A"[], "]"[]}, "F"[s_] :> {"F"[s R]}};
Grid[{Table[Show[turtle2D[Nest[derive[p19], {"A"[1]}, n], 85], ImageSize -> 60], {n, 6}],
      Table[Show[turtle2D[Nest[derive[p110], {"A"[]}, n], 85], ImageSize -> 60 1.2^n], {n, 6}]}]''')
I('''check["(1.9) and (1.10) give the same shape up to scale", With[{n = 6},
   Module[{a = Cases[Nest[derive[p19], {"A"[1]}, n], "F"[s_] :> s], b = Cases[Nest[derive[p110], {"A"[]}, n], "F"[s_] :> s]},
    Length[a] == Length[b] && Max[Abs[b/Max[b] - a/Max[a]]] < 10^-9]]]''')
T("The test compares the lists of segment lengths, which come in the same order in both words: scaled to the longest, they agree. The words differ only in the way the lengths are carried, as parameters fixed at birth or grown in place.")

S("8. Plants: the turtle in space")
T("The book's Chapter 2 models trees with parametric L-systems drawn by a turtle in three dimensions. The turtle carries a position and three unit vectors: its heading H, left L and up U (columns of the matrix M below), with y pointing up, as in the book. The parametric symbols use their first parameter as an angle in degrees:")
Item("+(a) and \u2212(a) turn around U; &(a) and ^(a) pitch down and up around L; \\(a) and /(a) roll around H; | turns around (180\u00b0). Each multiplies M on the right by the book's rotation matrix R_U, R_L or R_H (\u00a71.5).")
Item("!(w) sets the width of the segments that follow; F(l) draws a segment of length l with the current width.")
Item("$ rolls the turtle around its heading until L is horizontal: L = (V \u00d7 H)/|V \u00d7 H| and U = H \u00d7 L, with V the vertical. This keeps branch planes \u201cclosest to a horizontal plane\u201d, as Honda's model requires.")
Item("Tropism: after each F, the heading turns toward a vector T (gravity, wind) by the angle \u03b1 = e|H \u00d7 T|, around the axis H \u00d7 T. e is the branch's susceptibility to bending (the option \"Elasticity\").")
I(blk[5])
T("Call by call: rotU, rotL and rotH are the book's three rotation matrices. In turtle3D, M = M . rotU[\u2026] turns the frame, because the new heading, left and up vectors are the old ones combined by the rotation's columns. The stack st keeps {p, M, wd}: a branch restores the width too. RotationMatrix[a, ax] . M bends the whole frame for tropism. At the end, the segments are grouped by width (GroupBy) and each group is one Line, drawn thicker for wider branches.")
SS("Honda's monopodial trees (Figure 2.6)")
T("A main axis A produces, at each step, a segment F and a lateral apex B, then rolls by the divergence angle d = 137.5\u00b0; laterals B and C alternate left and right. r1 and r2 are the contraction ratios of the main and lateral segments, a0 and a2 the branching angles, and wr = 0.707 the width ratio from Leonardo da Vinci's rule that the daughters' cross-sections add up to the mother's (2 w\u2082\u00b2 = w\u2081\u00b2). The four trees use the four rows of the book's Table 2.1.")
I('''honda[r1_, r2_, a0_, a2_, d_ : 137.5, wr_ : 0.707] := {
   "A"[l_, w_] :> {"!"[w], "F"[l], "["[], "&"[a0], "B"[l r2, w wr], "]"[], "/"[d], "A"[l r1, w wr]},
   "B"[l_, w_] :> {"!"[w], "F"[l], "["[], "-"[a2], "$"[], "C"[l r2, w wr], "]"[], "C"[l r1, w wr]},
   "C"[l_, w_] :> {"!"[w], "F"[l], "["[], "+"[a2], "$"[], "B"[l r2, w wr], "]"[], "B"[l r1, w wr]}};
Row[Table[Show[turtle3D[Nest[derive[honda @@ t], {"A"[1, 10]}, 10]], ImageSize -> 150],
   {t, {{0.9, 0.6, 45, 45}, {0.9, 0.9, 45, 45}, {0.9, 0.8, 45, 45}, {0.9, 0.7, 30, -30}}}]]''')
SS("Aono and Kunii's sympodial trees (Figure 2.7)")
T("Here the main apex stops: A makes the trunk and two lateral apices, set 180\u00b0 apart, and every later apex B forks into two, at angles a1 and a2 with contraction ratios r1 and r2 (Table 2.2). A small a1 makes one daughter nearly continue its mother, so the tree looks as if it had a main axis; equal angles give an even crown.")
I('''aono[r1_, r2_, a1_, a2_, wr_ : 0.707] := {
   "A"[l_, w_] :> {"!"[w], "F"[l], "["[], "&"[a1], "B"[l r1, w wr], "]"[], "/"[180], "["[], "&"[a2], "B"[l r2, w wr], "]"[]},
   "B"[l_, w_] :> {"!"[w], "F"[l], "["[], "+"[a1], "$"[], "B"[l r1, w wr], "]"[], "["[], "-"[a2], "$"[], "B"[l r2, w wr], "]"[]}};
Row[Table[Show[turtle3D[Nest[derive[aono @@ t], {"A"[1, 10]}, 10]], ImageSize -> 150],
   {t, {{0.9, 0.7, 5, 65}, {0.9, 0.7, 10, 60}, {0.9, 0.8, 20, 50}, {0.9, 0.8, 35, 35}}}]]''')
SS("Trees with ternary branching and tropism (Figure 2.8)")
T("The developmental way of (1.10), in space: new segments are born with length 50, and every existing segment grows by the factor lr at each step (p2), every width by vr = 1.732 (p3; da Vinci's rule for three daughters, 3 w\u2082\u00b2 = w\u2081\u00b2). The apex A makes three branches, separated by the divergence angles d1 and d2. Gravity or wind bends them: the four trees use the four rows of Table 2.3, with their tropism vectors T, susceptibilities e and numbers of steps n. Note that a production can rewrite the turtle's own symbols: !(w) :> !(w vr) makes old branches thicken.")
I('''ternary[d1_, d2_, a_, lr_, vr_ : 1.732] := {
   "A"[] :> {"!"[vr], "F"[50], "["[], "&"[a], "F"[50], "A"[], "]"[], "/"[d1], "["[], "&"[a], "F"[50], "A"[], "]"[], "/"[d2], "["[], "&"[a], "F"[50], "A"[], "]"[]},
   "F"[l_] :> {"F"[l lr]},
   "!"[w_] :> {"!"[w vr]}};
table23 = {{94.74, 132.63, 18.95, 1.109, {0, -1, 0}, 0.22, 6}, {137.5, 137.5, 18.95, 1.109, {0, -1, 0}, 0.14, 8},
   {112.5, 157.5, 22.5, 1.790, {-0.02, -1, 0}, 0.27, 8}, {180, 252, 36, 1.070, {-0.61, 0.77, -0.19}, 0.40, 6}};
Row[Table[Show[turtle3D[Nest[derive[ternary @@ t[[1 ;; 4]]], {"!"[1], "F"[200], "/"[45], "A"[]}, t[[7]]], 45,
     "Tropism" -> t[[5]], "Elasticity" -> t[[6]]], ImageSize -> 150], {t, table23}]]''')
T("Expected: four rows of four small trees, as in the book's Figures 2.6, 2.7 and 2.8: Honda's trees with a straight trunk and alternating laterals; the sympodial forks, from one-sided to umbrella-like; and the ternary trees bent by gravity (a to c) and by a wind from one side (d). The drawings are lines, not the book's rendered surfaces. Drag a tree to turn it.")
I('''check["Honda: one apex per axis doubles each step, so 2^10 - 1 segments after 10 steps", Count[Nest[derive[honda[0.9, 0.6, 45, 45]], {"A"[1, 10]}, 10], "F"[_]] == 2^10 - 1]
check["ternary: each apex adds four segments and three apices, so 1 + 2 (3^n - 1) segments", Count[Nest[derive[ternary[94.74, 132.63, 18.95, 1.109]], {"!"[1], "F"[200], "/"[45], "A"[]}, 6], "F"[_]] == 1 + 2 (3^6 - 1)]
check["da Vinci's rule: 2 (0.707)^2 and 3/1.732^2 are 1 to three decimals", Abs[2 0.707^2 - 1] < 0.001 && Abs[3/1.732^2 - 1] < 0.001]
check["$ leaves the heading alone and makes L horizontal", Module[{h = Normalize[{0.3, 0.8, 0.5}], l}, l = Normalize[Cross[{0, 1, 0}, h]]; Abs[l . {0, 1, 0}] < 10^-12 && Abs[l . h] < 10^-12]]''')

S("9. Sources")
Item("P. Prusinkiewicz and A. Lindenmayer, The Algorithmic Beauty of Plants, Springer-Verlag, 1990: §1.10, Parametric L-systems, pp. 40–50 (definitions, examples (1.6) to (1.10), L-system 1.1, Figures 1.34 to 1.40), and Chapter 2, Modeling of trees, pp. 51–62 (Figures 2.6 to 2.8, Tables 2.1 to 2.3). Electronic edition: algorithmicbotany.org.")
Item("A. Lindenmayer, Adding continuous components to L-systems, in G. Rozenberg and A. Salomaa (eds.), L Systems, Lecture Notes in Computer Science 15, Springer, 1974, pp. 53–68.")
Item("P. Prusinkiewicz and J. Hanan, Visualization of botanical structures and processes using parametric L-systems, in D. Thalmann (ed.), Scientific Visualization and Graphics Simulation, Wiley, 1990, pp. 183–201.")
Item("J. Hanan, Parametric L-systems and their application to the modelling and visualization of plants, PhD thesis, University of Regina, 1992.")
Item("C. G. de Koster and A. Lindenmayer, Discrete and continuous models for heterocyst differentiation in growing filaments of blue-green bacteria, Acta Biotheoretica 36 (1987), pp. 249–273.")
Item("P. Prusinkiewicz, M. Hammel, J. Hanan and R. Měch, L-systems: from the theory to visual models of plants, Proceedings of the 2nd CSIRO Symposium on Computational Challenges in Life Sciences, 1996.")
Item("R. Karwowski and P. Prusinkiewicz, Design and implementation of the L+C modeling language, Electronic Notes in Theoretical Computer Science 86(2), 2003.")
Item("F. Boudon, C. Pradal, T. Cokelaer, P. Prusinkiewicz and C. Godin, L-Py: an L-system simulation framework for modeling plant architecture development based on a dynamic language, Frontiers in Plant Science 3:76, 2012.")
Item("Wikipedia, L-system, section “Parametric grammars”.")
