import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AdaptiveReferences

/-- The two strict deficit alternatives in (5), before trusting any lookup. -/
theorem discrete (d scale H P U : ℝ) (hscale : 0 < scale) (hH : 0 < H)
    (h : 0 < max (scale*H - d) (min (d - 2*(scale*H)) (P-U))) :
    (d < scale*H ∧ min H (max 0 (2*H - d/scale)) = H) ∨
    (2*(scale*H) < d ∧ U < P ∧ min H (max 0 (2*H - d/scale)) = 0) := by
  rcases lt_max_iff.mp h with a | a
  · have t : d/scale < H := (div_lt_iff₀ hscale).mpr (by linarith)
    exact Or.inl ⟨by linarith, min_eq_left (le_max_of_le_right (by linarith))⟩
  · obtain ⟨s,t⟩ := lt_min_iff.mp a
    have k : 2*H < d/scale := (lt_div_iff₀ hscale).mpr (by linarith)
    right
    refine ⟨by linarith, by linarith, ?_⟩
    rw [max_eq_left (by linarith), min_eq_right hH.le]

/-- Under the certificate the old computation has strictly negative final gap. -/
theorem guarded (f g P : ℝ) (h : g ≤ f) (h' : 0 < P → f = g) :
    g + max 0 (f-g-max 0 P) = f ∧ (0 < P → f-g-max 0 P < 0) := by
  rcases lt_or_ge 0 P with a | a
  · rw [h' a, max_eq_right a.le, max_eq_left (by linarith)]
    constructor <;> intros <;> linarith
  · rw [max_eq_left a, max_eq_right (by linarith)]
    constructor <;> intros <;> linarith

noncomputable def residual (y A : ℝ) : ℝ :=
  y - 16 * max 0 (y-3*A/8) + 15 * max 0 (y-2*A/5)
    - 5/3 * max 0 (y-4*A/5) + 8/3 * max 0 (y-7*A/8)

/-- Off the valid words, even an ambiguous digit resets all lower residuals. -/
theorem reset (y A : ℝ) (h : 0 < A) (l : 2*A/5 ≤ y) (r : y ≤ 4*A/5) :
    residual y A = 0 := by
  unfold residual
  rw [max_eq_right (by linarith), max_eq_right (by linarith),
      max_eq_left (by linarith), max_eq_left (by linarith)]
  ring

theorem low (y H A : ℝ) (h : 0 < H) (k : H ≤ A) (t : y ≤ A/3 + H/64) :
    y < 3*A/8 ∧ residual y A = y := by
  refine ⟨by linarith, ?_⟩
  unfold residual
  rw [max_eq_left (by linarith), max_eq_left (by linarith),
      max_eq_left (by linarith), max_eq_left (by linarith)]
  ring

theorem high (y H A : ℝ) (h : 0 < H) (k : H ≤ A) (t : A - H/64 ≤ y) :
    7*A/8 < y ∧ residual y A = y - A := by
  refine ⟨by linarith, ?_⟩
  unfold residual
  rw [max_eq_right (by linarith), max_eq_right (by linarith),
      max_eq_right (by linarith), max_eq_right (by linarith)]
  ring

/-- Strict mask bits on either discrete value, even for negative prices. -/
theorem mask (x U : ℝ) (h : 0 < U) (l : -2*U ≤ x) (r : x ≤ 2*U) :
    x-4*U < 0 ∧ 0 < x+4*U ∧
    max 0 (x-4*U) - max 0 (-4*U) = 0 ∧
    max 0 (x+4*U) - max 0 (4*U) = x := by
  rw [max_eq_left (by linarith), max_eq_left (by linarith),
      max_eq_right (by linarith), max_eq_right (by linarith)]
  exact ⟨by linarith, by linarith, by ring, by ring⟩

/-- Net control adjoint and the two switched columns from a loaded read.
The slot u is common at the probe. Baseline slots t and s need not coincide. -/
theorem payment (l u t s : ℝ) :
    u*l + u*(-l) = 0 ∧
    (u-t)*l = l*u - t*l ∧ (u-s)*(-l) = -(l*u) + s*l := by
  exact ⟨by ring, by ring, by ring⟩

def correct (z g D : ℝ) : ℝ := z + D + max 0 (z-g-D) - max 0 (z-g+D)

theorem exactValue (z g D : ℝ) (h : 0 ≤ D) (h' : 0 < D → z = g) :
    correct z g D = z := by
  unfold correct
  rcases h.eq_or_lt with a | a
  · rw [← a, sub_zero, add_zero, add_zero]
    ring
  · rw [h' a, max_eq_left (by linarith), max_eq_right (by linarith)]
    ring

/-- Transposed derivative of (16) with arbitrary incoming signed load. -/
def reverseLoad (l u v : ℝ) : ℝ × ℝ × ℝ :=
  (l + u*l + v*(-l), -(u*l + v*(-l)), l - u*l + v*(-l))

theorem active (l : ℝ) : reverseLoad l 0 1 = (0,l,0) := by
  unfold reverseLoad
  simp

theorem inactive (l u : ℝ) : reverseLoad l u u = (l,0,l-2*u*l) := by
  unfold reverseLoad
  congr 1
  · ring
  · congr 1 <;> ring

/-- In (17) a shift of size one step or larger strictly separates two
competitors within half a step, even at equality of the old scores.
Here a,b are the scaled code shifts at the actual step. -/
theorem splitPair (x y a b t : ℝ) (ht : 0 < t) (h : t ≤ b-a)
    (h₁ : x-y < t/2) (h₂ : y-x < t/2) :
    x+a < y+b ∧ y-b < x-a := by
  exact ⟨by linarith, by linarith⟩

/-- For a certified list, every outside tuple is bounded above by the
shifted call. A positive slack excludes each one. -/
theorem excludes (score shift call g : ℝ) (h : 0 ≤ shift)
    (test : score + shift ≤ call) (pass : 0 < g-call) : score < g := by
  linarith

#print axioms discrete
#print axioms guarded
#print axioms reset
#print axioms low
#print axioms high
#print axioms mask
#print axioms payment
#print axioms exactValue
#print axioms active
#print axioms inactive
#print axioms splitPair
#print axioms excludes

end AdaptiveReferences
