import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace WinnerSwitches
open Finset

/-- Four directed tests, optionally with several variants. Each factor 1-count/(j+1) has a supplied
separated representation of width p. Some test on each off-diagonal
has count at most s and positive. -/
theorem four {I : Type} [Fintype I] {p s variants : ℕ}
    (c : I → I → Fin (4*variants) → ℕ)
    (diag : ∀ i r, c i i r = 0)
    (small : ∀ i j, i ≠ j → ∃ r, 0 < c i j r ∧ c i j r ≤ s)
    (a b : Fin (4*variants) × Fin s → I → Fin p → ℝ)
    (splitFactor : ∀ i j (t : Fin (4*variants) × Fin s),
      (∑ k, a t i k * b t j k) = 1 - (c i j t.1 : ℝ) / ((t.2.val : ℝ)+1)) :
    Fintype.card I ≤ p ^ (4*variants*s) := by
  classical
  let A : Matrix I (Fin (4*variants) × Fin s → Fin p) ℝ := fun i f => ∏ t, a t i (f t)
  let B : Matrix (Fin (4*variants) × Fin s → Fin p) I ℝ := fun f j => ∏ t, b t j (f t)
  have id : A * B = 1 := by
    ext i j
    rw [Matrix.mul_apply, Matrix.one_apply]
    change (∑ f : Fin (4*variants) × Fin s → Fin p,
      (∏ t, a t i (f t)) * ∏ t, b t j (f t)) = _
    simp_rw [← prod_mul_distrib]
    rw [← Fintype.prod_sum (fun t k => a t i k * b t j k)]
    simp_rw [splitFactor]
    by_cases e : i = j
    · subst j
      simp [diag]
    rw [if_neg e]
    obtain ⟨r, pos, le⟩ := small i j e
    let k : Fin s := ⟨c i j r - 1, by omega⟩
    apply prod_eq_zero (mem_univ (r,k))
    have hk : (k.val : ℝ) + 1 = c i j r := by
      exact_mod_cast (show k.val + 1 = c i j r by dsimp [k]; omega)
    have nz : (c i j r : ℝ) ≠ 0 := by exact_mod_cast pos.ne'
    change 1 - (c i j r : ℝ) / ((k.val : ℝ)+1) = 0
    rw [hk, div_self nz, sub_self]
  have bound := (Matrix.rank_mul_le_left A B).trans (Matrix.rank_le_card_width A)
  rw [id, Matrix.rank_one] at bound
  simpa using bound

/-- The slot and group margins from the two layers of the block price. -/
theorem slot (x y h : ℤ) (hx : h ≤ x) (hy : h ≤ y)
    (h0 : 0 ≤ h) : 2*h - x*y ≤ 1 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hy),
    mul_nonneg h0 (sub_nonneg.mpr hx), mul_nonneg h0 (sub_nonneg.mpr hy),
    sq_nonneg (h-1)]

theorem groups (x y : ℤ) : x*y-x*(x-1)-y*(y-1) ≤ 1 := by
  nlinarith [sq_nonneg (x-y), sq_nonneg (x-1), sq_nonneg (y-1)]

#print axioms four
#print axioms slot
#print axioms groups
end WinnerSwitches
