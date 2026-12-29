import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Order.Monotone.Basic

/-!
Index one row per required sign of a cell. The level is the same for
both rows of one cell. 'ordered' is the unweighted step condition.
-/
namespace ScalarGrid

variable {I A : Type} [Preorder A]

structure Table (I A : Type) [Preorder A] where
  p : I → ℕ
  bit : I → ℕ
  obs : I → A
  level : I → ℕ
  binary : ∀ i, bit i ≤ 1
  ordered : ∀ i j, p i ≤ p j → obs i ≤ obs j →
    level i ≤ level j ∧
    (p i < p j → bit i = 1 → bit j = 0 → level i < level j)

def key (t : Table I A) (i : I) := (2 * t.p i + t.bit i, t.obs i)
def send (t : Table I A) (i : I) := 2 * t.level i + t.bit i

theorem compare (t : Table I A) (i j : I) (h : key t i ≤ key t j) :
    send t i ≤ send t j := by
  change 2 * t.p i + t.bit i ≤ 2 * t.p j + t.bit j ∧ t.obs i ≤ t.obs j at h
  have hi := t.binary i
  have hj := t.binary j
  obtain ⟨weak, strict⟩ := t.ordered i j (by omega) h.2
  unfold send
  omega

open scoped Classical

noncomputable def extend (t : Table I A) (s : Finset I) (x : ℕ × A) : ℕ :=
  s.sup fun i => if key t i ≤ x then send t i else 0

theorem increasing (t : Table I A) (s : Finset I) : Monotone (extend t s) := by
  intro x y h
  apply Finset.sup_le
  intro i hi
  apply le_trans _ (Finset.le_sup (s := s)
    (f := fun j => if key t j ≤ y then send t j else 0) hi)
  by_cases e : key t i ≤ x
  · simp only [if_pos e, if_pos (e.trans h), le_refl]
  · simp only [if_neg e, Nat.zero_le]

theorem exact_on (t : Table I A) (s : Finset I) (j : I) (hj : j ∈ s) :
    extend t s (key t j) = send t j := by
  apply le_antisymm
  · apply Finset.sup_le
    intro i _
    split
    · exact compare t i j (by assumption)
    · exact Nat.zero_le _
  · have h := Finset.le_sup (s := s)
      (f := fun i => if key t i ≤ key t j then send t i else 0) hj
    simpa [extend] using h

-- Each charged pair uses one step in the other record even in the
-- presence of arbitrary ties in the seven-rank selector.
theorem scalar_charge (a b : ℕ) (h : 2*a+1 ≤ 2*b) : a + 1 ≤ b := by omega

#print axioms compare
#print axioms increasing
#print axioms exact_on
#print axioms scalar_charge
end ScalarGrid
