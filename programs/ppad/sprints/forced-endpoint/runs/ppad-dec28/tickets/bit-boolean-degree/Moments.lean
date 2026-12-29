import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
open Polynomial Finset

namespace EndpointDegree

-- A real coefficient absorbs the sign and the two falling-factorial denominators.
noncomputable def falling (offset count : ℕ) : ℝ[X] :=
  ∏ i ∈ range count, (X - C ((offset + i : ℕ) : ℝ))

theorem falling_degree (offset count : ℕ) :
    (falling offset count).natDegree ≤ count := by
  refine (natDegree_prod_le (range count)
    (fun i => (X - C ((offset + i : ℕ) : ℝ)))).trans ?_
  simp only [natDegree_X_sub_C, Finset.sum_const, card_range, smul_eq_mul, mul_one, le_refl]

theorem falling_zero (count : ℕ) (pos : 0 < count) :
    eval 0 (falling 0 count) = 0 := by
  unfold falling
  rw [eval_prod]
  exact Finset.prod_eq_zero (mem_range.mpr pos) (by simp)

variable {I : Type*}

noncomputable def difference (terms : Finset I) (c : I → ℝ) (h j : I → ℕ) : ℝ[X] :=
  ∑ i ∈ terms, C (c i) * (falling 1 (h i) * falling 0 (j i))

-- The zero is formal. There is no graph with minus one extra sources.
theorem degree_and_zero (terms : Finset I) (c : I → ℝ) (h j : I → ℕ) (d : ℕ)
    (sink : ∀ i ∈ terms, 0 < j i) (budget : ∀ i ∈ terms, h i + j i ≤ d) :
    (difference terms c h j).natDegree ≤ d ∧ eval 0 (difference terms c h j) = 0 := by
  constructor
  · apply natDegree_sum_le_of_forall_le
    intro i hi
    exact (natDegree_C_mul_le _ _).trans (natDegree_mul_le.trans
      ((Nat.add_le_add (falling_degree _ _) (falling_degree _ _)).trans (budget i hi)))
  · unfold difference
    rw [eval_finset_sum]
    apply Finset.sum_eq_zero
    intro i hi
    simp [falling_zero _ (sink i hi)]

-- D is the derivative maximum of the centred polynomial, M its absolute
-- maximum. Grid proximity, the unit jump and Markov are analytic inputs.
theorem cost (N d2 B D M : ℝ) (hd : 0 ≤ d2) (hb : 0 ≤ B)
    (jump : 2 ≤ D) (grid : M ≤ 1 + 2*B + D/2)
    (markov : N*D ≤ 2*d2*M) : N ≤ 2*(1+B)*d2 := by
  have nonneg : 0 ≤ d2 * (1 + 2*B) :=
    mul_nonneg hd (by linarith)
  have scale := mul_le_mul_of_nonneg_left jump nonneg
  have bound := mul_le_mul_of_nonneg_left grid hd
  by_contra! bad
  have strict := mul_lt_mul_of_pos_right bad (show 0 < D by linarith)
  linarith

-- r and s count red sinks and red non-origin sources, respectively.
-- Complementing both counts replaces the value by one minus itself.
def value (f g r s : ℝ) : ℝ := (g + f)*r + (g - f)*s

theorem complement (f g k r s : ℝ) (unit : f + (2*k-1)*g = 1) :
    value f g (k-r) (k-1-s) = 1 - value f g r s := by
  unfold value
  linarith

theorem interval (f g k r s : ℝ) (unit : f + (2*k-1)*g = 1)
    (hf : 0 ≤ f) (hg : 0 ≤ g) (hr : 0 ≤ r) (hs : 0 ≤ s)
    (hR : r ≤ k) (hS : s ≤ k-1) :
    -(k-1)*f ≤ value f g r s ∧ value f g r s ≤ 1 + (k-1)*f := by
  have lower (u v : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (hv' : v ≤ k-1) :
      -(k-1)*f ≤ value f g u v := by
    unfold value
    linarith [mul_nonneg (add_nonneg hg hf) hu, mul_nonneg hg hv,
      mul_le_mul_of_nonneg_left hv' hf]
  have upper := lower (k-r) (k-1-s) (by linarith) (by linarith) (by linarith)
  rw [complement _ _ _ _ _ unit] at upper
  exact ⟨lower r s hr hs hS, by linarith⟩

theorem box (f g k r s : ℝ) (unit : f + (2*k-1)*g = 1)
    (hk : 1 ≤ k) (hf : 0 ≤ f) (small : 2*k*f ≤ 1)
    (hr : 0 ≤ r) (hs : 0 ≤ s) (hR : r ≤ k) (hS : s ≤ k-1) :
    0 ≤ value f g r s ∧ value f g r s ≤ 1 := by
  have order : f ≤ g := by
    by_contra! bad
    linarith [mul_lt_mul_of_pos_left bad (show 0 < 2*k-1 by linarith)]
  have nn (u v : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) : 0 ≤ value f g u v :=
    add_nonneg (mul_nonneg (by linarith) hu) (mul_nonneg (by linarith) hv)
  have upper := nn (k-r) (k-1-s) (by linarith) (by linarith)
  rw [complement _ _ _ _ _ unit] at upper
  exact ⟨nn _ _ hr hs, by linarith⟩

#print axioms falling_degree
#print axioms falling_zero
#print axioms degree_and_zero
#print axioms cost
#print axioms complement
#print axioms interval
#print axioms box
end EndpointDegree
