import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic for the assigned estimate. Multiplying through by the
positive denominators keeps the cut argument in the integers. -/
namespace CheckRegular

-- h = number of base points, s = selected ports, a = eight times
-- the number of base points selected after rounding, r = changed ports,
-- b = cycle crossings, c = matching crossings.
theorem middle (h s a r b c : ℤ) (pos : 0 < h)
    (lo : 8*h ≤ 3*s) (hi : 3*s ≤ 16*h)
    (a0 : 0 ≤ a) (a8 : a ≤ 8*h)
    (dist : s - a ≤ r) (dist' : a - s ≤ r)
    (cross : r ≤ 2*b) (hc : 0 ≤ c)
    (base : a*(8*h-a) ≤ 72*h*(c+r)) : 4*h ≤ 45*(b+c) := by
  have lower : 128*h*h ≤ 9*s*(8*h-s) := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi)]
  have round : s*(8*h-s) ≤ a*(8*h-a)+8*h*r := by
    by_cases ha : a ≤ s
    · nlinarith only [mul_le_mul_of_nonneg_left dist (show 0 ≤ 8*h by omega),
        mul_nonneg (sub_nonneg.mpr ha) (show 0 ≤ s+a by omega)]
    · have hs : s ≤ a := by omega
      nlinarith only [mul_le_mul_of_nonneg_left dist' (show 0 ≤ 8*h by omega),
        mul_nonneg (sub_nonneg.mpr hs) (show 0 ≤ 16*h-s-a by omega)]
  apply le_of_mul_le_mul_left _ pos
  nlinarith only [lower, round, base, mul_le_mul_of_nonneg_left cross pos.le,
    mul_nonneg pos.le hc]

-- d is the ceiling of 4 k² / 135, so degree d-1 is excluded.
theorem ceiling (k : ℕ) (hk : 1 ≤ k) :
    let d := (4*k^2+134)/135
    0 < d ∧ 4*k^2 ≤ 135*d ∧ 45*(3*(d-1)) < 4*k^2 := by
  have one : 1 ≤ k^2 := by nlinarith
  dsimp
  omega

-- z is the integer ceiling of log₂(2s). The two floor operations only
-- need their upper endpoints and positivity.
theorem exponent (N q L k d z : ℕ)
    (hq : 3 ≤ q) (hk : 1 ≤ k)
    (hn : N < 288*(q+1)^2+6) (hf : q < (k+1)*L)
    (deg : 4*k^2 ≤ 135*d) (lift : d ≤ 256*z) :
    N < 576*4*8640*L^2*z := by
  have one : N < 576*q^2 := by
    nlinarith only [hn, hq, Nat.mul_le_mul_left q hq]
  have two : q ≤ 2*k*L := by
    exact hf.le.trans (Nat.mul_le_mul_right L (by omega))
  calc
    N < 576*q^2 := one
    _ ≤ 576*(2*k*L)^2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left two 2)
    _ = 576*L^2*(4*k^2) := by ring
    _ ≤ 576*L^2*(135*(256*z)) :=
      Nat.mul_le_mul_left _ (deg.trans (Nat.mul_le_mul_left _ lift))
    _ = 576*4*8640*L^2*z := by ring

-- Every private truth assignment satisfies the implication if it satisfies
-- the seven clauses. Equal copied bits always admit the all-one extension.
def link (u v t a b c d : Bool) : Bool :=
  (!u || v || !t) && (t || a || !b) && (a || b || !c) &&
  (b || c || !d) && (b || c || d) && (t || !a || !d) && (t || !a || d)

theorem private_bits : ∀ u v t a b c d : Bool,
    link u v t a b c d = true → t = true ∧ (u = true → v = true) := by decide

theorem consistent : ∀ u : Bool, link u u true true true true true = true := by decide

#print axioms CheckRegular.middle
#print axioms CheckRegular.ceiling
#print axioms CheckRegular.exponent
#print axioms CheckRegular.private_bits
#print axioms CheckRegular.consistent
end CheckRegular
