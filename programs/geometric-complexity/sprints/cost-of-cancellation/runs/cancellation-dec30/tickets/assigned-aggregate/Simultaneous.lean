import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max

/-! The all-price cancellation of (27) and the last rank step of (30). -/
namespace AssignedAggregate

open Finset

noncomputable def shifted (x q a : ℝ) : ℝ := max (x + a*q) 0 - a * max q 0

lemma sameValue (x q a : ℝ) (h : |x| < |q|) (ha : 1 ≤ a) :
    shifted x q a = if 0 ≤ q then x else 0 := by
  unfold shifted
  split
  next hq =>
    rw [abs_of_nonneg hq] at h
    have h₁ : q ≤ a*q := by simpa using mul_le_mul_of_nonneg_right ha hq
    have h₂ : 0 ≤ x + a*q := by linarith [neg_le_abs x]
    rw [max_eq_left hq, max_eq_left h₂]
    exact add_sub_cancel_right _ _
  next hq =>
    have h₀ := le_of_not_ge hq
    rw [abs_of_nonpos h₀] at h
    have h₁ : a*q ≤ q := by simpa using mul_le_mul_of_nonpos_right ha h₀
    have h₂ : x + a*q ≤ 0 := by linarith [le_abs_self x]
    rw [max_eq_right h₂, max_eq_right h₀, mul_zero, sub_zero]

noncomputable def clamp (T v : ℝ) := max (-T) (min v T)

/-- Marker meanings are unnecessary. A positive bound must certify
that every absolute offset dominates its absolute datum. -/
theorem silent {ι : Type*} (s : Finset ι) (x q : ι → ℝ) (T : ℝ)
    (ht : 0 ≤ T) (cert : 0 < T → ∀ h ∈ s, |x h| < |q h|) :
    let S := fun a : ℝ => ∑ h ∈ s, shifted (x h) (q h) a
    clamp T (S 1 - S 2) = 0 ∧ clamp T (S 1 + S 2 - 2 * S 3) = 0 := by
  intro S
  rcases ht.eq_or_lt with h | h
  · have allZero (a : ℝ) : clamp T a = 0 := by
      rw [clamp, ← h, neg_zero, max_eq_left (min_le_right a 0)]
    exact ⟨allZero _, allZero _⟩
  have common (a : ℝ) (ha : 1 ≤ a) : S a = S 1 := by
    apply sum_congr rfl
    intro i hi
    rw [sameValue _ _ a (cert h i hi) ha, sameValue _ _ 1 (cert h i hi) le_rfl]
  have hz : clamp T 0 = 0 := by
    rw [clamp, min_eq_left ht, max_eq_right (neg_nonpos.mpr ht)]
  rw [common 2 (by linarith), common 3 (by linarith), sub_self,
    ← two_mul, sub_self, hz]
  exact ⟨rfl, rfl⟩

/-- For each fixed data position, the coefficients tested against
the orthogonal address functions have trivial kernel. -/
theorem coefficientKernel {ι : Type*} [Fintype ι] (s : ι → Finset ι)
    (c α β : ι → ℝ) (τ : ℝ) (ht : (Fintype.card ι : ℝ) < τ)
    (ha : ∀ i, |α i| ≤ 1) (hb : ∀ i, 1 ≤ β i)
    (eq : ∀ i, α i * (∑ j ∈ s i, c j) + τ * β i * c i = 0) :
    ∀ i, c i = 0 := by
  intro i
  by_contra h
  obtain ⟨p, _, hp⟩ := exists_max_image univ (fun j => |c j|) ⟨i, mem_univ i⟩
  have hpos : 0 < |c p| := (abs_pos.mpr h).trans_le (hp i (mem_univ i))
  have hτ : 0 < τ := lt_of_le_of_lt (Nat.cast_nonneg _) ht
  have hβ : τ ≤ τ * β p := by simpa using mul_le_mul_of_nonneg_left (hb p) hτ.le
  have hsum := sum_le_card_nsmul (s p) (fun j => |c j|) |c p|
    (fun j _ => hp j (mem_univ j))
  rw [nsmul_eq_mul] at hsum
  have hc : ((s p).card : ℝ) < τ :=
    lt_of_le_of_lt (Nat.cast_le.mpr (card_le_univ _)) ht
  have he : τ * β p * c p = -(α p * (∑ j ∈ s p, c j)) := by linarith [eq p]
  apply lt_irrefl (τ * |c p|)
  calc
    τ * |c p| ≤ τ * β p * |c p| := mul_le_mul_of_nonneg_right hβ hpos.le
    _ = |τ * β p * c p| := by rw [abs_mul, abs_of_pos (hτ.trans_le hβ)]
    _ = |α p| * |∑ j ∈ s p, c j| := by rw [he, abs_neg, abs_mul]
    _ ≤ |∑ j ∈ s p, c j| := by
      simpa using mul_le_mul_of_nonneg_right (ha p) (abs_nonneg (∑ j ∈ s p, c j))
    _ ≤ ∑ j ∈ s p, |c j| := abs_sum_le_sum_abs _ _
    _ ≤ ((s p).card : ℝ) * |c p| := hsum
    _ < τ * |c p| := mul_lt_mul_of_pos_right hc hpos

#print axioms silent
#print axioms coefficientKernel

end AssignedAggregate
