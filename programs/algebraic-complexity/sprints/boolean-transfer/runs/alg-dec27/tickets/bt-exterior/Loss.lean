import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.Finset.Interval

/- Coefficient and support calculations used in exterior.md. -/
namespace BooleanLoss
open Polynomial Finset

variable {ι R : Type*} [CommSemiring R] [DecidableEq ι]

theorem diagonal (a : ι → R) (s : Finset ι) :
    (∏ i ∈ s, (1 + C (a i) * X)).coeff 0 = (1 : R) ∧
    (∏ i ∈ s, (1 + C (a i) * X)).coeff 1 = ∑ i ∈ s, a i := by
  induction s using Finset.induction_on with
  | empty => simp [coeff_one]
  | @insert i s hi ih =>
    rw [prod_insert hi, sum_insert hi, mul_coeff_zero, mul_coeff_one, ih.1, ih.2]
    simp [coeff_one, coeff_C_mul_X, add_comm]

theorem no_growth (c : R) (a : ι → R) (s : Finset ι) :
    ((1 + C c * X) * ∏ i ∈ s, (1 + C (a i) * X)).coeff 1 = c + ∑ i ∈ s, a i := by
  rw [mul_coeff_one, (diagonal a s).1, (diagonal a s).2]
  simp [coeff_one, coeff_C_mul_X, add_comm]

/-- An individual parameter monomial survives the subset sum exactly when
its support is all positions. This is before testing its total degree. -/
theorem support_sieve [CharP R 2] (s t : Finset ι) (h : s ⊆ t) :
    (∑ u ∈ t.powerset, if s ⊆ u then (1 : R) else 0) = if s = t then 1 else 0 := by
  have interval : t.powerset.filter (fun u => s ⊆ u) = Icc s t := by
    ext u
    rw [mem_filter, mem_powerset, mem_Icc, and_comm]
    rfl
  rw [← sum_filter, interval, sum_const, card_Icc_finset h, nsmul_one, Nat.cast_pow,
    Nat.cast_ofNat, CharTwo.two_eq_zero]
  by_cases he : s = t
  · simp [he]
  · have hlt := card_lt_card (show s ⊂ t from ⟨h, fun ht => he (Subset.antisymm h ht)⟩)
    rw [if_neg he, zero_pow (Nat.sub_ne_zero_of_lt hlt)]

omit [DecidableEq ι] in
/-- A monomial of degree equal to the number of occupied positions is squarefree. -/
theorem no_repeat (s : Finset ι) (e : ι → ℕ) (hp : ∀ i ∈ s, 0 < e i)
    (hc : ∑ i ∈ s, e i = s.card) : ∀ i ∈ s, e i = 1 := by
  intro i hi
  have hle : 1 ≤ e i := hp i hi
  by_contra hn
  have hs : (∑ _j ∈ s, (1 : ℕ)) < ∑ j ∈ s, e j :=
    sum_lt_sum (fun j hj => hp j hj) ⟨i, hi, lt_of_le_of_ne hle (Ne.symm hn)⟩
  simp [hc] at hs

#print axioms BooleanLoss.no_growth
#print axioms BooleanLoss.support_sieve
#print axioms BooleanLoss.no_repeat
end BooleanLoss
