import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite probability calculations for the distribution on partitions in proof.md. -/
namespace LatePair
open Finset

variable {I R Ω : Type*} [Fintype I] [Fintype Ω]

/-- Requiring one success per visited block and one per duplicate leaves
the weight of any partition multiplied by the same factor. -/
theorem constant_weight (p : ℝ) (m : ℕ) (a : Ω → ℕ)
    (ha : ∀ ω, a ω ≤ m) (μ f : Ω → ℝ) :
    (∑ ω, (μ ω * p^(a ω) * p^(m - a ω)) * f ω) =
      p^m * ∑ ω, μ ω * f ω := by
  rw [mul_sum]
  apply sum_congr rfl
  intro ω _
  rw [mul_assoc (μ ω), ← pow_add, Nat.add_sub_of_le (ha ω)]
  ring

variable [DecidableEq I] [DecidableEq R]

/-- A fixed pair and one partition. B is the block of its first row.
Every letter that forces a mark on B belongs to the image of B. -/
theorem one_draw (x : R → I) (v : R) (B : Finset R) (a : I → ℝ) (p b : ℝ)
    (hp : 0 ≤ p) (small : (B.card : ℝ) ≤ b)
    (cap : ∀ i, a i ≤ 1)
    (free : ∀ i, v ∈ B → i ∉ B.image x → a i ≤ p) :
    (∑ i, a i) ≤ (Fintype.card I : ℝ) * p +
      (Fintype.card I : ℝ) * (if v ∈ B then (0 : ℝ) else 1) + b := by
  have pt (i : I) : a i ≤
      p + (if v ∈ B then (0 : ℝ) else 1) + (if i ∈ B.image x then (1 : ℝ) else 0) := by
    by_cases hv : v ∈ B
    · rw [if_pos hv]
      by_cases hi : i ∈ B.image x
      · rw [if_pos hi]
        linarith [cap i]
      · rw [if_neg hi]
        simpa using free i hv hi
    · rw [if_neg hv]
      split <;> linarith [cap i]
  have count : (∑ i : I, if i ∈ B.image x then (1 : ℝ) else 0) ≤ b := by
    rw [← sum_filter]
    have h : ((B.image x).card : ℝ) ≤ (B.card : ℝ) := by
      exact_mod_cast (card_image_le (s := B) (f := x))
    have eq : univ.filter (fun i => i ∈ B.image x) = B.image x := by
      ext i
      simp
    rw [eq]
    simpa using h.trans small
  refine (sum_le_sum (s := univ) (fun i _ => pt i)).trans ?_
  rw [sum_add_distrib, sum_add_distrib]
  simpa [nsmul_eq_mul] using add_le_add_right count
    ((Fintype.card I : ℝ) * p + (Fintype.card I : ℝ) * (if v ∈ B then (0 : ℝ) else 1))

/-- Equation (2). The partitions have the same marginal law μ at each index.
The two probability bounds on a are supplied for the conditioned experiment. -/
theorem pair_charge (x : R → I) (v : R) (B : Ω → Finset R) (a : I → Ω → ℝ)
    (μ : Ω → ℝ) (p b η : ℝ)
    (hp : 0 ≤ p) (nonneg : ∀ ω, 0 ≤ μ ω) (mass : ∑ ω, μ ω = 1)
    (small : ∀ ω, ((B ω).card : ℝ) ≤ b)
    (splitBound : (∑ ω, μ ω * (if v ∈ B ω then (0 : ℝ) else 1)) ≤ η)
    (cap : ∀ i ω, a i ω ≤ 1)
    (free : ∀ i ω, v ∈ B ω → i ∉ (B ω).image x → a i ω ≤ p) :
    (∑ i, ∑ ω, μ ω * a i ω) ≤
      (Fintype.card I : ℝ) * p + (Fintype.card I : ℝ) * η + b := by
  rw [sum_comm]
  have h (ω : Ω) := mul_le_mul_of_nonneg_left
    (one_draw x v (B ω) (fun i => a i ω) p b hp (small ω)
      (fun i => cap i ω) (fun i => free i ω)) (nonneg ω)
  simp only [mul_sum] at h
  refine (sum_le_sum (s := univ) (fun ω _ => h ω)).trans ?_
  simp only [mul_add, sum_add_distrib, ← sum_mul, mass, one_mul]
  refine add_le_add (add_le_add le_rfl ?_) le_rfl
  simp_rw [mul_left_comm (μ _) (Fintype.card I : ℝ)]
  rw [← mul_sum]
  exact mul_le_mul_of_nonneg_left splitBound (Nat.cast_nonneg _)

#print axioms constant_weight
#print axioms one_draw
#print axioms pair_charge
end LatePair
