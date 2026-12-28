import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/- Scalar and discrete parts of mean_vote.md. All moment entries here are
unnormalized joint masses, except the two one-leaf inequalities. -/
namespace MeanVote

/-- Backward distances from the first endpoint, after cutting at distance zero.
Each arc excludes its far endpoint. The two distances may be chosen separately. -/
theorem arcs {m t a b x : ℕ} (hm : 0 < m) (low : m ≤ 3*t) (high : 2*t ≤ m)
    (ha : 4*a ≤ m) (hb : 4*b ≤ m) :
    a ≤ t ∧ t+b < m ∧ ¬ (x < a ∧ t ≤ x ∧ x < t+b) := by
  omega

/-- Two observed coverages, on disjoint arcs, in the same conditioning. -/
theorem two_hits (start ca cb za zb d : ℝ)
    (coverA : 1 ≤ ca) (coverB : 1 ≤ cb)
    (cuts : ca - za + (cb - zb) ≤ start)
    (lossA : za ≤ 1/4) (lossB : zb ≤ 1/4)
    (charge : start ≤ d) : (1:ℝ)/2 ≤ d - 1 := by
  linarith

open Finset
variable {ι κ : Type} [Fintype ι] [Fintype κ]

/-- Index i runs over remote hits and j over positive terms of the remainder.
The matrix contains weighted joint masses. Column bounds use fresh cuts.
No sign is imposed on a general formal square. -/
theorem absorb (z : ι → ℝ) (r : κ → ℝ) (joint : ι → κ → ℝ)
    (zd zz : ι → ℝ) (gap : ℝ)
    (res : gap = (∑ j, r j) - ∑ i, z i)
    (remote : ∀ i, z i / 2 ≤ zd i)
    (test : ∀ i, zd i = (∑ j, joint i j) - zz i)
    (diag : ∀ i, 0 ≤ zz i)
    (small : ∀ j, (∑ i, joint i j) ≤ r j / 4)
    (pos : ∀ i, 0 ≤ z i) :
    (∑ i, z i) ≤ gap ∧ 0 ≤ gap := by
  have h : ∑ i, z i ≤ ∑ i, (2 * ∑ j, joint i j) := by
    apply sum_le_sum
    intro i _
    linarith [remote i, test i, diag i]
  rw [← mul_sum, sum_comm] at h
  have h' : ∑ j, 4 * (∑ i, joint i j) ≤ ∑ j, r j := by
    apply sum_le_sum
    intro j _
    linarith [small j]
  rw [← mul_sum] at h'
  have hz := sum_nonneg (s := univ) (fun i _ => pos i)
  constructor <;> linarith

/-- One compulsory vote and a nonnegative conditional deficit on each
other winning event. p and q are the split and centred expressions. -/
theorem moments (n g p q : ℝ) (extra : ι → ℝ)
    (hx : ∀ i, 0 ≤ extra i)
    (expand : p = (n-1)*g - 2*(∑ i, extra i))
    (split : p = q + g) (old : p ≤ 3*q) (hg : 0 ≤ g) :
    g / 2 ≤ q ∧ q ≤ (n-2)*g ∧ (g = 0 ↔ p = 0) ∧ (g = 0 ↔ q = 0) := by
  have h := sum_nonneg (s := univ) (fun i _ => hx i)
  have upper : p ≤ (n-1)*g := by linarith
  have vanish : g = 0 → p = 0 := by
    intro h0
    rw [h0, mul_zero] at upper
    linarith
  exact ⟨by linarith, by linarith, ⟨vanish, fun _ => by linarith⟩,
    ⟨fun h0 => by linarith [vanish h0], fun _ => by linarith⟩⟩

#print axioms arcs
#print axioms two_hits
#print axioms absorb
#print axioms moments
end MeanVote
