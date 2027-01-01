import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Local sign and loss estimates for blend.md. -/
namespace OrderBlend

def clip (c x : ℝ) := max (-c) (min c x)

theorem cap {c x : ℝ} (hc : 0 ≤ c) : -c ≤ clip c x ∧ clip c x ≤ c := by
  exact ⟨le_max_left _ _, max_le (by linarith) (min_le_left _ _)⟩

/-- A lead of three clipping radii makes the same pivot win in every coordinate. -/
theorem lead {l m d c : ℝ} (hd : 0 < d) (hc : 0 ≤ c) (hcd : c ≤ d)
    (hl : m + 3*d ≤ l) (x y : ℝ) : m + clip c x < l + clip d y := by
  linarith [(cap (x := x) hc).2, (cap (x := y) hd.le).1]

theorem clipHi {c x : ℝ} (hc : 0 ≤ c) (hx : c ≤ x) : clip c x = c := by
  rw [clip, min_eq_left hx, max_eq_right (by linarith)]

theorem clipLo {c x : ℝ} (hc : 0 ≤ c) (hx : x ≤ -c) : clip c x = -c := by
  rw [clip, min_eq_right (by linarith), max_eq_left hx]

def bit (b : Bool) : ℝ := if b then 1 else 0
def signBit (b : Bool) : ℝ := 2 * bit b - 1

/-- Two disagreeing labels. The pivot entry of the heavier mask is p. -/
theorem correlation (a p : Bool) {A B e : ℝ} (hb : 0 ≤ B) (ha : B ≤ A)
    (hl : -(A+B) ≤ 8*e) (hu : 8*e ≤ A+B) :
    let x := A*bit a + B*bit (!a)
    let y := A*bit p + B*bit (!p)
    let z := A*bit a*bit p + B*bit (!a)*bit (!p) + e
    signBit p * clip B (4*z-2*x-2*y+(A+B)) = signBit a * B := by
  cases a <;> cases p <;> norm_num [bit, signBit] <;>
    first | rw [clipHi hb (by linarith)]
          | rw [clipLo hb (by linarith)] <;> ring

/-- In a part with a disagreement, use the pivot sign from correlation. -/
theorem margin (a b : Bool) {A B : ℝ} (hb : 0 ≤ B) (ha : B ≤ A) :
    let R := 2*(A*bit a+B*bit b)-(A+B)
    let U := R - clip (A-B) R
    let V := if a = b then 0 else signBit a * B
    let heavy := if 2*B < A then R else U+V
    A/2 ≤ signBit a * heavy ∧ B ≤ signBit b * (U-V) := by
  have hc : 0 ≤ A-B := by linarith
  cases a <;> cases b <;> norm_num [bit, signBit] <;>
    first | rw [clipHi hc (by linarith)]
          | rw [clipLo hc (by linarith)]
  all_goals split <;> constructor <;> linarith

theorem massTrials {A B : ℝ} :
    A+B = A + min B (A-B) ∨ A+B = 2*A - min B (A-B) := by
  rcases le_total B (A-B) with h|h
  · left
    rw [min_eq_left h]
  · right
    rw [min_eq_right h]
    ring

theorem reserve {b : ℝ} (hb : 3 ≤ b) :
    8*(2*b-1) + 12 ≤ 32*(b-1)*(b-2) - 4*(b*(b-1)/2) := by
  nlinarith [sq_nonneg (b-3)]

theorem misses (b hits selected : ℝ) (hu : selected ≤ 2*b) (hv : hits ≤ selected) :
    1 + (2*b-1) - hits = (2*b-selected) + (selected-hits) ∧
    0 ≤ 2*b-selected ∧ 0 ≤ selected-hits := by
  exact ⟨by ring, by linarith, by linarith⟩

#print axioms cap
#print axioms lead
#print axioms clipHi
#print axioms clipLo
#print axioms correlation
#print axioms margin
#print axioms massTrials
#print axioms reserve
#print axioms misses

end OrderBlend
