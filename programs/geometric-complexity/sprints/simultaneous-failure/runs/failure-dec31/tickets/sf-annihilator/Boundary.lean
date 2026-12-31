import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Scalar checks in the ordered comparison test. The indexed cancellation
    identity, the geometry of the sampled columns and the count are by hand. -/

namespace OrderedComparison

def cell (x z a e : ℝ) : ℝ := 1 - a*x + e*(x-a)*z

theorem cell_nonneg {x z a e : ℝ} (hx : x = -1 ∨ x = 1) (hz : z = -1 ∨ z = 1)
    (ha : a = -1 ∨ a = 1) (he : e = -1 ∨ e = 1) : 0 ≤ cell x z a e := by
  rcases hx with rfl|rfl <;> rcases hz with rfl|rfl <;>
    rcases ha with rfl|rfl <;> rcases he with rfl|rfl <;> norm_num [cell]

/-- Split the normalized loss of one label. A and B are the earlier and
    later scales. d indicates whether this label carries the added word. -/
theorem split (A B x z a b c e d : ℝ) (hB : B ≠ 0) :
    A * (1 - a*b) + e * (b-a) * B * c + d * cell x z a e =
    d * cell x z b e + (A/2*(1-a*b) + d*(b-a)*x) +
      (A/2*(1-a*b) + e*B*((b-a)*(c + d*z/B))) := by
  have h : B * (d*z/B) = d*z := mul_div_cancel₀ _ hB
  unfold cell
  linear_combination -e * (b-a) * h

theorem correction {A a b x d : ℝ} (large : 2 < A)
    (ha : a = -1 ∨ a = 1) (hb : b = -1 ∨ b = 1)
    (hx : x = -1 ∨ x = 1) (hd : d = 0 ∨ d = 1) :
    0 ≤ A/2*(1-a*b) + d*(b-a)*x ∧
      (A/2*(1-a*b) + d*(b-a)*x = 0 ↔ b = a) := by
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl <;>
    rcases hx with rfl|rfl <;> rcases hd with rfl|rfl <;>
    norm_num <;> constructor <;> linarith

/-- One summand of the payment by the two nonnegative parts. -/
theorem parts (A eta c r p n : ℝ) (h : |c| < A * eta) (hr : r = p-n) :
    0 < A * eta + c ∧ 0 < A * eta - c ∧
    (A * eta + c)*p + (A * eta - c)*n =
      A * eta * (p+n) + c*r := by
  obtain ⟨low, high⟩ := abs_lt.mp h
  refine ⟨by linarith, by linarith, ?_⟩
  rw [hr]
  ring

/-- Cost of the reversed centered boundary per label, before normalization. -/
theorem reverse (A B a b c : ℝ) (hb : b*b = 1) :
    -B*a*c + B*b*c - A*a*b + A = (1-a*b)*(A+B*b*c) := by
  linear_combination a*B*c*hb

theorem flip {x z a e : ℝ} (he : e*e = 1) :
    cell z x a e = cell x z (e*a) e := by
  unfold cell
  linear_combination a*z*he

theorem tilt (A B a b c r : ℝ) (ha : a*a = 1) (hr : A*r = B) :
    -A*a*b + B*(b-a)*c + (1-r)*A*a*b + B = B*(b-a)*(c-a) := by
  linear_combination -B*ha - a*b*hr

theorem tilt_target (a x z r : ℝ) (hr : r < 1)
    (ha : a = -1 ∨ a = 1) (hx : x = -1 ∨ x = 1) (hz : z = -1 ∨ z = 1) :
    cell x z a 1 + (1-r)*(1+a*x) = 0 ↔ x = -a ∧ z = a := by
  rcases ha with rfl|rfl <;> rcases hx with rfl|rfl <;>
    rcases hz with rfl|rfl <;> norm_num [cell] <;> linarith

#print axioms flip
#print axioms tilt
#print axioms tilt_target
#print axioms cell_nonneg
#print axioms split
#print axioms correction
#print axioms parts
#print axioms reverse

end OrderedComparison
