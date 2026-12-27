import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-!
The injection underlying the shifted parity bound. A family of affine
functions is nonnegative on every single-bit neighbor of each excluded
word. For each excluded word a nonnegative combination is strictly
negative there. No lower bound on the margin and no support assumption.
-/

namespace ShiftWitness

variable {I Y V : Type} [Fintype I] [DecidableEq I]

def flip (x : I → Bool) (i : I) : I → Bool :=
  fun j => if j = i then !(x j) else x j

noncomputable def eval (b : ℝ) (a : I → ℝ) (x : I → Bool) : ℝ :=
  b + ∑ i, if x i then a i else 0

theorem opposite (b : ℝ) (a : I → ℝ) (x y : I → Bool) (i : I)
    (diff : x i ≠ y i) :
    eval b a x + eval b a y =
    eval b a (flip x i) + eval b a (flip y i) := by
  have h :
      (∑ j, if x j then a j else 0) + (∑ j, if y j then a j else 0) =
      (∑ j, if flip x i j then a j else 0) + (∑ j, if flip y i j then a j else 0) := by
    rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j _
    by_cases e : j = i
    · subst j
      cases hx : x i <;> cases hy : y i <;> simp_all [flip]
    · simp [flip, e]
  unfold eval
  linarith

variable [Fintype Y] [Fintype V]

/-- For a projected separator pick the excluding inequality directly.
For a lifted matrix use the next theorem with the vertex coefficients. -/
theorem count (word : Y → I → Bool) (one : Function.Injective word)
    (b : V → ℝ) (a : V → I → ℝ)
    (good : ∀ y i v, 0 ≤ eval (b v) (a v) (flip (word y) i))
    (bad : ∀ y, ∃ v, eval (b v) (a v) (word y) < 0) :
    Fintype.card Y ≤ Fintype.card V := by
  choose witness hw using bad
  apply Fintype.card_le_of_injective witness
  intro y z shared
  by_contra hne
  have diff : ∃ i, word y i ≠ word z i := by
    by_contra! h
    exact hne (one (funext h))
  obtain ⟨i, hi⟩ := diff
  have neg := hw y
  rw [shared] at neg
  have eq := opposite (b (witness z)) (a (witness z)) (word y) (word z) i hi
  linarith [hw z, good y i (witness z), good z i (witness z)]

theorem shifted (word : Y → I → Bool) (one : Function.Injective word)
    (b : V → ℝ) (a : V → I → ℝ)
    (good : ∀ y i v, 0 ≤ eval (b v) (a v) (flip (word y) i))
    (weight : Y → V → ℝ) (pos : ∀ y v, 0 ≤ weight y v)
    (ε : ℝ) (shift : 0 < ε)
    (identity : ∀ y, ∑ v, weight y v * eval (b v) (a v) (word y) = -ε) :
    Fintype.card Y ≤ Fintype.card V := by
  apply count word one b a good
  intro y
  by_contra! nonneg
  have h : 0 ≤ ∑ v, weight y v * eval (b v) (a v) (word y) :=
    Finset.sum_nonneg fun v _ => mul_nonneg (pos y v) (nonneg v)
  rw [identity y] at h
  linarith

#print axioms opposite
#print axioms count
#print axioms shifted
end ShiftWitness
