import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Error is charged only beyond half the absolute gap. All updates use
the previous ordering on the opposite side. -/
namespace BoxCorrection
open Finset

noncomputable def cost (z r g : ℝ) := max (|z - (r+g)| - |g|/2) 0

theorem envelope (z r g : ℝ) : |z - (r+g)| ≤ cost z r g + |g|/2 := by
  unfold cost
  linarith only [le_max_left (|z - (r+g)| - |g|/2) 0]

/-- An intruder with estimate x precedes a missed element with estimate y. -/
theorem inversion (x y r u v : ℝ) (h : x ≤ y) (hu : 0 ≤ u) (hv : v ≤ 0) :
    |u|+|v| ≤ 2*(cost x r u + cost y r v) := by
  have i := (abs_le.mp (envelope x r u)).1
  have j := (abs_le.mp (envelope y r v)).2
  rw [abs_of_nonneg hu] at i ⊢
  rw [abs_of_nonpos hv] at j ⊢
  linarith

theorem nearest (z r k g : ℝ) (h : |k-z| ≤ |z-r|) :
    |k-r| ≤ 2*cost z r g + 3*|g| := by
  have tr := abs_sub_le k z r
  have zz := abs_sub_le z (r+g) r
  rw [add_sub_cancel_left] at zz
  linarith only [tr, zz, h, envelope z r g]

/-- The term in the positive part is the remaining cost of using
a prefix with l omissions, after subtracting the new gap allowance. -/
theorem update (z y r k g δ η l : ℝ) (hd : 0 ≤ δ) (he : 0 ≤ η)
    (hk : |k-z| ≤ |z-r|) (hy : |y-(r+g)| ≤ η+δ*(2*l+|k-r|)) :
    cost y r g ≤ η + 2*δ*cost z r g + max (2*δ*l-(1/2-3*δ)*|g|) 0 := by
  have a := mul_le_mul_of_nonneg_left (nearest z r k g hk) hd
  have b : 0 ≤ cost z r g := le_max_right _ _
  unfold cost at *
  apply max_le
  · linarith only [a, hy, le_max_left (2*δ*l-(1/2-3*δ)*|g|) 0]
  · exact add_nonneg (add_nonneg he (mul_nonneg (mul_nonneg (by norm_num) hd) b))
      (le_max_right _ _)

variable {I : Type*} [Fintype I]

/-- B is the sum of gaps over omissions and intruders. For each S the cut
premise is obtained by applying the optimality inequality twice, once to
each part of S. Charge *only* the subset on which the penalty is positive. -/
theorem charge (g : I → ℝ) (l B δ : ℝ) (hl : 0 ≤ l) (hd : δ ≤ 1/128)
    (cut : ∀ S : Finset I, (1-δ)*S.card*l ≤ (∑ i ∈ S, |g i|) + B) :
    (∑ i, max (2*δ*l-(1/2-3*δ)*|g i|) 0) ≤ 3/128*B := by
  classical
  let a := fun i => 2*δ*l-(1/2-3*δ)*|g i|
  let S := univ.filter (fun i => 0 < a i)
  have id : (∑ i, max (a i) 0) = ∑ i ∈ S, a i := by
    unfold S
    rw [sum_filter]
    apply sum_congr rfl
    intro i _
    by_cases h : 0 < a i
    · rw [if_pos h, max_eq_left h.le]
    · rw [if_neg h, max_eq_right (not_lt.mp h)]
  change ∑ i, max (a i) 0 ≤ _
  rw [id]
  simp only [a, sum_sub_distrib, ← mul_sum, sum_const, nsmul_eq_mul]
  have h : 0 ≤ (S.card : ℝ) * l := mul_nonneg (Nat.cast_nonneg _) hl
  have d : 0 ≤ ∑ i ∈ S, |g i| := sum_nonneg (fun _ _ => abs_nonneg _)
  linarith only [mul_le_mul_of_nonneg_right hd h, mul_le_mul_of_nonneg_right hd d,
    cut S, h, d]

theorem side (g before after : I → ℝ) (l B δ η opposite : ℝ)
    (hl : 0 ≤ l) (hd : δ ≤ 1/128) (hn : ∀ i, 0 ≤ before i)
    (inv : B ≤ 2*opposite)
    (cut : ∀ S : Finset I, (1-δ)*S.card*l ≤ (∑ i ∈ S, |g i|) + B)
    (step : ∀ i, after i ≤ η + 2*δ*before i + max (2*δ*l-(1/2-3*δ)*|g i|) 0) :
    (∑ i, after i) ≤ Fintype.card I * η + (∑ i, before i)/64 + 3*opposite/64 := by
  have h := sum_le_sum (s := univ) (fun i _ => step i)
  simp only [sum_add_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul] at h
  have s : 0 ≤ ∑ i, before i := sum_nonneg fun i _ => hn i
  linarith only [h, inv, charge g l B δ hl hd cut, mul_le_mul_of_nonneg_right hd s]

theorem both (a b c d p q η : ℝ)
    (left : c ≤ p*η+a/64+3*b/64) (right : d ≤ q*η+b/64+3*a/64) :
    c+d ≤ (p+q)*η+(a+b)/16 := by
  linarith

#print axioms envelope
#print axioms inversion
#print axioms nearest
#print axioms update
#print axioms charge
#print axioms side
#print axioms both

end BoxCorrection
