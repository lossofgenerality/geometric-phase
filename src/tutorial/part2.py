import re
LANG = open('/home/claude/geometric-phase/src/language/gp_language.txt').read()
# split the language into its blocks, at the "(* --- title --- *)" lines
parts = re.split(r'\n(?=\(\* --- )', LANG)
head, blocks = parts[0], parts[1:]
def title(b): return re.match(r'\(\* --- (.*?) --- \*\)', b).group(1)
B = {title(b): b for b in blocks}
P2 = []
def T(s): P2.append(["Text", s])
def S(s): P2.append(["Section", s])
def SS(s): P2.append(["Subsection", s])
def I(s): P2.append(["Input", s])
def Item(s): P2.append(["Item", s])
def CODE(t): I(B[t].strip())

S("Part II · The Lab's language, block by block")
T("The language is one file, src/language/gp_language.txt: an opening comment and fourteen blocks of definitions. Each block below is the file's own code, unchanged, followed by what each of its calls does, an example, and checks. Evaluated in order, these cells define the whole language: at the end of Part II it is the same language the Lab's kernel holds in the CCN Cloud. Its opening comment, a table of what to type for each of the paper's symbols, is the glossary of the Lab's start page.")

# ---------- 0 a clean load
t = "a clean load: earlier copies of this language's rules for d are removed"; SS("0. A clean load"); CODE(t)
Item("Almost every rule of the language is stored with the language's own heads (lieAlg, grpElem, gpForm, …), as up-values. The one exception is ⅆ: DifferentialD is the system's own symbol, and its rules are down-values of DifferentialD (§6 below). A system symbol is shared by every context of a kernel, so a kernel that loads the language twice, or in several sessions at once, collects several copies of those rules, and the oldest is tried first, with the oldest chart.")
Item("DownValues[DifferentialD] = Select[…]: keep only the rules that are not this language's. FreeQ[#, s_Symbol /; …] asks whether a rule mentions a symbol named gpForm or $gpCoordinates in any context; SymbolName[Unevaluated[s]] reads a symbol's name without evaluating it. The rules of the copy now being loaded are added afterwards, in §6, so they are the only ones.")
T("A cell can keep its own names to itself with Block[{names}, body] (Part I, §9): the Lab's cells do so, so that no value of one section reaches another. A rule stored on a system symbol is outside the reach of Block or Module, which is why this block exists.")

# ---------- 1 groups
t = "groups"; SS("1. Groups: one table per group"); CODE(t)
T("Call by call:")
Item("groupData[gSE[2]] = <|…|>: with =, because the table is data, computed once. It is a down-value of groupData for the argument gSE[2], and is an association of the group's facts: its dimension (3), its name SE(2), its Lie algebra's name \U0001D530\U0001D522(2) (the \\[GothicS] characters), whether it is abelian (commutative), and four functions.")
Item("\"hat\" -> Function[c, {{0, -c[[3]], c[[1]]}, {c[[3]], 0, c[[2]]}, {0, 0, 0}}]: the hat, eq. (4) of the paper: a twist c = (vx, vy, ω) becomes the 3 × 3 matrix with −ω and ω in the rotation block and (vx, vy) in the last column. c[[3]] is the third entry of c.")
Item("\"vee\": the inverse, reading (vx, vy, ω) back from such a matrix (m[[1, 3]] is row 1, column 3).")
Item("\"fromCoords\" and \"toCoords\": between the coordinates (x, y, θ) of a planar motion and its homogeneous matrix, eq. (7) as corrected: {{cos θ, −sin θ, x}, {sin θ, cos θ, y}, {0, 0, 1}}. toCoords reads the angle with angleOf.")
Item("gSO[3] and gSE[3]: the same pattern for rotations and rigid motions of space. Their hats are the cross-product matrix (so that the hat of ω times a vector is ω × that vector) and the 4 × 4 twist matrix; gSE[3]'s hat reuses gSO[3]'s for its rotation block.")
Item("groupData[gR[k_Integer]] := …: here with :=, because there is one table for every k, built when asked for; the pattern k_Integer accepts only whole numbers. ℝ^k is the group of translations, abelian, and its matrices are the identity with the translation in the last column.")
Item("angleOf[c_, s_] := Module[{cc = …, ss = …}, Replace[…]]: given the cosine and sine of an angle, returns the angle. Module makes cc and ss private names. Replace tries the rule {Cos[a_], Sin[a_]} :> a first: if the entries are literally Cos[a] and Sin[a], the angle is a, exactly and symbolically; otherwise (_ :> …) it falls back to ArcTan[cc, ss], the angle of the point (cc, ss).")
Item("identityElem[G_] := grpElem[G, IdentityMatrix[…]]: the identity element of any group, as the identity matrix of the right size (the size is read off the hat of the zero twist).")
I('''check["the table of SE(2) has dimension 3 and is not abelian", groupData[gSE[2]]["dim"] == 3 && ! groupData[gSE[2]]["abelian"]]
check["the hat of SO(3) is the cross-product matrix", groupData[gSO[3]]["hat"][{1, 2, 3}] . {u1, u2, u3} == Cross[{1, 2, 3}, {u1, u2, u3}]]
check["angleOf reads a symbolic angle exactly", angleOf[Cos[th], Sin[th]] === th]''')

# ---------- 2 elements
t = "elements"; SS("2. Elements: how the paper's notation becomes an expression"); CODE(t)
Item("gSE[2][x_, y_, t_] := grpElem[gSE[2], …]: the constructor. The paper writes g = (x, y, θ); the language writes gSE[2][x, y, th], and this rule turns it into the internal form grpElem[group, matrix]. The head gSE[2] is itself an expression, so gSE[2][…] is a down-value of gSE with two levels of brackets (a sub-value).")
Item("gSE[3][p_List, r_?MatrixQ]: a rigid motion of space from a position vector p (p_List: a list) and a rotation matrix r (r_?MatrixQ: anything that passes the test MatrixQ).")
Item("gR[k_Integer][c__] /; Length[{c}] == k: a translation by k numbers. c__ takes one or more arguments, and the condition requires exactly k of them.")
Item("lie[G_][c__] /; Length[{c}] == groupData[G][\"dim\"] := lieAlg[G, {c}]: the constructor of Lie algebra elements. lie[gSE[2]][vx, vy, w] becomes lieAlg[gSE[2], {vx, vy, w}], but only with the right number of components; the second rule accepts the components as one list.")
Item("coords, matrixOf, components: the three ways back out: the coordinates of a group element (only for groups with a \"toCoords\" entry: KeyExistsQ tests that), its matrix, and the components of a Lie algebra element.")
I('''g1 = gSE[2][1, 2, Pi/2];
{coords[g1], matrixOf[g1], components[lie[gSE[2]][a, b, c]], lie[gSE[2]][a, b]}''')
T("Expected: {1, 2, π/2}; the matrix {{0, −1, 1}, {1, 0, 2}, {0, 0, 1}}; {a, b, c}; and lie[gSE[2]][a, b] left unevaluated, because two components are not enough for \U0001D530\U0001D522(2) and neither rule applies.")

# ---------- 3 vector space
t = "the Lie algebra as a vector space"; SS("3. The Lie algebra as a vector space"); CODE(t)
T("These are the tools of Part I, §4 to §7, applied to lieAlg. Call by call:")
Item("SetAttributes[{lieAlg, grpElem, gpForm}, NHoldFirst]: N acts on the entries, never on the first argument: a group's name (gSE[2]) or a form's degree (Part I, §7).")
Item("lieAlg /: lieAlg[G_, a_] + lieAlg[G_, b_] := lieAlg[G, a + b]: addition, as an up-value of lieAlg (Part I, §4). G_ appears twice, so the rule applies only to two elements of the same algebra: an element of \U0001D530\U0001D522(2) plus one of \U0001D530\U0001D52C(3) is left unevaluated, as it should be. a + b adds the two component lists entry by entry.")
Item("lieAlg /: c_ * lieAlg[G_, a_] /; FreeQ[c, lieAlg | gpForm | grpElem | Ad] := lieAlg[G, c a]: multiplication by a scalar, with the condition of Part I, §5. The alternatives lieAlg | gpForm | grpElem | Ad name everything that is not a scalar: a coefficient times a Lie algebra element is a scalar multiple, but a Lie algebra element times ⅆp1 is a Lie-algebra-valued form, handled by the forms' own rules.")
Item("lieAlg /: D[lieAlg[G_, a_], x__] := lieAlg[G, D[a, x]]: derivatives act on the components, and the result stays in the algebra. The connection's curvature needs this: ∂A₂/∂φ₁.")
Item("lieAlg /: Simplify[lieAlg[G_, a_], o___] := … and FullSimplify: simplification acts on the components; o___ passes on options and assumptions.")
Item("lieAlg /: (lieAlg[G_, a_] == lieAlg[G_, b_]) := Simplify[a == b]: equality is mathematical, decided by simplification. The parentheses around the left side make the whole equation the pattern.")
Item("zeroQ[lieAlg[_, a_]] := AllTrue[a, PossibleZeroQ]; zeroQ[x_] := PossibleZeroQ[x]: is it zero? For an element, every component must be; for anything else, the kernel's PossibleZeroQ decides. The first rule is the more specific, so it is tried first (Part I, §2).")
I('''xi = lie[gSE[2]][1/2, 0, 1]; eta = lie[gSE[2]][0, 1, -1];
{xi + eta, 2 xi, D[lie[gSE[2]][t^2, Sin[t], 0], t], N[xi], xi + lie[gSO[3]][1, 2, 3]}''')
I('''check["addition and scaling", xi + eta == lie[gSE[2]][1/2, 1, 0] && 2 xi == lie[gSE[2]][1, 0, 2]]
check["N leaves the group's name alone", MatchQ[N[xi], lieAlg[gSE[2], {0.5, 0., 1.}]]]
check["equality is mathematical", lie[gSE[2]][Cos[t]^2 + Sin[t]^2, 0, 0] == lie[gSE[2]][1, 0, 0]]
check["elements of different algebras are not added", Head[xi + lie[gSO[3]][1, 2, 3]] === Plus]
check["zeroQ", zeroQ[lie[gSE[2]][0, Sin[t]^2 + Cos[t]^2 - 1, 0]] && ! zeroQ[xi]]''')

# ---------- 4 hat vee ...
t = "hat, vee, exp, bracket, adjoint, pairing"; SS("4. Hat, vee, exponential, bracket, adjoint, pairing"); CODE(t)
Item("lieAlg /: OverHat[lieAlg[G_, c_]] := groupData[G][\"hat\"][c]: ξ̂, the paper's hat, typed as ξ with a hat over it (Ctrl+7 then ^). OverHat is the system's name for that typeset form, so the up-value gives the paper's notation its meaning: the group's own hat function from §1, applied to the components.")
Item("vee[G_][m_?MatrixQ] := lieAlg[G, groupData[G][\"vee\"][m]]: ξ∨, back from a matrix to an element.")
Item("lieAlg /: Exp[lieAlg[G_, c_]] := grpElem[G, Simplify[MatrixExp[…]]]: the exponential map, eq. (11) as corrected: the matrix exponential of the hat. For \U0001D530\U0001D522(2) MatrixExp finds the closed form with sines and cosines.")
Item("lieAlg /: Cross[a : lieAlg[G_, _], b : lieAlg[G_, _]] := vee[G][Simplify[OverHat[a] . OverHat[b] - OverHat[b] . OverHat[a]]]: the Lie bracket, written ξ ⨯ η, as the matrix commutator of the paper's definition (6), not as its printed formula (10), which has the opposite sign. The pattern a : lieAlg[G_, _] gives the whole argument the name a while checking its shape; the shared G_ requires the same algebra. On \U0001D530\U0001D52C(3) this is exactly the cross product of vectors.")
Item("ad[a_lieAlg][b_lieAlg] := a ⨯ b: the adjoint of the algebra on itself, ad_ξ η = [ξ, η].")
Item("Ad[g : grpElem[G_, m_]][x : lieAlg[G_, _]] := vee[G][Simplify[m . OverHat[x] . Inverse[m]]]: the adjoint of the group, Ad_g ξ = (g ξ̂ g⁻¹)∨, eq. (5). The two up-values that follow let it be written as the paper writes it: Subscript[Ad, g] is the typeset Ad_g, and Ad[g] x, with a space (a product), means Ad[g][x].")
Item("lieAlg /: AngleBracket[mu_List, lieAlg[_, c_]] := mu . c: the pairing ⟨μ, ξ⟩ of a momentum (a list) with a velocity: the dot product of components.")
I('''{OverHat[lie[gSE[2]][1, 2, 3]], vee[gSE[2]][OverHat[lie[gSE[2]][1, 2, 3]]], Exp[lie[gSE[2]][0, 0, th]],
 lie[gSO[3]][1, 0, 0] \\[Cross] lie[gSO[3]][0, 1, 0], \\[LeftAngleBracket]{1, 1, 1}, lie[gSE[2]][a, b, c]\\[RightAngleBracket]}''')
I('''check["vee undoes hat", vee[gSE[2]][OverHat[xi]] == xi]
check["on so(3) the bracket is the cross product", components[lie[gSO[3]][1, 2, 3] \\[Cross] lie[gSO[3]][4, 5, 6]] == Cross[{1, 2, 3}, {4, 5, 6}]]
check["Ad of the identity changes nothing", Ad[identityElem[gSE[2]]][xi] == xi]
check["the paper's three ways of writing Ad agree", Subscript[Ad, gSE[2][1, 2, th]][xi] == Ad[gSE[2][1, 2, th]][xi] == (Ad[gSE[2][1, 2, th]] xi)]''')

# ---------- 5 group
t = "the group: product, inverse, action, generator, body velocity"; SS("5. The group: product, inverse, action, generator, body velocity"); CODE(t)
Item("grpElem /: SmallCircle[grpElem[G_, a_], grpElem[G_, b_]] := grpElem[G, Simplify[a . b]]: g₁ ∘ g₂, typed Esc sc Esc: the group product, the matrix product of the two elements of the same group.")
Item("grpElem /: Power[grpElem[G_, a_], -1] := …: g^-1, the inverse. The pattern matches only the power −1, so g^2 is left alone. Inside a product, write the inverse in parentheses, (g^-1) ∘ h: ∘ binds more tightly than ^ and than the minus sign, so g^-1 ∘ h would be read as g^(−(1 ∘ h)). Precedence[SmallCircle] is 830 and Precedence[Power] 590: the larger number binds more tightly.")
Item("grpElem /: (… == …) := Simplify[a == b]: equality of group elements, through their matrices.")
Item("qPoint /: CircleDot[h_grpElem, qPoint[x_, g_grpElem]] := qPoint[x, h ∘ g]: the left action Φ_h(x, g) = (x, hg) on the configuration space Q = M × G, written h ⊙ qPoint[x, g] (Esc c. Esc): the group acts on the position part g and leaves the shape x alone.")
Item("generator[x : lieAlg[G_, _]][qPoint[base_List, g_grpElem]] /; … := Module[{s}, …]: the infinitesimal generator ξ_Q, eq. (12): the velocity of the curve s ↦ exp(sξ) ∘ g at s = 0, in coordinates. Module makes s a private name; 0 base gives zeros for the shape part, which the generator does not move.")
Item("bodyVelocity[grpElem[G_, m_], t_] := vee[G][Simplify[Inverse[m] . D[m, t]]]: g⁻¹ġ, the body velocity, eqs. (4) and (9): for a group element that depends on time t.")
I('''gA = gSE[2][1, 0, Pi/2]; gB = gSE[2][0, 1, 0];
{coords[gA \\[SmallCircle] gB], coords[gB \\[SmallCircle] gA], coords[(gA^-1) \\[SmallCircle] gA], bodyVelocity[gSE[2][t, 0, t], t]}''')
I('''check["the group does not commute", ! (gA \\[SmallCircle] gB == gB \\[SmallCircle] gA)]
check["g^-1 g is the identity", (gA^-1) \\[SmallCircle] gA == identityElem[gSE[2]]]
check["the body velocity of driving and turning together", bodyVelocity[gSE[2][t, 0, t], t] == lie[gSE[2]][Cos[t], -Sin[t], 1]]''')

# ---------- 6 forms
t = "differential forms on M: gpForm[k, <|{x_i1, ..., x_ik} -> coefficient|>]; coefficients scalar or Lie-algebra-valued"
SS("6. Differential forms: ⅆ, ∧, and evaluation on vectors"); CODE(t)
T("A k-form is stored as gpForm[k, table]: the table maps each list of k coordinates to its coefficient. So 3 ⅆx + y ⅆy is gpForm[1, <|{x} -> 3, {y} -> y|>], and ⅆx∧ⅆy is gpForm[2, <|{x, y} -> 1|>]. Coefficients may be numbers, functions or Lie algebra elements; a connection is a form with Lie algebra coefficients.")
Item("$gpCoordinates and chart[vars_List] := ($gpCoordinates = vars): the coordinates of M, set by chart[{p1, p2}]. Every form afterwards is written in them, in this order.")
Item("orderKey, canon: put a list of coordinates in the chart's order, and record the sign of the permutation (Signature): ⅆy∧ⅆx is stored as −ⅆx∧ⅆy.")
Item("tidy: simplify every coefficient, drop the zeros, and return 0 if nothing is left; anything that is not a form passes through unchanged (tidy[x_] /; ! MatchQ[x, _gpForm] := x).")
Item("DifferentialD[x_Symbol] /; … := gpForm[1, <|{x} -> 1|>]: ⅆx (typed Esc dd Esc) for a coordinate x. The condition requires x to be one of the chart's coordinates (or no chart to be set).")
Item("gpForm /: … + …, c_ * gpForm[…]: forms of the same degree add (Merge adds coefficients of the same key) and are scaled by anything that is not a form: this is how lie[gSE[2]][…] ⅆp1 becomes a Lie-algebra-valued form.")
Item("gpForm /: Wedge[…]: the wedge product ∧ (Esc ^ Esc). Three or more factors are grouped two at a time. For two forms, every pair of terms is multiplied: terms sharing a coordinate give zero (Intersection[i, j] === {} is required), and the joined coordinates are put in order with their sign.")
Item("gpForm /: DifferentialD[w : gpForm[k_, a_]] := …: the exterior derivative of a form: each coefficient is differentiated in each coordinate vv that its term does not already contain, and ⅆvv is put in front. The iterator vv is made private with Module, so that it can never capture a coordinate named vv.")
Item("DifferentialD[f_] /; …: the exterior derivative of a function, ⅆf = ∑ ∂f/∂xᵢ ⅆxᵢ.")
Item("gpForm /: (f_gpForm == g_gpForm) := (tidy[f + (-1) g] === 0): two forms are equal when their difference tidies to zero.")
Item("gpForm[k_, a_][vecs__List] /; Length[{vecs}] == k := …: a k-form applied to k vectors. Each term multiplies its coefficient by the determinant of the vectors' components in its coordinates; for ⅆx∧ⅆy this is the signed area of the parallelogram the two vectors span.")
I('''chart[{x, y}];
w = x \\[DifferentialD]y - y \\[DifferentialD]x;
{w, \\[DifferentialD]w, \\[DifferentialD]x \\[Wedge] \\[DifferentialD]y, \\[DifferentialD]y \\[Wedge] \\[DifferentialD]x, (\\[DifferentialD]x \\[Wedge] \\[DifferentialD]y)[{1, 0}, {0, 1}], \\[DifferentialD](x^2 y)}''')
I('''check["d(x dy - y dx) = 2 dx^dy", \\[DifferentialD]w == 2 (\\[DifferentialD]x \\[Wedge] \\[DifferentialD]y)]
check["antisymmetry: dy^dx = -dx^dy", \\[DifferentialD]y \\[Wedge] \\[DifferentialD]x == -1 (\\[DifferentialD]x \\[Wedge] \\[DifferentialD]y)]
check["dd = 0", \\[DifferentialD]\\[DifferentialD](x^2 y + Sin[x y]) === 0]
check["dx^dy on two vectors is their signed area", (\\[DifferentialD]x \\[Wedge] \\[DifferentialD]y)[{2, 1}, {1, 3}] == Det[{{2, 1}, {1, 3}}]]''')

# ---------- 7 connections
t = "connections and their curvature"; SS("7. Connections and their curvature"); CODE(t)
Item("connectionMatrix[A : gpForm[1, a_]]: the matrix of the connection: one column per coordinate, holding the components of that coordinate's coefficient. Missing coordinates get the zero element.")
Item("groupOf[gpForm[_, a_]]: reads the group from the first Lie algebra element among the coefficients (Cases at any depth, the first one only).")
Item("\\[ScriptCapitalD][A : gpForm[1, a_]] := Module[{…}, …]: \U0001D49F\U0001D49C, the curvature, eq. (38): \U0001D49F\U0001D49C = ⅆ\U0001D49C − [\U0001D49C, \U0001D49C]. For each pair of coordinates (xᵢ, xⱼ), i < j, its coefficient is ∂Aⱼ/∂xᵢ − ∂Aᵢ/∂xⱼ − [Aᵢ, Aⱼ]. Ai[v] is a private helper that looks up the coefficient of ⅆv. The (-1) factors are written as products so that the up-values of lieAlg (scalar multiplication) apply.")
Item("curvature = \\[ScriptCapitalD]: the same function under a plain name, with =: the symbol curvature now stands for \U0001D49F.")
I('''chart[{p1, p2}];
A = lie[gSE[2]][-a, 0, 0] \\[DifferentialD]p1 + lie[gSE[2]][0, 0, -b] \\[DifferentialD]p2;
{A, \\[ScriptCapitalD][A], connectionMatrix[A], groupOf[A]}''')
I('''check["the two-wheeled robot: DA = (0, ab, 0) dp1^dp2", \\[ScriptCapitalD][A] == lie[gSE[2]][0, a b, 0] (\\[DifferentialD]p1 \\[Wedge] \\[DifferentialD]p2)]
check["for an abelian group the curvature is dA", With[{Ab = lie[gR[1]][p2] \\[DifferentialD]p1}, \\[ScriptCapitalD][Ab] == \\[DifferentialD]Ab]]''')

# ---------- 8 loops
t = "loops, integrals and the geometric phase"; SS("8. Loops, integrals and the geometric phase"); CODE(t)
Item("legsOf[polygon[v_List]]: a polygon is cut into straight legs, each a function s ↦ p + s(q − p) on [0, 1]; Append[v, First[v]] closes it. legsOf[curve[f_, {t0_, t1_}]] is one leg: the curve itself.")
Item("atPoint[gpForm[k_, a_], x_List]: the form at a point: the point's coordinates are substituted into the coefficients only, never into the basis ⅆxᵢ (the keys of the table are left alone).")
Item("lineIntegral[A, loop] := Module[{s, total = 0, exact = FreeQ[loop, _Real]}, …]: ∮\U0001D49C. On each leg the connection is applied to the leg's velocity, atPoint[A, f[s]][D[f[s], s]] (a one-form applied to one vector), and integrated over s. exact decides how: a loop given with exact numbers is integrated exactly (Integrate), one with decimals numerically (NIntegrate); Lie algebra values are integrated component by component.")
Item("areaIntegral[w, {u, u0, u1}, {v, v0, v1}, fixed]: ∬ w over a rectangle in the (u, v) plane: the two-form is evaluated on the two coordinate directions (UnitVector) and integrated, with the other coordinates held at the values in fixed.")
Item("legGroup[…]: the motion along one leg, by solving g′ = g ξ̂ with ξ = −\U0001D49C(x′), eq. (29), from g(t0) = g0 (NDSolveValue, to eleven digits).")
Item("geometricPhase[A, loop, g0_: Automatic]: the holonomy, the group element reached after the loop. For an abelian group starting at the identity it is exact: Exp[-lineIntegral[A, loop]], eq. (30); otherwise the legs are integrated one after another, each starting where the last ended. Chop removes round-off below 10⁻⁹. g0_: Automatic is an optional argument with the default Automatic, the identity.")
Item("liftedPath[A, f, {t0, t1}, g0]: the whole horizontal lift c*(t), as a function of t, for drawing it.")
I('''chart[{p1, p2}];
Ar = lie[gR[1]][-p2] \\[DifferentialD]p1;     (* an abelian connection with dA = dp1^dp2 *)
{lineIntegral[Ar, polygon[{{0, 0}, {1, 0}, {1, 1}, {0, 1}}]], coords[geometricPhase[Ar, polygon[{{0, 0}, {1, 0}, {1, 1}, {0, 1}}]]],
 areaIntegral[\\[DifferentialD]Ar, {p1, 0, 1}, {p2, 0, 1}]}''')
I('''check["Stokes: the loop integral equals the area integral of dA", lineIntegral[Ar, polygon[{{0, 0}, {1, 0}, {1, 1}, {0, 1}}]] == areaIntegral[\\[DifferentialD]Ar, {p1, 0, 1}, {p2, 0, 1}]]
check["the small-loop law for the two-wheeled robot", With[{e = 1/20}, Abs[coords[geometricPhase[A /. {a -> 1, b -> 1}, polygon[{{0, 0}, {e, 0}, {e, e}, {0, e}}]]][[2]]/e^2 + 1] < 0.01]]''')

# ---------- 9 vector fields
t = "vector fields on Q, in coordinates, with the Lie bracket"; SS("9. Vector fields and their bracket"); CODE(t)
Item("vectorField /: Cross[vectorField[vs_, a_], vectorField[vs_, b_]] := …: the Lie bracket of two vector fields in the same coordinates vs, [X, Y] = (DY) X − (DX) Y, with D[b, {vs}] the Jacobian matrix of the components b.")
Item("vectorField[vs_, a_][f_] := Simplify[D[f, {vs}] . a]: a vector field acting on a function, X(f) = ∇f · X, the derivative of f along X.")
I('''X = vectorField[{x, y}, {1, 0}]; Y = vectorField[{x, y}, {0, x}];
{X \\[Cross] Y, Y[x^2 y]}''')
I('''check["[d/dx, x d/dy] = d/dy (the flow square of Lab section 5)", X \\[Cross] Y === vectorField[{x, y}, {0, 1}]]''')

# ---------- 10 hspaces
t = "h1, h2, ... (eq. 41) and Proposition 5"; SS("10. Controllability: h₁, h₂, … and Proposition 5"); CODE(t)
Item("hSpaces[A, kmax]: the subspaces of eq. (41). h₁ holds the connection's coefficients, h₂ the curvature's values on pairs of coordinate directions, and each hₖ for k ≥ 3 the covariant derivatives ∂h/∂xᵢ − [Aᵢ, h] of the previous one, together with brackets of earlier ones. nz removes zeros and duplicates. All the iterators (i, j, k, xx, yy) are private names of the Module.")
Item("controllability[A, kmax, x0]: Proposition 5 at the shape x0: the rank of h₁ + … + hₖ (weak controllability, when it reaches the group's dimension) and of h₂ + … + hₖ (strong controllability, the loops alone). MatrixRank of the numerical components decides, with a tolerance of 10⁻⁹. The result is an association of four entries.")
I('''controllability[A /. {a -> 1, b -> 1}, 4, {0, 0}]''')
I('''check["the two-wheeled robot is weakly but not strongly controllable", With[{c = controllability[A /. {a -> 1, b -> 1}, 4, {0, 0}]}, c["locally weakly controllable"] && ! c["locally strongly controllable"]]]''')

# ---------- 11 display
t = "how the symbols print: as the paper prints them"; SS("11. How the symbols print in a notebook"); CODE(t)
Item("lieAlg /: MakeBoxes[…]: a Lie algebra element is typeset as (c₁, c₂, c₃) with the algebra's name as a small subscript: SubscriptBox, RowBox and StyleBox are the box language of the notebook (Part I, §10).")
Item("grpElem /: MakeBoxes[…]: a group element is shown by its coordinates, with the group's name as subscript, or by its matrix for groups without coordinates.")
Item("gpForm /: MakeBoxes[…]: a form is shown as the paper writes it, coefficient then ⅆx∧ⅆy, terms in the chart's order (KeySortBy with orderKey). \\[InvisibleSpace] separates a coefficient from its basis without a visible gap.")
Item("Ad and qPoint: Ad_g as a subscript, and a point of Q = M × G as the pair (x, g).")

# ---------- 12 vector calculus
t = "vector calculus and manifolds (added for the Geometric Phase Lab)"; SS("12. Vector calculus and manifolds"); CODE(t)
Item("volumeForm[]: ⅆx₁∧…∧ⅆxₙ for the chart's coordinates.")
Item("hodge: the Euclidean Hodge star ⋆: a term in coordinates i goes to the term in the complementary coordinates j, with the sign of the permutation (i, j). On functions, ⋆f = f times the volume form.")
Item("flat and sharp: vectors to one-forms (v ↦ ∑ vᵢ ⅆxᵢ) and back, in the Euclidean metric.")
Item("grad, curl, div: written once, through forms: grad f = (ⅆf)♯, curl v = (⋆ⅆv♭)♯, div v = ⋆ⅆ⋆v♭. So the three operators of vector calculus are one operator, ⅆ (Lab §2).")
Item("pullback[w, map, newChart]: the pullback of a form along a map: each coefficient is composed with the map, and each ⅆx is replaced by the ⅆ of its expression in the new chart. Block lends $gpCoordinates the new chart for the duration, and gives the old one back.")
Item("flow[vectorField[vs_, a_], p_List, t_?NumericQ]: the point reached by flowing along a vector field for time t from p (NDSolveValue); t_?NumericQ accepts only numbers.")
Item("vectorField /: c_ * vectorField[…] and MakeBoxes: scaling a vector field, and showing it as a₁ ∂_x + a₂ ∂_y.")
I('''chart[{x, y, z}];
{grad[x y z], curl[{-y, x, 0}], div[{x, y, z}], curl[grad[x^2 y + Sin[z]]]}''')
I('''check["curl grad = 0", curl[grad[x^2 y + Sin[z]]] == {0, 0, 0}]
check["div of the position field is 3", div[{x, y, z}] == 3]''')

# ---------- 13 text forms
t = "how the symbols print as text (InputForm), for kernels that answer in text"; SS("13. How the symbols print as text"); CODE(t)
Item("Format[lieAlg[G_, c_], InputForm] := OutputForm[…]: how an element is written as text, (0, a*b, 0)\U0001D530\U0001D522(2): this is what the Lab's kernel in the CCN Cloud returns. OutputForm[string] makes the string appear without quotation marks.")
Item("Format[x_lieAlg, OutputForm] := Format[x, InputForm], and the same for the other heads: the same text in OutputForm, which is what Print uses. Added on 30 November 2026, when the TA's Print lines came back in the internal form.")
I('''{ToString[lie[gSE[2]][0, a b, 0], InputForm], ToString[gSE[2][1, 2, th], InputForm]}''')
I('''check["text form of a Lie algebra element", ToString[lie[gSE[2]][1, 2, 3], InputForm] == "(1, 2, 3)\\[GothicS]\\[GothicE](2)"]''')

T("That is the whole language. Every symbol of the paper's formulas is now an expression with a meaning, and every operation between them is an up-value of one of the language's own heads, never a change to the system's functions. The Lab's sections, the paper written in the language (Geometric-Phase-Language.nb) and the TA's computations all rest on these fourteen blocks.")
assert len(blocks) == 14, [title(b) for b in blocks]
