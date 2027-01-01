import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureCyclic

open Finset

section
variable {I : Type*} [Fintype I]

omit [Fintype I] in
/-- A shift of small average weight exists when at least seven occur. -/
theorem small (S : Finset I) (w : I → ℝ) (hS : 7 ≤ S.card)
    (total : ∑ i ∈ S, w i ≤ 2) : ∃ i ∈ S, w i ≤ 2/7 := by
  by_contra! no
  have ne : S.Nonempty := card_pos.mp (by omega)
  have h := sum_lt_sum_of_nonempty ne no
  rw [sum_const, nsmul_eq_mul] at h
  have hh : (7:ℝ) ≤ S.card := by exact_mod_cast hS
  linarith

/-- The maximum shift is at least one third, using both representatives. -/
theorem heavy (m x y z : ℝ) (total : x+y+z = 1)
    (hx : x ≤ m) (hy : y ≤ m) (hz : z ≤ m) : 1/3 ≤ m := by linarith

/-- The perturbation is chosen once using the smallest positive simplex
    weight at any vertex of the bounded lift. -/
theorem gap (w a : I → ℝ) (m η δ : ℝ) (i : I)
    (h₁ : ∀ j, 0 ≤ a j) (h₂ : ∑ j, a j = 1) (h₃ : ∀ j, w j ≤ m)
    (hl : 1/3 ≤ m) (hi : w i ≤ 2/7) (hd : δ ≤ a i) (scale : 63*η < δ) :
    ∑ j, a j * w j + 3*η < m := by
  have ht := single_le_sum (f := fun j => a j * (m-w j))
    (fun j _ => mul_nonneg (h₁ j) (sub_nonneg.mpr (h₃ j))) (mem_univ i)
  simp_rw [mul_sub] at ht
  rw [sum_sub_distrib, ← sum_mul, h₂, one_mul] at ht
  have hp := mul_le_mul_of_nonneg_left
    (show (1:ℝ)/21 ≤ m-w i by linarith) (h₁ i)
  linarith

/-- All the tight scores and both moving scores are bounded separately.
    Either a physical moving triple reaches the bound or there is a gap. -/
theorem saturation (τ h x y a b c : ℝ) (ht : h ≤ τ)
    (hx : x ≤ c) (hy : y ≤ c) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hp : 0 < a+b) (win : τ+(a+b)*c ≤ h+a*x+b*y) :
    x = c ∨ y = c := by
  by_contra! ne
  have hl := lt_of_le_of_ne hx ne.1
  have hr := lt_of_le_of_ne hy ne.2
  rcases lt_or_eq_of_le ha with hpos | hzero
  · nlinarith [mul_lt_mul_of_pos_left hl hpos, mul_le_mul_of_nonneg_left hy hb]
  · nlinarith [mul_lt_mul_of_pos_left hr (show 0 < b by linarith)]

theorem capped (a b c rest : ℝ) (ha : a ≤ 1) (hb : b ≤ 1) (hc : c ≤ 1)
    (h : 3 ≤ a+b+c) (nonneg : 0 ≤ rest) (budget : a+b+c+rest ≤ 3) :
    a = 1 ∧ b = 1 ∧ c = 1 ∧ rest = 0 := by
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

end

#print axioms small
#print axioms heavy
#print axioms gap
#print axioms saturation
#print axioms capped
end MixtureCyclic
