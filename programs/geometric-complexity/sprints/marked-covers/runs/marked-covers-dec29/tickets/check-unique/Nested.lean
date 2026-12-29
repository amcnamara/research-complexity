import Mathlib.Algebra.Group.Commute.Basic

/- Algebra at a variable cut of the ordinary knot braid.
   The legal local choices and the physical multipliers are inputs. -/
namespace Nested

variable {G : Type*} [Group G]

theorem smallOrder (d l : G) (period : l ^ 30 = 1) (filled : d * l ^ 15 = 1) :
    d ^ 2 = 1 := by
  have hd : d = (l ^ 15)⁻¹ := eq_inv_of_mul_eq_one_left filled
  rw [hd, inv_pow, ← pow_mul, show 15 * 2 = 30 by rfl, period, inv_one]

-- The second through path acquires its incoming label once, with writhe +1.
theorem splice (d p q y : G) (w : ℕ) (hin : y = p⁻¹ * d * p) :
    (d ^ (w + 1))⁻¹ * (p * y * q) = (d ^ w)⁻¹ * (p * q) := by
  rw [hin, ← mul_assoc p (p⁻¹ * d), mul_inv_cancel_left, mul_assoc d p,
    pow_succ', mul_inv_rev, mul_assoc, inv_mul_cancel_left]

def legal (y z : G) (h : G) : List G → Prop
  | [] => True
  | a :: t => (a = h⁻¹ * y * h ∨ a = h⁻¹ * z * h) ∧ legal y z (h * a) t

private theorem fixed {a h : G} (c : Commute h a) : h⁻¹ * a * h = a := by
  rw [mul_assoc, ← c.eq, inv_mul_cancel_left]

theorem original (y z : G) (c : Commute y z) (h : G)
    (hy : Commute h y) (hz : Commute h z) (t : List G) :
    legal y z h t ↔ ∀ a ∈ t, a = y ∨ a = z := by
  induction t generalizing h with
  | nil => simp [legal]
  | cons a t ih =>
    rw [legal, fixed hy, fixed hz, List.forall_mem_cons]
    apply and_congr_right
    intro ha
    rcases ha with rfl | rfl
    · exact ih _ (hy.mul_left (Commute.refl _)) (hz.mul_left c)
    · exact ih _ (hy.mul_left c.symm) (hz.mul_left (Commute.refl _))

theorem fromTop (y z : G) (c : Commute y z) (t : List G) :
    legal y z 1 t ↔ ∀ a ∈ t, a = y ∨ a = z :=
  original y z c 1 (Commute.one_left _) (Commute.one_left _) t

#print axioms smallOrder
#print axioms splice
#print axioms fromTop

end Nested
