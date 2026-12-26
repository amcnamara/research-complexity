import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

namespace UnaryFour

def holds (a : Bool) : ℤ := if a then 1 else 0

-- The input implication is padded by !t. The other six clauses
-- are the Berman–Karpinski–Scott enforcer with forced bit t.
def good (u v t a b c d : Bool) : Bool :=
  (!u || v || !t) &&
  (t || a || !b) && (a || b || !c) && (b || c || !d) &&
  (b || c || d) && (t || !a || !d) && (t || !a || d)

theorem sound : ∀ u v t a b c d : Bool,
    good u v t a b c d = true → (t = true ∧ (u && !v) = false) := by
  decide

theorem fill : ∀ u : Bool, good u u true true true true true = true := by
  decide

-- The partition used by the fallback terms includes every extension
-- of t = 0. The indicated edge is split across the two cases for t.
theorem splitEdge : ∀ u v t : Bool,
    holds (u && !v) =
      holds (u && !v && t) + holds (u && !v && !t) := by
  decide

theorem triangle : ∀ u v w : Bool,
    holds u - holds v = holds (u && !v) -
      holds (v && !w) * holds (!u) - holds (w && !u) * holds v := by
  decide

-- Replace an initial segment of the literals one coordinate at a time.
-- Each intermediate term reads its earlier coordinates on copies,
-- its later coordinates on their representatives.
def repair : List (ℤ × ℤ) → ℤ
  | [] => 0
  | (u,v) :: t => (u-v)*(t.map Prod.fst).prod + v*repair t

theorem telescope (l : List (ℤ × ℤ)) :
    (l.map Prod.fst).prod = (l.map Prod.snd).prod + repair l := by
  induction l with
  | nil => simp [repair]
  | cons h l ih =>
    rcases h with ⟨u,v⟩
    simp only [repair, List.map_cons, List.prod_cons, ih]
    ring

#print axioms sound
#print axioms fill
#print axioms splitEdge
#print axioms triangle
#print axioms telescope
end UnaryFour
