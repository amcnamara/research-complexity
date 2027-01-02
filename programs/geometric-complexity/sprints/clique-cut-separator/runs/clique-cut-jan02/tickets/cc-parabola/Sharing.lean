import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Sharing
open Finset

variable {I : Type} [Fintype I]

/- On an endpoint a side slack is d times the half length minus an
   optional d. Here d is zero or two, and each tail sign splits as
   a product of a left and right sign, in any partition of the sites. -/
theorem split (d b : ℝ) (w a c : I → ℝ)
    (hd : 0 ≤ d) (hb : b ≤ 1)
    (hw : ∀ i, 0 ≤ w i) (h : ∀ i, -1 ≤ a i * c i) :
    0 ≤ d * (1-b) ∧
    (∀ i, 0 ≤ d*w i + d*w i*a i*c i) ∧
    d * (1 + ∑ i, w i) + d * (∑ i, w i * (a i * c i)) - d*b =
      d * (1-b) + ∑ i, (d*w i + d*w i*a i*c i) := by
  refine ⟨mul_nonneg hd (sub_nonneg.mpr hb), ?_, ?_⟩
  · intro i
    have hi : 0 ≤ 1 + a i * c i := by linarith [h i]
    have hh := mul_nonneg (mul_nonneg hd (hw i)) hi
    linarith only [hh]
  · simp only [mul_add, mul_sub, mul_sum, sum_add_distrib, ← mul_assoc]
    ring

/- Difference of a center-old entry and an old-old entry. Each
   cliquewise difference other than the singleton penalty is positive
   or zero. This inequality handles the possible singleton penalty. -/
theorem center (H p t r extra : ℝ)
    (hr : 3 ≤ r) (hp : p ≤ 2) (ht : 0 ≤ t) (ht' : t ≤ 2*r)
    (hH : 4*r^4 ≤ H) (he : 0 ≤ extra) :
    0 < H - p*t*(r-2) + extra := by
  have hr0 : 0 ≤ r := by linarith
  have hr2 : 0 ≤ r-2 := by linarith
  have ht0 : p*t ≤ 4*r := by linarith [mul_le_mul_of_nonneg_right hp ht]
  have h1 := mul_le_mul_of_nonneg_right ht0 hr2
  have h2 : 1 ≤ r^2 := by nlinarith
  have h3 := mul_le_mul_of_nonneg_left h2 (sq_nonneg r)
  linarith

/- A membership matrix on all singleton rows and all nonempty proper
   sets of the same size has independent rows. The assumptions are
   the kernel equations for one set, and exchanges differing in one
   element. -/
omit [Fintype I] in theorem membership [DecidableEq I] (x : I → ℝ) (k : ℕ)
    (zero : ∀ S : Finset I, S.card = k → (∑ i ∈ S, x i) = 0)
    (nonempty : 0 < k) (sample : ∃ S : Finset I, S.card = k)
    (swaps : ∀ i j : I, i ≠ j → ∃ S : Finset I, S.card + 1 = k ∧ i ∉ S ∧ j ∉ S) :
    ∀ i, x i = 0 := by
  intro i
  have eq (j : I) : x j = x i := by
    by_cases hij : i = j
    · rw [hij]
    obtain ⟨S, hk, hi, hj⟩ := swaps i j hij
    have a := zero (insert i S) ((card_insert_of_not_mem hi).trans hk)
    have b := zero (insert j S) ((card_insert_of_not_mem hj).trans hk)
    rw [sum_insert hi] at a
    rw [sum_insert hj] at b
    linarith
  obtain ⟨S, hk⟩ := sample
  have hs := zero S hk
  simp only [eq, sum_const, hk, nsmul_eq_mul] at hs
  exact (mul_eq_zero.mp hs).resolve_left (Nat.cast_ne_zero.mpr nonempty.ne')

#print axioms split
#print axioms center
#print axioms membership
end Sharing
