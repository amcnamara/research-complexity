import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace UniversalLimits

/-- Only yes rows have to be factored. To query any word, allow a
fresh nonnegative vector, keeping the same column factors. -/
theorem exactTrace {X W : Type} [Fintype W] (yes : Set X)
    (h : X → X → ℝ) (diag : ∀ x, h x x = 0) (e : ℝ) (pos : 0 < e)
    (u v : X → W → ℝ) (hu : ∀ i ∈ yes, ∀ k, 0 ≤ u i k)
    (hv : ∀ j ∉ yes, ∀ k, 0 ≤ v j k)
    (hprod : ∀ i ∈ yes, ∀ j ∉ yes, (∑ k, u i k * v j k) = h i j - e) (x : X) :
    x ∈ yes ↔ ∃ z : W → ℝ, (∀ k, 0 ≤ z k) ∧
      ∀ j ∉ yes, (∑ k, z k * v j k) = h x j - e := by
  constructor
  · exact fun hx => ⟨u x, hu x hx, hprod x hx⟩
  · rintro ⟨z, hz, eq⟩
    by_contra hx
    have nn : 0 ≤ ∑ k, z k * v x k :=
      Finset.sum_nonneg fun k _ => mul_nonneg (hz k) (hv x hx k)
    rw [eq x hx, diag] at nn
    linarith

/-- Orthogonality between sign columns pairs a yes eigenvalue with
the complementary no eigenvalue. Bound the product on the good part. -/
theorem good (x p : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1)
    (lo : p/2 ≤ x) (hi : (1-p)/2 ≤ 1-x) :
    p*(1-p)/4 ≤ x*(1-x) := by
  have hn := mul_le_mul lo hi (div_nonneg (sub_nonneg.mpr hp') zero_le_two)
    ((div_nonneg hp zero_le_two).trans lo)
  linarith

/-- On the balanced slice the total deviation controls the whole
dimension loss without choosing an eigenvalue cutoff. -/
theorem balanced {I : Type} [Fintype I] (x : I → ℝ) (err : ℝ)
    (sq : (∑ i, (x i - 1/2)^2) ≤ 1/2)
    (lost : (∑ i, x i*(1-x i)) ≤ err^2) :
    (Fintype.card I : ℝ) ≤ 2 + 4*err^2 := by
  have he : (∑ i, ((x i - 1/2)^2 + x i*(1-x i))) = (Fintype.card I : ℝ) * (1/4) := by
    calc
      _ = ∑ _i : I, (1/4 : ℝ) := Finset.sum_congr rfl fun i _ => by ring
      _ = _ := by simp
  rw [Finset.sum_add_distrib] at he
  linarith

/-- Use the tensor estimate in the form of a bound on a positive
integer power of the relative spend. This also checks strictness. -/
theorem strictSpend (g b : ℝ) (k : ℕ) (hk : 0 < k) (hb : 0 ≤ b)
    (hb' : b ≤ 9/32) (estimate : g^(2*k) ≤ 2*b^k) : g < 1 := by
  have hu : b^k ≤ b := by
    have h : b^(k-1) ≤ 1 := pow_le_one₀ hb (show b ≤ 1 by linarith)
    rw [← Nat.sub_add_cancel hk, pow_succ]
    simpa using mul_le_mul_of_nonneg_right h hb
  apply lt_of_not_ge
  intro h
  have hs : 1 ≤ g^(2*k) := one_le_pow₀ h
  linarith

theorem tiny (p r n R : ℕ) (cost : R ≤ r + 4*p) (rank : p ≤ n+1+r) :
    R ≤ 5*r + 4*(n+1) := by omega

#print axioms exactTrace
#print axioms good
#print axioms balanced
#print axioms strictSpend
#print axioms tiny
end UniversalLimits
