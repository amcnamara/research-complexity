import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- At a fixed input the predictor is a single bit. Count hits for the
   two possible values of this bit, against the FULL three-block OR.
   The three vertices have (advantage, correctness probability)
   (0,1), (0,1/2), (1/2,1). All counts here are unnormalized. -/
namespace ThreeMixture

def weightedHits (a b c x y z p : Bool) : ℕ :=
  let first := 2 * (p && a).toNat + b.toNat + c.toNat
  let last := 1 + 2 * (p && (a || x)).toNat + (b || y).toNat + (c || z).toNat
  let forced := (a && x) || (b && y) || (c && z)
  let hit (j : ℕ) :=
    let guard := decide (j ≤ first) || (a && b && c)
    let out := forced || decide (j+3 ≤ last) || (decide (j ≤ last) && !guard)
    (out == (x || y || z)).toNat
  hit 1 + hit 2 + hit 3

def pairHits (b c x y z : Bool) : ℕ :=
  let s := 2 * (b.toNat + c.toNat) + (y || z).toNat
  let hit (i j k : ℕ) :=
    let out := decide (k ≤ s) || (decide (i ≤ s) && !(decide (j ≤ s)))
    (out == (x || y || z)).toNat
  hit 1 2 5 + hit 1 2 3 + hit 3 4 5 + hit 1 4 5

set_option maxRecDepth 2000 in
set_option maxHeartbeats 2500000 in
theorem vertices : ∀ a b c x y z : Bool,
    let u := weightedHits a b c x y z x
    let v := weightedHits a b c x y z (!x)
    let w := pairHits b c x y z
    2 ≤ u ∧ 4 ≤ u+v ∧ 9 ≤ 3*u+w := by decide

-- q is the probability the predictor is CORRECT here. The probability
-- of the weighted branch is 9/(9+8d). The predictor is shared by its gates.
noncomputable def success (d q u v w : ℝ) : ℝ :=
  (9 / (9+8*d)) * ((q*u+(1-q)*v) / 3) + (8*d / (9+8*d)) * (w / 4)

theorem interpolate (d q u v w : ℝ) (hd : 0 ≤ d) (hq : 1/2 + d ≤ q) (cap : q ≤ 1)
    (h₁ : 2 ≤ u) (h₂ : 4 ≤ u+v) (h₃ : 9 ≤ 3*u+w) :
    2/3 + 2*d/(27+24*d) ≤ success d q u v w := by
  have first : 0 ≤ 3*(2*q-1-2*d) := by linarith
  have second : 0 ≤ 3*(1-q) := by linarith
  have third : 0 ≤ 2*d := by linarith
  have clear : 6 + 6*d ≤ 3*(q*u+(1-q)*v) + 2*d*w := by
    linarith only [mul_le_mul_of_nonneg_left h₁ first, mul_le_mul_of_nonneg_left h₂ second,
      mul_le_mul_of_nonneg_left h₃ third]
  have pos : 0 < 9+8*d := by linarith
  have cancel (s : ℝ) : (9+8*d)*(s/(9+8*d)) = s := mul_div_cancel₀ s pos.ne'
  have rebase : 2*d/(27+24*d) = (2*d/3)/(9+8*d) := by
    rw [div_div, show 27+24*d = 3*(9+8*d) by ring]
  apply (mul_le_mul_iff_of_pos_left pos).mp
  unfold success
  rw [rebase, mul_add, cancel, mul_add (9+8*d) (9/(9+8*d)*_),
    ← mul_assoc (9+8*d) (9/(9+8*d)), cancel,
    ← mul_assoc (9+8*d) (8*d/(9+8*d)), cancel]
  linarith only [clear]

theorem pointwise (a b c x y z : Bool) (d q : ℝ)
    (hd : 0 ≤ d) (hq : 1/2 + d ≤ q) (cap : q ≤ 1) :
    2/3 + 2*d/(27+24*d) ≤ success d q (weightedHits a b c x y z x)
      (weightedHits a b c x y z (!x)) (pairHits b c x y z) := by
  obtain ⟨h₁,h₂,h₃⟩ := vertices a b c x y z
  apply interpolate d q _ _ _ hd hq cap
  · exact_mod_cast h₁
  · exact_mod_cast h₂
  · exact_mod_cast h₃

#print axioms vertices
#print axioms interpolate
#print axioms pointwise

end ThreeMixture
