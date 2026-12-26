import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith

/-! Finite charging inequalities for full classes with different active masks. -/

open Finset

namespace ScaleBands

variable {I E R : Type} [Field R] [LinearOrder R] [IsStrictOrderedRing R]

/-- A certificate can be a starting vertex and a physical walk, or a host edge.
Bound how many classes each certificate can serve in the specified family. -/
theorem capacity (F : Finset I) (pool : Finset E) (use : I → Finset E)
    [DecidableEq E] (q : I → R) (rate limit : R)
    (enough : ∀ i ∈ F, rate * q i ≤ #(use i))
    (inside : ∀ i ∈ F, use i ⊆ pool)
    (overlap : ∀ e ∈ pool, (↑(#(F.filter fun i => e ∈ use i)) : R) ≤ limit) :
    rate * ∑ i ∈ F, q i ≤ #pool * limit := by
  rw [mul_sum]
  calc
    _ ≤ ∑ i ∈ F, ∑ e ∈ pool, if e ∈ use i then (1 : R) else 0 := by
      apply sum_le_sum
      intro i hi
      rw [← sum_filter, show pool.filter (fun e => e ∈ use i) = use i by
        ext e
        exact ⟨fun h => (mem_filter.mp h).2, fun h => mem_filter.mpr ⟨inside i hi h, h⟩⟩]
      simpa using enough i hi
    _ ≤ ∑ _e ∈ pool, limit := by
      rw [sum_comm]
      apply sum_le_sum
      intro e he
      rw [← sum_filter]
      simpa using overlap e he
    _ = _ := by simp

/-- For positive active count a, enough coordinate incidences force many edges
of weight at least the threshold t. The price Q is in units of edges. -/
theorem heavy (edges : Finset E) (w : E → R) (a t Q : R)
    (positive : 0 < a) (cap : ∀ e ∈ edges, w e ≤ a)
    (ht : 0 ≤ t) (budget : #edges * t ≤ a * Q)
    (incidence : 2 * a * Q ≤ ∑ e ∈ edges, w e) :
    Q ≤ (#(edges.filter fun e => t ≤ w e) : R) := by
  have h : ∑ e ∈ edges, w e ≤ #edges * t + #(edges.filter fun e => t ≤ w e) * a := by
    calc
      _ ≤ ∑ e ∈ edges, (t + if t ≤ w e then a else 0) := by
        apply sum_le_sum
        intro e he
        split
        · exact le_add_of_nonneg_of_le ht (cap e he)
        · linarith
      _ = _ := by rw [sum_add_distrib, ← sum_filter]; simp
  apply le_of_mul_le_mul_right _ positive
  linarith

/-- Summing the mean-density inequalities over separated windows.
Large masks are billed to disjoint edge bands, the other terms are summable. -/
theorem windows [DecidableEq E] (W : Finset I) (pool : Finset E) (band : I → Finset E)
    (small : I → R) (n ρ cost K : R) (hn : 0 < n) (hc : 0 ≤ cost)
    (inside : ∀ i ∈ W, band i ⊆ pool)
    (once : ∀ e ∈ pool, #(W.filter fun i => e ∈ band i) ≤ 1)
    (err : ∑ i ∈ W, small i ≤ K * n)
    (window : ∀ i ∈ W, ρ * n ≤ small i + cost * #(band i)) :
    #W * ρ ≤ K + cost * #pool / n := by
  have total := capacity W pool band (fun i => (#(band i) : R)) 1 1
    (by simp) inside (by intro e he; exact_mod_cast once e he)
  rw [one_mul, mul_one] at total
  have key := sum_le_sum window
  rw [sum_const, nsmul_eq_mul, sum_add_distrib, ← mul_sum] at key
  apply le_of_mul_le_mul_right _ hn
  rw [add_mul, div_mul_cancel₀ _ hn.ne']
  linarith [mul_le_mul_of_nonneg_left total hc]

#print axioms capacity
#print axioms heavy
#print axioms windows

end ScaleBands
