import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic.Linarith

namespace DenseCover.Fiber

theorem small_cut (v i d a : ℝ) (hv : 0 < v) (hi : i ≤ 0.35*v)
    (hd : 0.96*v ≤ d) (ha : 0.99*0.96*v ≤ a) (hb : a ≤ 1.01*1.04*v) :
    2.01*i < a ∧ a < 1.99*(d-i) := by
  constructor <;> linarith

theorem cap (q count t : ℝ) (hq : 0 ≤ q) (hq' : q ≤ 2.01)
    (hc : 0 ≤ count) (ht : count ≤ t) :
    q*count ≤ min q (count/8) * max 17 t := by
  have h : (17:ℝ) ≤ max 17 t := le_max_left ..
  have e : t ≤ max 17 t := le_max_right ..
  rcases le_total q (count/8) with ha|ha
  · rw [min_eq_left ha]
    exact mul_le_mul_of_nonneg_left (ht.trans e) hq
  · rw [min_eq_right ha]
    nlinarith [mul_le_mul_of_nonneg_right
      (show 8*q ≤ max 17 t by linarith) hc]

theorem supply {ι : Type} [Fintype ι] (q cnt : ι → ℝ) (s t : ℝ)
    (hs : 100 ≤ s) (ht : 0 < t) (hsmall : t ≤ s/2)
    (h₁ : ∀ i, 0 ≤ q i) (h₂ : ∀ i, q i ≤ 2.01)
    (h₃ : ∀ i, 0 ≤ cnt i) (h₄ : ∀ i, cnt i ≤ t)
    (h : t*(s*(0.99*0.96-2.01/10)) ≤ ∑ i, q i * cnt i) :
    1.01*t < ∑ i, min (q i) (cnt i/8) := by
  have le : max 17 t ≤ s/2 := max_le (by linarith) hsmall
  have prod := Finset.sum_le_sum (s := Finset.univ) (fun i _ =>
    cap (q i) (cnt i) t (h₁ i) (h₂ i) (h₃ i) (h₄ i))
  rw [← Finset.sum_mul] at prod
  have pos : 0 ≤ max 17 t := (by linarith : (0:ℝ) ≤ 17).trans (le_max_left ..)
  apply lt_of_mul_lt_mul_right _ pos
  calc
    _ ≤ 1.01*t*(s/2) := mul_le_mul_of_nonneg_left le (by linarith)
    _ < t*(s*(0.99*0.96-2.01/10)) := by nlinarith
    _ ≤ _ := h.trans prod

theorem large (s t q count : ℝ) (hs : 100 ≤ s) (ht : s/2 < t)
    (hq : q ≤ 2.01) (hn : t-s/10 ≤ count) :
    min q (count/8) = q := by
  exact min_eq_left (by linarith)

/-- A fixed signal on tight motions must be fixed on the entire fiber
    once the two given subspace hypotheses hold. -/
theorem fixed {V : Type} [AddCommGroup V] [Module ℝ V]
    (A U B : Submodule ℝ V) (sub : U ≤ B) (zero : B ⊓ A = ⊥)
    (v : V) (vb : v ∈ B) (vh : v ∈ A ⊔ U) : v ∈ U := by
  obtain ⟨a, ha, u, hu, h⟩ := Submodule.mem_sup.mp vh
  have hab : a ∈ B := by
    rw [show a = v-u by rw [← h, add_sub_cancel_right]]
    exact B.sub_mem vb (sub hu)
  have h0 : a ∈ B ⊓ A := ⟨hab, ha⟩
  rw [zero, Submodule.mem_bot] at h0
  rw [← h, h0, zero_add]
  exact hu

#print axioms small_cut
#print axioms cap
#print axioms supply
#print axioms large
#print axioms fixed

end DenseCover.Fiber
