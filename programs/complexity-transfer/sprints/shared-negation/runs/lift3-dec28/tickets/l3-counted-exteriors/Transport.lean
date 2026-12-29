import Mathlib.Tactic

namespace LiftThree.Guard.Transport

/-- Inequalities on the first and last allowed count imply comparison
    even with different, arbitrary behavior inside the band. -/
theorem clip (x y i w : ℝ) (a b : Prop) (low : a → i ≤ x)
    (high : i + w ≤ y → b) (gap : x + w ≤ y) : a → b :=
  fun ha => high ((add_le_add_right (low ha) w).trans gap)

/-- Keep the increment density after one common quantile step. -/
theorem quantile (n e r θ : ℝ) (hn : n ≠ 0) (hr : n-r ≠ 0) :
    (e - (e*r/n + θ)) / (n-r) = e/n - θ/(n-r) := by
  field_simp
  ring

/-- A reserve on the far side of the smoothing cut pays both tails.
    The hypotheses are pointwise on the starting states of the kernel.
    v and w stand for the weighted memberships of B and its allowed image. -/
theorem reserve {ι : Type} (D : Finset ι)
    (v w p q leak gain mass : ι → ℝ) (err tail : ℝ)
    (start : ∀ x ∈ D, v x ≤ p x + leak x)
    (stop : ∀ x ∈ D, q x ≤ w x - mass x / 2 + gain x)
    (same : ∑ x ∈ D, p x ≤ ∑ x ∈ D, q x + err)
    (charge : ∑ x ∈ D, (leak x + gain x) ≤ ∑ x ∈ D, mass x / 2 + tail) :
    ∑ x ∈ D, v x ≤ ∑ x ∈ D, w x + err + tail := by
  have hs := Finset.sum_le_sum start
  have he := Finset.sum_le_sum stop
  rw [Finset.sum_add_distrib] at hs charge
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib] at he
  linarith

/-- Assign each exceptional starting point to one representative.
    Repetitions are charged before summing over the boundary. -/
theorem aggregate {ι κ : Type} [DecidableEq κ] (D : Finset ι) (W : Finset κ)
    (f : ι → κ) (pay : ι → ℝ) (mass : κ → ℝ)
    (rep : ∀ x ∈ D, f x ∈ W)
    (one : ∀ y ∈ W, ∑ x ∈ D with f x = y, pay x ≤ mass y / 2) :
    ∑ x ∈ D, pay x ≤ ∑ y ∈ W, mass y / 2 := by
  have h := Finset.sum_le_sum one
  simpa only [Finset.sum_fiberwise_of_maps_to rep] using h

/-- At an adaptive split every continuing pattern has the same new
    exposure. This pays for an arbitrary collection of later splits. -/
theorem exposure {ι : Type} (D : Finset ι) (p v : ι → ℝ) (rate cap : ℝ)
    (hp : ∀ x ∈ D, 0 ≤ p x) (hv : ∀ x ∈ D, v x ≤ cap)
    (hc : 0 ≤ cap) (toll : ∑ x ∈ D, p x ≤ rate) :
    ∑ x ∈ D, p x * v x ≤ rate * cap := by
  calc
    _ ≤ ∑ x ∈ D, p x * cap :=
        Finset.sum_le_sum fun x hx => mul_le_mul_of_nonneg_left (hv x hx) (hp x hx)
    _ ≤ _ := by
        rw [← Finset.sum_mul]
        exact mul_le_mul_of_nonneg_right toll hc

#print axioms clip
#print axioms quantile
#print axioms reserve
#print axioms aggregate
#print axioms exposure

end LiftThree.Guard.Transport
