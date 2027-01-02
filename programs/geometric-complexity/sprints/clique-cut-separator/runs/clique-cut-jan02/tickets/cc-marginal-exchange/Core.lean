import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace CoreExchange

def Bit (x : ℝ) : Prop := x = 0 ∨ x = 1

/-- b is the proposed new bit at the exceptional site, x and y are the
    original exceptional and reserve bits. -/
theorem reserve (b x y : ℝ) (hb : Bit b) (hx : Bit x) (hy : Bit y) :
    0 ≤ (b-y)*(b-x) ∧ ((b-y)*(b-x) = 0 → Bit (y+x-b)) := by
  unfold Bit at *
  rcases hb with h | h <;> rcases hx with g | g <;> rcases hy with k | k <;>
    rw [h,g,k] <;> norm_num

theorem all_reserves {ι : Type*} (s : Finset ι) (w b x y : ι → ℝ)
    (hw : ∀ i ∈ s, 0 < w i)
    (hb : ∀ i ∈ s, Bit (b i)) (hx : ∀ i ∈ s, Bit (x i)) (hy : ∀ i ∈ s, Bit (y i))
    (hz : ∑ i ∈ s, w i * ((b i-y i)*(b i-x i)) = 0) :
    ∀ i ∈ s, Bit (y i+x i-b i) := by
  have hn : ∀ i ∈ s, 0 ≤ w i * ((b i-y i)*(b i-x i)) := by
    intro i hi
    exact mul_nonneg (hw i hi).le (reserve _ _ _ (hb i hi) (hx i hi) (hy i hi)).1
  intro i hi
  have h := (Finset.sum_eq_zero_iff_of_nonneg hn).mp hz i hi
  exact (reserve _ _ _ (hb i hi) (hx i hi) (hy i hi)).2
    ((mul_eq_zero.mp h).resolve_left (hw i hi).ne')

/-- Entrywise update of M by I + (e_j - e_i) vᵀ when Mv = d e_i, v_i = 1. -/
theorem relocate (m d i j u v : ℝ) :
    m + (j-i)*(d*u) + (v-u)*(d*i) + (j-i)*(v-u)*d =
    m + d*(j*v - i*u) := by ring

/-- A family of vectors with common spanning subfamily and bounded supports
    has bounded union. Allows the zero-dimensional case. -/
theorem sparse_union {ι κ : Type*} [DecidableEq κ] (a : Finset ι)
    (supports : ι → Finset κ) (p : ℕ) (hs : ∀ i ∈ a, (supports i).card ≤ p) :
    (a.biUnion supports).card ≤ a.card * p := by
  calc
    _ ≤ ∑ i ∈ a, (supports i).card := Finset.card_biUnion_le
    _ ≤ ∑ _i ∈ a, p := Finset.sum_le_sum hs
    _ = a.card * p := by simp

#print axioms reserve
#print axioms all_reserves
#print axioms relocate
#print axioms sparse_union

end CoreExchange
