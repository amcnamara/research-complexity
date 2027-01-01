import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseTriples

/- Four gaps and the clipping of an omission position. -/
theorem four_gaps (a b c d : ℝ) (hs : a+b+c+d ≤ 3) :
    1 ≤ 16*(1-a) ∨ 1 ≤ 16*(a-b) ∨ 1 ≤ 16*(b-c) ∨ 1 ≤ 16*(c-d) := by
  by_contra! h
  obtain ⟨h₁,h₂,h₃,h₄⟩ := h
  linarith

theorem omission (q L before clipped : ℝ) (hq : 0 ≤ q) (hl : q ≤ L)
    (h : (before = 0 ∨ before = L) ∧ (clipped = 0 ∨ clipped = L)) :
    min q (min clipped (L-before)) = if before = 0 ∧ clipped = L then q else 0 := by
  rcases h with ⟨h|h, g|g⟩ <;> subst before <;> subst clipped <;>
    simp [hq, hl, hq.trans hl] <;> split_ifs <;> linarith

noncomputable def g (j : ℝ) := (j-1)*(j-2)/2

/-- A predicted assignment can produce a negative base. -/
theorem complement (j l : ℝ) : g (j+l) = g (3-j-l) := by
  unfold g
  ring

theorem positive_shift (j l : ℝ) : g (j+l) = g l + (l-1)*j + j*(j-1)/2 := by
  unfold g
  ring

noncomputable def phi (m x : ℝ) := m*x + x*(x-1)/2

theorem signed_single (m a b e : ℝ) (hm : -1 ≤ m ∧ m ≤ 1)
    (hab : (a = 0 ∨ a = 1 ∨ a = -1) ∧ (b = 0 ∨ b = 1 ∨ b = -1))
    (same : 0 ≤ a*b) (he : 0 ≤ e) (hx : a = b ∨ 1 ≤ e) :
    0 ≤ 2*e + phi m a - phi m b := by
  rcases hx with h|h
  · rw [h]
    linarith
  · unfold phi
    rcases hab with ⟨h₁|h₁|h₁, h₂|h₂|h₂⟩ <;> subst a <;> subst b <;> linarith [hm.1, hm.2]

theorem signed_pair (a b c d e f : ℝ)
    (hb : |b| ≤ 1) (hc : |c| ≤ 1) (he : |a-b| ≤ e) (hf : |c-d| ≤ f) :
    0 ≤ e + f + a*c - b*d := by
  have h₁ : |(a-b)*c| ≤ e := by
    rw [abs_mul]
    exact (mul_le_of_le_one_right (abs_nonneg _) hc).trans he
  have h₂ : |b*(c-d)| ≤ f := by
    rw [abs_mul]
    exact (mul_le_of_le_one_left (abs_nonneg _) hb).trans hf
  linarith [(abs_le.mp h₁).1, (abs_le.mp h₂).1]

/-- The mass left for an individual mismatched choice after all three brackets. -/
theorem terminal_budget (n k p pairs light : ℝ) (hp : 0 ≤ p)
    (hn : n ≤ k + 3) (hpair : pairs ≤ (n-1)*p) (hlight : light ≤ 3*p) :
    0 ≤ (k+8-2)*p - pairs - light := by
  linarith [mul_le_mul_of_nonneg_right hn hp]

variable {I J : Type*} [Fintype I] [Fintype J]
open Finset

/-- Use half the sum over ordered distinct pairs by taking a symmetric
zero-diagonal tensor. The single sums left after switching agree exactly. -/
theorem terminal_identity (p e : I → ℝ) (r : I → I → ℝ) (w : I → J → ℝ) (K : ℝ)
    (hs : ∀ i j, r i j = r j i) :
    (∑ i, p i * (2*e i)) +
      (∑ i, ∑ j, r i j * (e i+e j))/2 +
      (∑ i, ∑ j, w i j * e i) +
      (∑ i, e i * ((K-2)*p i - (∑ j, r i j) - (∑ j, w i j))) =
      K * ∑ i, p i * e i := by
  have h : (∑ i, ∑ j, r i j * e j) = ∑ i, ∑ j, r i j * e i := by
    rw [sum_comm]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    rw [hs j i]
  simp only [mul_add, sum_add_distrib, h, ← sum_mul]
  rw [show ∀ x : ℝ, (x+x)/2 = x by intro x; ring]
  simp only [← sum_add_distrib, mul_sum]
  apply sum_congr rfl
  intro i _
  ring

/-- The new bounded image coefficients can enter the mass equations with
either sign. They cancel the nonlinear part of the final copy readings. -/
theorem telescope (u B c F : I → ℝ) (r : I → I → ℝ)
    (eq : ∀ i, u i = B i + c i + ∑ j, r j i) :
    ∑ i, (u i * F i - ∑ j, r i j * F j) =
      (∑ i, B i * F i) + ∑ i, c i * F i := by
  rw [sum_sub_distrib, sum_comm (s := univ) (t := univ)]
  simp only [eq, add_mul, sum_mul, sum_add_distrib]
  ring

theorem opposite (e f a b c d : ℝ)
    (h₁ : e+a+b = 0) (h₂ : e+c+d = 0)
    (h₃ : f+a+c = 0) (h₄ : f+b+d = 0) : e = f := by
  linarith

theorem shift (a b g : ℝ) (h : a+b+g = 0) : a+g/2 = -(b+g/2) := by linarith

/-- An actual winner at a strictly positive average of affine deficits
is a common winner, including when there are several tied preimages. -/
theorem common (p loss : I → ℝ) (hp : ∀ i, 0 < p i) (hl : ∀ i, 0 ≤ loss i)
    (hz : ∑ i, p i*loss i = 0) (i : I) : loss i = 0 := by
  have hn (j : I) (_ : j ∈ univ) := mul_nonneg (hp j).le (hl j)
  have h := single_le_sum hn (mem_univ i)
  by_contra ne
  linarith [mul_pos (hp i) (lt_of_le_of_ne (hl i) (Ne.symm ne))]

theorem cube_step (x y m c : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hm : 1 ≤ m)
    (hc : 0 ≤ c) (hub : x ≤ m+1) (hl : (m+1-y)*m^2 ≤ c) :
    x^3 ≤ y^3 + 12*c := by
  by_cases h : x ≤ y
  · linarith [pow_le_pow_left₀ hx h 3]
  have h := lt_of_not_ge h
  have hxy : x-y ≤ m+1-y := by linarith
  have h₂ : x^2+x*y+y^2 ≤ 12*m^2 := by
    have hh : x ≤ 2*m := by linarith
    have ht : y ≤ 2*m := by linarith
    nlinarith [mul_self_le_mul_self hx hh, mul_self_le_mul_self hy ht,
      mul_le_mul hh ht hy (by linarith : (0:ℝ) ≤ 2*m)]
  have hr := mul_le_mul_of_nonneg_left h₂ (sub_nonneg.mpr h.le)
  nlinarith [mul_le_mul_of_nonneg_right hxy (sq_nonneg m)]

section PairSpaces
open Module
variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    [AddCommGroup W] [Module ℝ W]

/-- For a row of pivots after the earlier labels have been exposed, a
simultaneous record of both signed evaluations separates all forms if
the differences do. Thus the mean rank is at least dim V / (2·card I). -/
theorem signed_pivot (p n : I → V →ₗ[ℝ] W)
    (sep : ∀ x y : V, (∀ i, p i x - n i x = p i y - n i y) → x = y) :
    finrank ℝ V ≤ ∑ i, (finrank ℝ (LinearMap.range (p i)) +
                         finrank ℝ (LinearMap.range (n i))) := by
  let f := LinearMap.pi (fun i => (p i).rangeRestrict.prod (n i).rangeRestrict)
  have inj : Function.Injective f := by
    intro x y he
    apply sep x y
    intro i
    have hi := congrFun he i
    have hp : p i x = p i y := congrArg Subtype.val (congrArg Prod.fst hi)
    have hn : n i x = n i y := congrArg Subtype.val (congrArg Prod.snd hi)
    rw [hp, hn]
  simpa only [finrank_pi_fintype, finrank_prod] using
    (LinearMap.finrank_le_finrank_of_injective inj)

/-- Coordinates vanishing on both graph spaces can have at most the
dimension of the remaining quotient, plus the observed hidden rank. -/
theorem active_overlap (M T K : Submodule ℝ V) (f : V →ₗ[ℝ] W)
    (ht : T ≤ M) (hk : K ≤ M) (hzero : T ≤ LinearMap.ker f)
    (hdis : Disjoint T K) (err : ℕ)
    (hcod : finrank ℝ M ≤ finrank ℝ T + finrank ℝ K + err) :
    finrank ℝ (M.map f) ≤ finrank ℝ (K.map f) + err := by
  have rn (U : Submodule ℝ V) :
      finrank ℝ (U.map f) + finrank ℝ (U ⊓ LinearMap.ker f : Submodule ℝ V) = finrank ℝ U := by
    have r := (f.domRestrict U).finrank_range_add_finrank_ker
    rw [LinearMap.range_domRestrict] at r
    change finrank ℝ (U.map f) + finrank ℝ (LinearMap.ker (f.comp U.subtype)) = _ at r
    rw [LinearMap.ker_comp, (U.equivSubtypeMap _).finrank_eq,
        Submodule.map_comap_subtype] at r
    exact r
  have mh := rn M
  have kh := rn K
  have inc : T ⊔ K ⊓ LinearMap.ker f ≤ M ⊓ LinearMap.ker f :=
    sup_le (le_inf ht hzero) (inf_le_inf_right _ hk)
  have bound := Submodule.finrank_mono inc
  have eq := Submodule.finrank_sup_add_finrank_inf_eq T (K ⊓ LinearMap.ker f)
  rw [(hdis.mono_right inf_le_left).eq_bot, finrank_bot] at eq
  omega

end PairSpaces

#print axioms signed_pivot
#print axioms active_overlap
#print axioms four_gaps
#print axioms omission
#print axioms complement
#print axioms positive_shift
#print axioms signed_single
#print axioms signed_pair
#print axioms terminal_budget
#print axioms terminal_identity
#print axioms telescope
#print axioms opposite
#print axioms shift
#print axioms common
#print axioms cube_step
end DenseTriples
