import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/- Two opposite splices of a single input flip. The second coordinate
   of the tested pair is fixed to zero, then to one. -/
namespace SparseOrder

theorem near {a b l r M γ : ℝ} (ha : M - γ ≤ a) (hb : M - γ ≤ b)
    (hl : l ≤ M) (hr : r ≤ M) (hs : l + r = a + b) :
    M - 2*γ ≤ l ∧ M - 2*γ ≤ r := by
  constructor <;> linarith

/-- Two scalar upper bounds, with the same primary price and common
    singleton. The singleton shift does not depend on the other label. -/
theorem adjust {s h v x ε : ℝ} (minus : h - v ≤ s + ε)
    (plus : h + v - x ≤ s + ε) :
    -ε ≤ v - (h - s) ∧ v - (h - s) ≤ (x - 2*(h - s)) + ε := by
  constructor <;> linarith

/-- a is the left contribution to a singleton flip. The left contribution
    to the pair flip is u at zero and u+c at one. The other splice carries
    the complementary singleton and pair values. -/
structure Tests (ε a c : ℝ) : Prop where
  realizable : ∃ u : ℝ, -ε ≤ u ∧ -ε ≤ -u ∧
    u + c ≤ a + ε ∧ 1 - (u + c) ≤ (1 - a) + ε

theorem balance {ε a c : ℝ} (h : Tests ε a c) :
    a - 2*ε ≤ c ∧ c ≤ a + 2*ε := by
  obtain ⟨u, lo, hi, left, right⟩ := h.realizable
  constructor <;> linarith

theorem noSplit {ε a : ℝ} (small : 4*ε < 1)
    (left : Tests ε a 1) (right : Tests ε a 0) : False := by
  linarith [(balance left).2, (balance right).1]

theorem boundary : Tests (1/4) (1/2) 1 ∧ Tests (1/4) (1/2) 0 := by
  constructor
  · exact ⟨⟨-1/4, by linarith, by linarith, by linarith, by linarith⟩⟩
  · exact ⟨⟨1/4, by linarith, by linarith, by linarith, by linarith⟩⟩


/-- Fix a label. Each incident slab has a reader. Leaving any chosen
    incident slab out makes its reader external to the union. -/
theorem slabLimit {ι : Type} (S : Finset ι) (a : ι → ℝ) (ε : ℝ)
    (inside : ∀ j ∈ S, Tests ε (a j) 1)
    (outside : ∀ j ∈ S, Tests ε ((∑ k ∈ S, a k) - a j) 0) :
    (S.card : ℝ) * (1 - 2*ε) ≤ 1 := by
  classical
  by_cases h : S.Nonempty
  · obtain ⟨i, hi⟩ := h
    have others : ∑ _j ∈ S.erase i, (1 - 2*ε) ≤ ∑ j ∈ S.erase i, a j := by
      apply Finset.sum_le_sum
      intro j hj
      linarith [(balance (inside j (Finset.mem_of_mem_erase hj))).2]
    rw [Finset.sum_const, nsmul_eq_mul,
        Finset.sum_erase_eq_sub hi] at others
    have size : ((S.erase i).card : ℝ) + 1 = S.card := by
      exact_mod_cast Finset.card_erase_add_one hi
    rw [← size, add_mul, one_mul]
    linarith [(balance (outside i hi)).1]
  · simp [Finset.not_nonempty_iff_eq_empty.mp h]

#print axioms slabLimit
#print axioms adjust
#print axioms near
#print axioms balance
#print axioms noSplit
#print axioms boundary
end SparseOrder
