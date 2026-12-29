import Mathlib.Tactic

namespace LiftThree.Guard.Translation

/-- Extending the common total by full cycles does not change a projected shift. -/
theorem residue (l j t s z : ℤ) (hs : 0 < s) :
    (l + t*s + j + z) / s - (l + t*s + j) / s =
    (l + j + z) / s - (l + j) / s := by
  rw [show l + t*s + j + z = l + j + z + t*s by ring,
      show l + t*s + j = l + j + t*s by ring,
      Int.add_mul_ediv_right _ _ hs.ne', Int.add_mul_ediv_right _ _ hs.ne']
  ring

/-- Removing a common value from a signed sum is exact, including
    when the common value depends on all the other coordinates. -/
theorem cancel {ι : Type} (D : Finset ι) (h f : ι → ℝ) (base : ℝ)
    (hh : ∑ i ∈ D, h i = 0) :
    (∑ i ∈ D, h i * f i) = ∑ i ∈ D, h i * (f i - base) := by
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, hh, zero_mul, sub_zero]

/-- Control repeated translation without paying the dimension for each step.
    Use a positive linear operator on functions on the lattice. -/
theorem iterate {ι : Type} (T : (ι → ℝ) →ₗ[ℝ] (ι → ℝ))
    (pos : Monotone T) (x y e : ι → ℝ) (h : x ≤ y + T x + e) (n : ℕ) :
    T x ≤ (∑ j ∈ Finset.range n, (T^[j+1]) (y + e)) + (T^[n+1]) x := by
  induction n with
  | zero => simp
  | succ n ih =>
    have he : x ≤ (y + e) + T x := by simpa only [add_right_comm y (T x) e] using h
    have hi := pos.iterate (n+1) he
    have dist (l : ℕ) (a b : ι → ℝ) : T^[l] (a + b) = T^[l] a + T^[l] b := by
      induction l with
      | zero => rfl
      | succ m hm => simp only [Function.iterate_succ_apply', hm, map_add]
    rw [dist, ← Function.iterate_succ_apply] at hi
    rw [Finset.sum_range_succ, add_assoc]
    exact ih.trans (add_le_add le_rfl hi)

/-- Smoothed comparison at a one-layer reserve gives unsmoothed Hall inequalities. -/
theorem hall (source target centerX centerY boundary err ε : ℝ)
    (hs : source ≤ centerX) (ht : centerY + boundary ≤ target)
    (hb : 0 ≤ boundary) (hsmall : ε ≤ 1/16)
    (cross : centerX - centerY ≤ 4 * ε * boundary / (1 - ε) + err) :
    source ≤ target + err := by
  have hx : 4 * ε * boundary / (1 - ε) ≤ boundary := by
    rw [div_le_iff₀ (by linarith : 0 < 1-ε)]
    nlinarith
  linarith

#print axioms residue
#print axioms cancel
#print axioms iterate
#print axioms hall

end LiftThree.Guard.Translation
