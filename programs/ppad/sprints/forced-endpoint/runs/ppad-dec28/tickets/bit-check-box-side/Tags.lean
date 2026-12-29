import Std

/- Exact mutuality of the four-tag construction with arbitrary raw
   proposals, including one-sided proposals to the old zero. -/
namespace BoxSide

inductive Tag where
  | first | turned | last | idle
  deriving DecidableEq
open Tag

section
variable {V : Type} [DecidableEq V] (o : V) (F G : V → V)

def succ : Tag × V → Tag × V
  | (first, x) => (first, F x)
  | (turned, x) => if x = o then (last, o) else (turned, G x)
  | (last, x) => (last, F x)
  | (idle, x) => (idle, x)

def pred : Tag × V → Tag × V
  | (first, x) => (first, G x)
  | (turned, x) => (turned, F x)
  | (last, x) => if x = o then (turned, o) else (last, G x)
  | (idle, x) => (idle, x)

theorem distinguished (g : G o = o) (f : F o ≠ o) (live : G (F o) = o) :
    pred o F G (first, o) = (first, o) ∧
    succ o F G (first, o) ≠ (first, o) ∧
    pred o F G (succ o F G (first, o)) = (first, o) := by
  simp [pred, succ, g, f, live]

/-- Both compositions are checked, so the claim covers every component.
    The two flags represent outgoing and incoming in that order. -/
theorem flags (g : G o = o) (f : F o ≠ o) (t : Tag) (x : V) :
    let out := G (F x) = x
    let inc := F (G x) = x
    let u := (t, x)
    let actual := (pred o F G (succ o F G u) = u, succ o F G (pred o F G u) = u)
    actual = match t with
      | first => (out, inc)
      | turned => (x = o ∨ inc, out)
      | last => (out, x = o ∨ inc)
      | idle => (True, True) := by
  by_cases hx : x = o
  · subst x
    cases t <;> simp [pred, succ, f]
  by_cases hz : F x = o
  · have h : o ≠ x := Ne.symm hx
    cases t <;> simp [pred, succ, hx, hz, h, g]
  cases t <;> simp [pred, succ, hx, hz]

theorem joined (f : F o ≠ o) (live : G (F o) = o) (t : Tag) (nt : t ≠ first) :
    pred o F G (succ o F G (t, o)) = (t, o) ∧
    succ o F G (pred o F G (t, o)) = (t, o) := by
  cases t <;> simp_all [pred, succ]
end

/-- Conditional on one face per true endpoint and the two spare faces,
    simultaneous checks of both signs and the actual denominator. -/
theorem counts (p n : Int) (hn : 0 ≤ n) (balance : p = n+1) (b : Bool) :
    let d := if b then p else -n
    let d' := if b then 2*p+n else -(2*n+p)
    let E := p+n
    let T := 3*E+2
    (decide (0 < d) = b) ∧ (2*d-1).natAbs = E.toNat ∧
    d' = 3*d-1 ∧ d' ≠ 0 ∧ 1-d' ≠ 0 ∧ (decide (0 < d') = b) ∧
    (2*d'-1).natAbs = (3*E).toNat ∧
    3*T.toNat ≤ 5*(2*d'-1).natAbs ∧ T.toNat < 2*(2*d'-1).natAbs := by
  cases b <;> simp <;> omega

#print axioms distinguished
#print axioms flags
#print axioms joined
#print axioms counts
end BoxSide
