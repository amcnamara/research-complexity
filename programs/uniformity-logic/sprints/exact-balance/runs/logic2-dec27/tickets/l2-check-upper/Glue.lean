import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Defs
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace UpperReview

section Glue
variable {K A B : Type} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
  [Fintype A] [Fintype B]

/-- One fixed assignment to the shared rows. The remaining old and new
row variables have state spaces A and B. No division by a positive
probability is needed on a zero fibre. -/
theorem splice (p : A → K) (q : B → K) (m : K)
    (pn : ∀ a, 0 ≤ p a) (qn : ∀ b, 0 ≤ q b)
    (left : ∑ a, p a = m) (right : ∑ b, q b = m) :
    ∃ w : A → B → K, (∀ a b, 0 ≤ w a b) ∧
      (∀ a, ∑ b, w a b = p a) ∧ (∀ b, ∑ a, w a b = q b) ∧
      ∀ a b, 0 < w a b → 0 < p a ∧ 0 < q b := by
  by_cases h : m = 0
  · rw [h] at left right
    have pl := (Finset.sum_eq_zero_iff_of_nonneg (fun a _ => pn a)).mp left
    have qr := (Finset.sum_eq_zero_iff_of_nonneg (fun b _ => qn b)).mp right
    refine ⟨fun _ _ => 0, fun _ _ => le_rfl, ?_, ?_, ?_⟩
    · intro a
      simp [pl a (Finset.mem_univ a)]
    · intro b
      simp [qr b (Finset.mem_univ b)]
    · exact fun _ _ h0 => False.elim (lt_irrefl _ h0)
  · have mn : 0 ≤ m := left ▸ Finset.sum_nonneg (fun a _ => pn a)
    refine ⟨fun a b => p a * q b / m, ?_, ?_, ?_, ?_⟩
    · exact fun a b => div_nonneg (mul_nonneg (pn a) (qn b)) mn
    · intro a
      simp only [div_eq_mul_inv]
      rw [← Finset.sum_mul, ← Finset.mul_sum, right, ← div_eq_mul_inv, mul_div_cancel_right₀ _ h]
    · intro b
      simp only [div_eq_mul_inv]
      rw [← Finset.sum_mul, ← Finset.sum_mul, left, mul_comm m, ← div_eq_mul_inv, mul_div_cancel_right₀ _ h]
    · intro a b pos
      change 0 < p a * q b / m at pos
      constructor
      · exact lt_of_le_of_ne (pn a) (by intro eq; rw [← eq, zero_mul, zero_div] at pos; exact lt_irrefl _ pos)
      · exact lt_of_le_of_ne (qn b) (by intro eq; rw [← eq, mul_zero, zero_div] at pos; exact lt_irrefl _ pos)

omit [LinearOrder K] [IsStrictOrderedRing K] in
/-- Aggregate over corner outcomes, using pair mass rather than an assumed
joint law over all answers. Inputs are per-slot expectations multiplied
by the mass of the corner and the type mass at each name. -/
theorem mix (joint : A → B → K) (weight hist : A → K) (marginal : B → K)
    (owners : ∀ a, weight a * hist a = ∑ b, joint a b)
    (corner : ∀ b, ∑ a, joint a b = marginal b) :
    (∑ a, weight a * hist a) = ∑ b, marginal b := by
  simp only [owners]
  rw [Finset.sum_comm]
  simp only [corner]

end Glue

/-- The deficit through any short transcript, with no integrality assumption. -/
theorem defects {K : Type} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (w c m a u f : K)
    (coverage : 2*w = 1+2*c*m-a+u) (votes : w = 1+c*m-a-f)
    (ha : 0 ≤ a) (hu : 0 ≤ u) (hf : 0 ≤ f) :
    a + u + 2*f = 1 ∧ f < 1 ∧ u < 2 := by
  have eq : a + u + 2*f = 1 := by linear_combination 2*votes - coverage
  exact ⟨eq, by linarith, by linarith⟩

/-- At a short transcript the root and corner masses need not a priori
be integers. If all nonisolates are covered and every eligible slot wins,
these two accounting identities determine both. -/
theorem recount {K : Type} [Field K] [CharZero K] (c m a w : K)
    (coverage : 2*w = 1+2*c*m-a) (votes : w = 1+c*m-a) :
    a = 1 ∧ c*m = w := by
  constructor
  · linear_combination 2*votes - coverage
  · linear_combination votes - coverage

#print axioms splice
#print axioms mix
#print axioms defects
#print axioms recount
end UpperReview
