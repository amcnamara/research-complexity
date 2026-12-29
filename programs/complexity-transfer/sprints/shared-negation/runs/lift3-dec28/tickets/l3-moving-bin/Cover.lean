import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Int.Basic

namespace MovingBin

/-- A cover cannot identify its covered point with a sound opposite neighbor. -/
theorem differentAt {I O : Type} (φ : I → O) (A B : O → Prop)
    (disjoint : ∀ z, A z → B z → False)
    {x y : I} (a : A (φ x)) (b : B (φ y)) : φ x ≠ φ y := by
  intro h
  rw [h] at a
  exact disjoint _ a b

/-- The score is strictly below the integer reading plus two. Only the
sound opposite side is needed to eliminate the wrong parity. Here the
two threshold predicates are given by their rounding implications. -/
theorem sandwich (lo hi d l h : ℕ)
    (rise : lo + d ≤ hi) (short : h + 2 ≤ l + d)
    (above below : Prop)
    (hiIn : h + 2 ≤ hi → above) (hiOut : hi ≤ h → ¬ above)
    (loIn : lo + 2 ≤ l → below) (loOut : l ≤ lo → ¬ below) :
    (l ≤ lo → above ∧ ¬ below) ∧ (hi ≤ h → below ∧ ¬ above) := by
  constructor
  · intro accept
    exact ⟨hiIn (by omega),loOut accept⟩
  · intro reject
    exact ⟨loIn (by omega),hiOut reject⟩

/-- After orienting the independent coordinates any accepted vertex
of an increasing set confined to one parity must be the top. -/
theorem onlyTop {I : Type} [Fintype I] [DecidableEq I]
    (f : Finset I → Prop) (inc : ∀ x y, x ⊆ y → f x → f y)
    (sign : ℕ) (same : ∀ x, f x → x.card % 2 = sign)
    {x : Finset I} (accept : f x) : x = Finset.univ := by
  ext i
  simp only [Finset.mem_univ, iff_true]
  by_contra miss
  have h := same (insert i x) (inc x _ (Finset.subset_insert _ _) accept)
  rw [Finset.card_insert_of_not_mem miss] at h
  have a := same x accept
  omega

/-- A fixed assignment off the independent set contributes at most
one covered point even if the threshold also tests uncovered points. -/
theorem coverSize {I : Type} [Fintype I] [DecidableEq I]
    (f : Finset I → Prop) (inc : ∀ x y, x ⊆ y → f x → f y)
    (sign : ℕ) (same : ∀ x, f x → x.card % 2 = sign)
    (s : Finset (Finset I)) (hit : ∀ x ∈ s, f x) : s.card ≤ 1 := by
  apply Finset.card_le_one.mpr
  intro x hx y hy
  exact (onlyTop f inc sign same (hit x hx)).trans
    (onlyTop f inc sign same (hit y hy)).symm

#print axioms differentAt
#print axioms sandwich
#print axioms onlyTop
#print axioms coverSize
end MovingBin
