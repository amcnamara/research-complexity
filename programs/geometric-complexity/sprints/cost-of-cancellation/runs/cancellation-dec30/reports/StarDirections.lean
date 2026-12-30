import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace StarDirections

/-- Telescoping the rank losses after adding one fixed subspace.
The integer-valued sequences are the two cumulative ranks. -/
theorem loss (f g : ℕ → ℤ) (m : ℕ) :
    (∑ i ∈ Finset.range m, ((f (i+1) - f i) - (g (i+1) - g i))) =
    (f m - g m) - (f 0 - g 0) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, ih]
    ring

/-- At most t of 2t stars can lose more than 2t ranks apiece. -/
theorem survivors (t bad remaining : ℕ) (total : bad + remaining = 2*t)
    (h : bad * (2*t+1) ≤ t*(2*t-1)) : t ≤ remaining := by
  by_contra! hf
  have hb : t+1 ≤ bad := by omega
  have hi := Nat.mul_le_mul_right (2*t+1) hb
  have hlo := Nat.mul_le_mul_left t (Nat.sub_le (2*t) 1)
  nlinarith

/-- Arithmetic for a surviving star after also removing a list member. -/
theorem margin (pre post small finalRank t a ell : ℕ)
    (h : 2*t+a+ell+1 ≤ pre) (h' : pre ≤ post + 2*t)
    (ha : small ≤ a) (hs : post ≤ finalRank + small + 1) : ell ≤ finalRank := by
  omega

/-- Recover the selected bits from an equality after passing to a quotient
and conditioning on all other bits. -/
theorem uniqueBits {ι α : Type} [AddGroup α] (u v : ι → ℝ) (F : (ι → ℝ) → α)
    (injective : Function.Injective F) (offset : α)
    (hu : offset + F u = 0) (hv : offset + F v = 0) : u = v :=
  injective (add_left_cancel (hu.trans hv.symm))

/-- A nonzero coefficient cannot be the last term in a relation after
annihilating all earlier stars and preserving the tested vector. -/
theorem lastStar (a residual : ℝ) (hr : residual ≠ 0)
    (h : a * residual = 0) : a = 0 := (mul_eq_zero.mp h).resolve_right hr

/-- On a fixed-bit face the cross moment repeats the single difference. -/
theorem repeatBit (u v x : ℝ) : u*x - v*x = (u-v)*x := by ring

/-- Compare a new local split with the midpoint. The two downstream errors
are charged with the NEW weights, the local gap with the OLD inputs. -/
theorem split (a b a' b' p : ℝ) :
    p*a' + (1-p)*b' - (a+b)/2 =
    (p-1/2)*(a-b) + p*(a'-a) + (1-p)*(b'-b) := by ring

/-- Changing only one positive-load half split gives its comparison line. -/
theorem change (q a b base : ℝ) :
    (base+q*a) - (base+q*(a+b)/2) = q/2*(a-b) := by ring

/-- For an incorrect crossing sign the hinge value strictly increases. -/
theorem wrongSign (w z : ℝ) (h : z < 0) :
    w-z + max 0 z > w := by
  rw [max_eq_left h.le]
  linarith

#print axioms loss
#print axioms survivors
#print axioms margin
#print axioms uniqueBits
#print axioms lastStar
#print axioms repeatBit
#print axioms split
#print axioms change
#print axioms wrongSign
end StarDirections
