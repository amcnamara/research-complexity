import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ForcedContacts

theorem binaryLoss (u v : ℝ) (hu : u = 0 ∨ u = 1)
    (l : 0 ≤ v) (r : v ≤ 1) :
    u - (2*u-1)*v = |u-v| := by
  rcases hu with rfl|rfl
  · rw [abs_of_nonpos (by linarith : 0 - v ≤ 0)]
    ring
  · rw [abs_of_nonneg (by linarith : 0 ≤ 1 - v)]
    ring

theorem unique (L M e f g : ℝ) (lt : L < M) (pos : 0 < e)
    (lip : f - g ≤ L*e) : f < M*e + g := by
  linarith only [mul_lt_mul_of_pos_right lt pos, lip]

theorem affineBox (q : ℝ) (t : ℝ) (ht : t = 0 ∨ t = 1) :
    max 0 (q*t) + max 0 (q*(t-1)) =
      t * max 0 q + (1-t)*max 0 (-q) := by
  rcases ht with rfl|rfl <;> simp

theorem split (t w x : ℝ) : (1-t)*w+t*(w-x) = w-t*x := by ring

theorem determined (left right t : ℝ) (h : left + right = 1)
    (e : right = t) : left = 1-t := by linarith

theorem contact (a u v x y : ℝ) (h : (1-a)*u+a*(u-x) = 0)
    (g : (1-a)*v+a*(v-y) = 0) : v-u = a*(y-x) := by
  linarith only [h,g]

theorem payment (a t u v x y : ℝ) (e : v-u = a*(y-x)) :
    (1-t)*(v-u)+t*((v-y)-(u-x)) = (a-t)*(y-x) := by
  linarith only [e]

theorem unit (delta : ℝ) (h : 0 < delta) :
    ((1:ℝ)-0)*delta/delta = 1 := by simp [h.ne']

#print axioms binaryLoss
#print axioms unique
#print axioms affineBox
#print axioms split
#print axioms determined
#print axioms contact
#print axioms payment
#print axioms unit
end ForcedContacts
