import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SeparateRetention

/-- A mask pays a conditional divergence only for sites it conceals.
    Average first at each concealed site and then sum over all sites. -/
theorem refresh {ι κ : Type} [Fintype ι] [Fintype κ]
    (μ : κ → ℝ) (m : κ → ι → ℝ) (cost : κ → ι → ℝ)
    (leak : ι → ℝ) (δ d : ℝ)
    (nonneg : ∀ w, 0 ≤ μ w) (total : ∑ w, μ w = 1)
    (hidden : ∀ i, ∑ w, μ w * m w i = δ)
    (simulate : ∀ i, (∑ w, μ w * m w i * leak i) ≤
      ∑ w, μ w * (m w i * cost w i))
    (block : ∀ w, ∑ i, m w i * cost w i ≤ d) :
    δ * ∑ i, leak i ≤ d := by
  calc
    _ = ∑ i, ∑ w, μ w * m w i * leak i := by
      simp_rw [← Finset.sum_mul, hidden, Finset.mul_sum]
    _ ≤ ∑ i, ∑ w, μ w * (m w i * cost w i) := Finset.sum_le_sum fun i _ => simulate i
    _ = ∑ w, μ w * ∑ i, m w i * cost w i := by
      rw [Finset.sum_comm]
      simp_rw [Finset.mul_sum]
    _ ≤ ∑ w, μ w * d := Finset.sum_le_sum fun w _ =>
      mul_le_mul_of_nonneg_left (block w) (nonneg w)
    _ = d := by rw [← Finset.sum_mul, total, one_mul]

/-- No joint success event is used. Each summand comes with its own
    success-conditioned lower bound, and loses at most one flag bit. -/
theorem layers (l : ℕ) (charge selected : ℕ → ℝ) (β total : ℝ)
    (budget : ∑ i ∈ Finset.range l, charge i ≤ total)
    (retained : ∀ i < l, β * selected i ≤ charge i + 1) :
    β * ∑ i ∈ Finset.range l, selected i ≤ total + l := by
  rw [Finset.mul_sum]
  calc
    _ ≤ ∑ i ∈ Finset.range l, (charge i + 1) :=
      Finset.sum_le_sum fun i hi => retained i (Finset.mem_range.mp hi)
    _ ≤ _ := by simpa [Finset.sum_add_distrib] using
      add_le_add_left budget (↑l : ℝ)

theorem release (short long q a g f m N t : ℝ) (hm : 0 < m) (hg : 0 < g)
    (hs : m * (a + g * q) / 2 ≤ short)
    (hl : N * t * (1 - a) / 2 ≤ long) (cap : short + long ≤ f) :
    q ≤ (2 * f - m*a - N*t*(1-a)) / (m*g) := by
  apply (le_div_iff₀ (mul_pos hm hg)).mpr
  linarith

theorem separation (β cost : ℝ) (hb : 0 < β) (low : 961 / 1000 < cost) :
    β * (955 / 1000) < β * cost := by
  exact mul_lt_mul_of_pos_left (by linarith) hb

#print axioms refresh
#print axioms layers
#print axioms release
#print axioms separation
end SeparateRetention
