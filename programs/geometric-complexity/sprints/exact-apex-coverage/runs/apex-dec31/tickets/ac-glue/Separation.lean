import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Breaks are locations, with all coincident breaks identified. The predicate
   on the line can include every wire, not just an output or an active path. -/
namespace ApexGlue

def Isolated (cuts : ℝ → Prop) (d : ℝ) : Prop :=
  ∀ x y, cuts x → cuts y → |x| < 8*d → |y| < 8*d → x = y

/-- The old gap has rate m and vanishes at r. The new gap has
    value z at r and rate n to its right. t is the probe offset from r.
    Only the bound on z uses the side on which the new break occurs. -/
theorem determinant (m n z t : ℝ) :
    m * (z + n*t) - n * (m*t) = m*z := by ring

theorem closeSamples {W d r b a m n z : ℝ} (hw : 0 < W) (hd : 0 < d)
    (hr : |r| < d) (hb : |b| < d) (ha : 2 < a) (ha' : a < 3)
    (hm : |m| ≤ W) (hn : |n| ≤ W) (hz : |z| ≤ W * |r-b|) :
    |m*(a*d-r)| < 4*W*d ∧ |z+n*(a*d-r)| < 6*W*d := by
  have ht : |a*d-r| < 4*d := by
    rw [abs_lt] at hr ⊢
    constructor <;> nlinarith
  have hu : |r-b| < 2*d := by
    rw [abs_lt] at hr hb ⊢
    constructor <;> linarith
  have bound (l : ℝ) (hl : |l| ≤ W) : |l*(a*d-r)| < W*(4*d) := by
    rw [abs_mul]
    exact lt_of_le_of_lt (mul_le_mul_of_nonneg_right hl (abs_nonneg _))
      (mul_lt_mul_of_pos_left ht hw)
  constructor
  · linarith [bound m hm]
  · linarith [bound n hn, abs_add_le z (n*(a*d-r)), mul_lt_mul_of_pos_left hu hw]

/-- A determinant charge contradicts coexistence in the smaller window. -/
theorem cannotFit {W e r b m n t z : ℝ} (hw : 0 < W)
    (hr : |r| < 8*e) (hb : |b| < 8*e)
    (hm : |m| ≤ W) (hz : |z| ≤ W * |r-b|)
    (paid : 32*W^2*e ≤ |m*(z+n*t)-n*(m*t)|) : False := by
  have short : |r-b| < 32*e := by
    rw [abs_lt] at hr hb ⊢
    constructor <;> linarith
  rw [determinant, abs_mul] at paid
  have h := mul_lt_mul_of_pos_left (lt_of_le_of_lt hz (mul_lt_mul_of_pos_left short hw)) hw
  linarith [mul_le_mul_of_nonneg_right hm (abs_nonneg z)]

/-- This is the induction on physical maxima. "single" uses affinity of
    the two new inputs when there is no old cut. "test" assumes the probe
    identities on a close pair, not a global formula on inactive branches. -/
theorem extend {old new : ℝ → Prop} {d e W : ℝ}
    (hw : 0 < W) (shrink : 16*e ≤ d) (prev : Isolated old d)
    (single : (¬∃ r, old r ∧ |r| < 8*e) → Isolated new e)
    (test : ∀ r b, old r → new b → r ≠ b → |r| < d → |b| < d →
      ∃ m n t z : ℝ, |m| ≤ W ∧ |z| ≤ W*|r-b| ∧
        32*W^2*e ≤ |m*(z+n*t)-n*(m*t)|) :
    Isolated (fun x => old x ∨ new x) e := by
  intro x y hx hy sx sy
  by_cases h : ∃ r, old r ∧ |r| < 8*e
  · obtain ⟨r, ho, sr⟩ := h
    have all (b : ℝ) (cut : old b ∨ new b) (sb : |b| < 8*e) : r = b := by
      have he : 0 < e := by linarith [abs_nonneg r]
      rcases cut with o|p
      · exact prev r b ho o (by linarith) (by linarith)
      by_contra ne
      obtain ⟨m,n,t,z,hm,hz,hp⟩ := test r b ho p ne (by linarith) (by linarith)
      exact cannotFit hw sr sb hm hz hp
    exact (all x hx sx).symm.trans (all y hy sy)
  · exact single h x y (hx.resolve_left fun o => h ⟨x,o,sx⟩)
      (hy.resolve_left fun o => h ⟨y,o,sy⟩) sx sy

/-- Variation of a fresh scalar avoids an accidental equality.
    The two expressions being compared differ by a + lambda*b. -/
theorem oneBad {a b u v : ℝ} (nz : b ≠ 0)
    (hu : a + u*b = 0) (hv : a + v*b = 0) : u = v :=
  mul_right_cancel₀ nz (by linarith)

/-- Polarization of the integer-grid interpolant. z is the
    displacement to the right of the knot indexed by n. -/
def cell (n z d : ℝ) : ℝ := n^2*d + (2*n+1)*z

theorem product (m n z d : ℝ) :
    (cell (m+n) z d - cell (m-n-1) (d-z) d)/4 = m*(n*d+z) := by
  unfold cell
  ring

theorem fold (m n z d : ℝ) :
    cell (n-m) z d + 2*m*(n*d+z) - m^2*d = cell n z d := by
  unfold cell
  ring

#print axioms determinant
#print axioms closeSamples
#print axioms cannotFit
#print axioms extend
#print axioms oneBad
#print axioms product
#print axioms fold

end ApexGlue
