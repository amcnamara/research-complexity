import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Signed integer interpolation in a frame.  Depth is i, horizontal
coordinate is twice the physical index minus the physical depth.
Division here is floor division, including for a negative displacement. -/
namespace Bare

def route (L r s i : ℤ) := r + i + 2 * (i * (s - r - L) / (2 * L))
def num (L a b i : ℤ) := (L - i) * a + i * b

/-- Express odd ports as 1+2a at departure and 1+L+2b at arrival. -/
lemma affine (L a b i : ℤ) (hL : 0 < L) :
    route L (1+2*a) (1+L+2*b) i = 1+i+2*(num L a b i / L) := by
  have ha : i * (1+L+2*b - (1+2*a) - L) = 2 * (i*(b-a)) := by ring
  have hb : num L a b i = i * (b-a) + L*a := by unfold num; ring
  unfold route
  rw [ha, Int.mul_ediv_mul_of_pos _ _ (by decide : (0:ℤ) < 2), hb,
      Int.add_mul_ediv_left _ _ hL.ne']
  ring

theorem ends (L a b : ℤ) (hL : 0 < L) :
    route L (1+2*a) (1+L+2*b) 0 = 1+2*a ∧
    route L (1+2*a) (1+L+2*b) L = 1+L+2*b := by
  rw [affine L a b 0 hL, affine L a b L hL]
  simp [num, Int.mul_ediv_cancel_left _ hL.ne']

/-- The entire path has unit steps, including for negative ports. -/
theorem unit_step (L r s i : ℤ) (hL : 0 < L)
    (hlo : r-L ≤ s) (hhi : s ≤ r+L) :
    route L r s (i+1) = route L r s i - 1 ∨
    route L r s (i+1) = route L r s i + 1 := by
  have hp : 0 < 2*L := by omega
  have hu := Int.ediv_le_ediv hp
    (show (i+1)*(s-r-L) ≤ i*(s-r-L) by linarith)
  have hd := Int.ediv_le_ediv hp
    (show i*(s-r-L) ≤ (i+1)*(s-r-L) + 2*L*1 by linarith)
  rw [Int.add_mul_ediv_left _ _ hp.ne'] at hd
  unfold route
  omega

/-- Gaps at least two persist along the entire interpolation. -/
theorem ordered (L a b c d i : ℤ) (hL : 0 < L)
    (ha : a < c) (hb : b < d) (lo : 0 ≤ i) (hi : i ≤ L) :
    route L (1+2*a) (1+L+2*b) i + 2 ≤
    route L (1+2*c) (1+L+2*d) i := by
  have h1 := mul_le_mul_of_nonneg_left (show a+1 ≤ c by omega)
    (show 0 ≤ L-i by omega)
  have h2 := mul_le_mul_of_nonneg_left (show b+1 ≤ d by omega) lo
  have h := Int.ediv_le_ediv hL
    (show num L a b i + L*1 ≤ num L c d i by unfold num; linarith)
  rw [Int.add_mul_ediv_left _ _ hL.ne'] at h
  rw [affine L a b i hL, affine L c d i hL]
  omega

/-- The unused port next to a one-child continuation cannot be
occupied by the departure of any other frame slot. -/
theorem blank (q r u : ℤ) (sep : q+8 ≤ r ∨ r+8 ≤ q)
    (step : u = r+1 ∨ u = r-1) : u ≠ q-1 ∧ u ≠ q+1 := by omega

/-- Transfer between neighboring centers or within one center. -/
theorem shift (D F L p q a b r s : ℤ)
    (hf : F = 8*(D+1)) (hl : L = 4*F)
    (center : p-F ≤ q ∧ q ≤ p+F)
    (ia : 0 ≤ a ∧ a < D) (ib : 0 ≤ b ∧ b < D)
    (hr : r = p+8*a-1 ∨ r = p+8*a+1)
    (hs : s = q+8*b-1 ∨ s = q+8*b+1) :
    r-L < s ∧ s < r+L := by omega

/-- The exponent 1/(4C) follows after taking logarithms. C here
denotes the dilation and s the number of logical levels. -/
theorem floors (n C s : ℤ) (hc : 1 ≤ C) (hn : 42*C ≤ n)
    (hs : n-1 < (s+1)*C) :
    2 ≤ s ∧ n ≤ (2*(s+1)-40)*C := by
  constructor
  · by_contra h
    have hsc := mul_le_mul_of_nonneg_right (show s+1 ≤ 2 by omega)
      (show 0 ≤ C by omega)
    linarith
  · linarith

#print axioms ends
#print axioms unit_step
#print axioms ordered
#print axioms blank
#print axioms shift
#print axioms floors
end Bare
