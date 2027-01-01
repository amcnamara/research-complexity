import Mathlib.NumberTheory.Bertrand
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureOverlap

open scoped BigOperators
open Finset Module

section
variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- Two diagonal blocks vanish. The two off-diagonal ranks add. -/
theorem crossed (U W : Submodule K V) (r t : ℕ)
    (hU : r + finrank K (U ⊓ W : Submodule K V) ≤ finrank K U)
    (hW : t + finrank K (U ⊓ W : Submodule K V) ≤ finrank K W) :
    r + t ≤ finrank K (U ⊔ W : Submodule K V) := by
  have h := Submodule.finrank_sup_add_finrank_inf_eq U W
  omega

/-- Evaluate the common independent coordinates on the full space V.
    Both local spaces lie in its kernel. -/
theorem common {I : Type*} [Fintype I] (U W : Submodule K V)
    (f : V →ₗ[K] (I → K)) (hf : Function.Surjective f)
    (hu : U ≤ LinearMap.ker f) (hw : W ≤ LinearMap.ker f) :
    Fintype.card I + finrank K (U ⊔ W : Submodule K V) ≤ finrank K V := by
  have he := f.finrank_range_add_finrank_ker
  have h := Submodule.finrank_mono (sup_le hu hw)
  rw [LinearMap.range_eq_top.mpr hf, finrank_top, finrank_pi] at he
  omega
end

section
variable {A I : Type*} [Fintype A] [Fintype I] [Nonempty A] [DecidableEq I]

def memInd (s : Finset I) (i : I) : ℝ := if i ∈ s then 1 else 0

theorem card_sum (s : Finset I) : ∑ i, memInd s i = (s.card : ℝ) := by
  simp [memInd, ← sum_filter]

theorem pair_sum (s t : Finset I) :
    ∑ i, memInd s i * memInd t i = ((s ∩ t).card : ℝ) := by
  rw [← card_sum]
  apply sum_congr rfl
  intro i _
  by_cases h : i ∈ s <;> simp [memInd, h]

/-- The same coordinates may be used many times. Their actual second
    moment, rather than the sum of costs over pairs, bounds reuse. -/
theorem repeat_bound (J : A → Finset I) (t : ℕ) (size : ∀ x, (J x).card = t) :
    (t : ℝ)^2 ≤ (Fintype.card I : ℝ) *
      (𝔼 x, 𝔼 y, ((J x ∩ J y).card : ℝ)) := by
  let w : I → ℝ := fun i => 𝔼 x, memInd (J x) i
  have hw : ∑ i, w i = (t : ℝ) := by
    dsimp [w]
    rw [← expect_sum_comm]
    simp_rw [card_sum, size]
    exact expect_const univ_nonempty _
  have hw₂ : (𝔼 x, 𝔼 y, ((J x ∩ J y).card : ℝ)) = ∑ i, (w i)^2 := by
    simp_rw [← pair_sum, expect_sum_comm, pow_two]
    simp only [w, expect_mul_expect]
  rw [hw₂, ← hw]
  simpa only [one_mul, one_pow, sum_const, card_univ, nsmul_eq_mul, mul_one] using
    sum_mul_sq_le_sq_mul_sq (univ : Finset I) (fun _ => (1:ℝ)) w

end

/-- Diagonal reuse costs at most t / s. All other intersections have
    codimension at least 2t, with no disjointness assumption. -/
theorem trade {A I : Type*} [Fintype A] [Fintype I] [Nonempty A] [DecidableEq I]
    (J : A → Finset I) (t : ℕ) (size : ∀ x, (J x).card = t)
    (s v loss k : ℝ) (hs : (Fintype.card A : ℝ) = s)
    (hc : (t : ℝ) = s^2 - s - loss) (hl : 0 ≤ loss)
    (hi : ∀ x y, x ≠ y → ((J x ∩ J y).card : ℝ) + 2*t ≤ v)
    (hk : v ≤ 2*s^2 + k) (hv : 2*(t : ℝ) ≤ v) :
    (s^2 - s - loss)^2 ≤ (Fintype.card I : ℝ) * (k + 2*loss + 3*s) := by
  classical
  have hp : 0 < s := hs ▸ (by exact_mod_cast Fintype.card_pos : (0:ℝ) < Fintype.card A)
  rw [← hc]
  refine (repeat_bound J t size).trans ?_
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  rw [← expect_const (univ_nonempty : (univ : Finset A).Nonempty)
    (k + 2*loss + 3*s)]
  apply expect_le_expect
  intro x _
  calc
    _ ≤ 𝔼 y, (v - 2*t + (if x = y then (t:ℝ) else 0)) := by
      apply expect_le_expect
      intro y _
      by_cases h : x = y
      · subst y
        simp only [inter_self, size, if_true]
        linarith
      · rw [if_neg h]; linarith [hi x y h]
    _ = v - 2*t + (t:ℝ)/s := by
      rw [expect_add_distrib, expect_const univ_nonempty, Fintype.expect_eq_sum_div_card]
      simp [hs]
    _ ≤ _ := by
      have ht : (t : ℝ)/s ≤ s := (div_le_iff₀ hp).mpr (by nlinarith)
      linarith

theorem choose_prime (N : ℕ) (hN : 8 ≤ N) :
    ∃ p : ℕ, Nat.Prime p ∧ N < 8*p ∧ 4*p ≤ N := by
  obtain ⟨p, h, lo, hi⟩ := Nat.exists_prime_lt_and_le_two_mul (N/8) (by omega)
  exact ⟨p, h, by omega, by omega⟩

#print axioms crossed
#print axioms common
#print axioms repeat_bound
#print axioms trade
#print axioms choose_prime
end MixtureOverlap
