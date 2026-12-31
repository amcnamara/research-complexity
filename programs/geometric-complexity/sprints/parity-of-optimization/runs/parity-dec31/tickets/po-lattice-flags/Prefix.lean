import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Local rules for every physical wire, followed by the finite
count needed in the proposed reopening test. -/
namespace PhysicalPrefix
variable {Cell V : Type*} [AddCommGroup V]

/-- Wires are numbered in the given order, including even-only calculations.
A strict comparison or a locally identical tie can inherit one fixed input.
A nonlinear wire on doubled data can use the constant-residue clause. -/
def rule (r : ℕ → Cell → V) (i : ℕ) : Prop :=
  (∃ v, ∀ c, r i c = v) ∨
  (∃ j < i, ∀ c, r i c = r j c) ∨
  (∃ j < i, ∃ l < i, ∀ c, r i c = r j c + r l c)

theorem quiet_earlier (r : ℕ → Cell → V) (g : ℕ) (laws : ∀ i < g, rule r i)
    (i : ℕ) (hi : i < g) (c d : Cell) : r i c = r i d := by
  induction i using Nat.strong_induction_on with
  | h i ih =>
    rcases laws i hi with con | fixed | added
    · obtain ⟨_, e⟩ := con
      rw [e c, e d]
    · obtain ⟨j,hj,e⟩ := fixed
      rw [e c, e d,ih j hj (hj.trans hi)]
    · obtain ⟨j,hj,l,hl,e⟩ := added
      rw [e c,e d,ih j hj (hj.trans hi),ih l hl (hl.trans hi)]

def changes (r : ℕ → Cell → V) (i : ℕ) := ∃ c d, r i c ≠ r i d

/-- The two indicated cells choose opposite slots. Only one difference
test is needed, since the right slot is fixed on the whole neighborhood. -/
theorem first (r : ℕ → Cell → V) (g i j : ℕ) (_hi : i < g) (hj : j < g)
    (laws : ∀ t < g, rule r t) (c d : Cell)
    (left : r g c = r i c) (right : r g d = r j d)
    (odd : r i c ≠ r j c) :
    IsLeast {t | changes r t} g := by
  constructor
  · refine ⟨c,d,?_⟩
    rw [left,right,← quiet_earlier r g laws j hj c d]
    exact odd
  · rintro t ⟨a,b,ne⟩
    exact le_of_not_gt (fun h => ne (quiet_earlier r g laws t h a b))

/-- A load bound for an assignment of triangles to physical maxima
implies a bound on the total number of triangles. -/
theorem capacity {T G : Type*} [Fintype T] [Fintype G] [DecidableEq G]
    (use : T → G) (b : ℕ)
    (limit : ∀ g, Fintype.card {t : T // use t = g} ≤ b) :
    Fintype.card T ≤ Fintype.card G * b := by
  calc
    _ = Fintype.card (Σ g : G, {t : T // use t = g}) :=
      Fintype.card_congr (Equiv.sigmaFiberEquiv use).symm
    _ = ∑ g, Fintype.card {t : T // use t = g} := Fintype.card_sigma
    _ ≤ ∑ _g : G, b := Finset.sum_le_sum fun g _ => limit g
    _ = _ := by simp

#print axioms quiet_earlier
#print axioms first
#print axioms capacity
end PhysicalPrefix
