import Mathlib.RingTheory.Polynomial.Basic
import Mathlib.Combinatorics.Nullstellensatz
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

open MvPolynomial

namespace MarginalMenu

/-- On a tight patch let i index the proposed states and e an edge forced
    to vanish. The grid may choose a different state at every point. -/
theorem menu_patch {σ I E : Type*} [Finite σ] [Fintype I]
    (p : I → E → MvPolynomial σ ℝ) (cost : I → ℕ)
    (S : σ → Finset ℝ)
    (bound : ∀ i e, (p i e).totalDegree ≤ cost i)
    (room : ∀ j, (∑ i, cost i) < (S j).card)
    (covers : ∀ x : σ → ℝ, (∀ j, x j ∈ S j) → ∃ i, ∀ e, eval x (p i e) = 0) :
    ∃ i, ∀ e, p i e = 0 := by
  classical
  by_contra! hn
  choose edge ne using hn
  let f := ∏ i, p i (edge i)
  have hf : f ≠ 0 := Finset.prod_ne_zero_iff.mpr fun i _ => ne i
  obtain ⟨t, ht, hdeg⟩ := Finset.exists_mem_eq_sup _ (support_nonempty.mpr hf)
    (fun m => m.sum fun _ e => e)
  have htop : f.totalDegree = t.degree := hdeg
  have small : f.totalDegree ≤ ∑ i, cost i :=
    (totalDegree_finset_prod _ (fun i => p i (edge i))).trans
      (Finset.sum_le_sum fun i _ => bound i (edge i))
  have fits (j : σ) : t j < (S j).card := by
    apply lt_of_le_of_lt (Finsupp.le_degree j t)
    rw [← htop]
    exact small.trans_lt (room j)
  obtain ⟨x, hx, hfx⟩ := combinatorial_nullstellensatz_exists_eval_nonzero f t
    (mem_support_iff.mp ht) htop S fits
  obtain ⟨i, hi⟩ := covers x hx
  apply hfx
  unfold f
  rw [map_prod]
  exact Finset.prod_eq_zero (Finset.mem_univ i) (hi (edge i))

/-- The child receives positive weight in an additive certificate. -/
theorem zero_edge {w y others : ℝ}
    (hw : 0 < w) (hy : 0 ≤ y) (ho : 0 ≤ others) (he : w * y + others ≤ 0) :
    y = 0 := by
  by_contra h
  linarith [mul_pos hw (lt_of_le_of_ne hy (Ne.symm h))]

/-- A denominator-cleared loss on half of the rare labels. -/
theorem half_set {m edges : ℝ} (safe : 0 ≤ (2*m-1) - 2*m + (2*m-1)*edges) :
    edges ≠ 0 := by
  intro h
  rw [h, mul_zero] at safe
  linarith

#print axioms menu_patch
#print axioms zero_edge
#print axioms half_set
end MarginalMenu
