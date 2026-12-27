import Mathlib.Data.Int.Basic
import Mathlib.Tactic

/-! Local switch choices and ordered routing in the triangle. -/
namespace PyramidRails

abbrev Pair := Bool × Bool
abbrev Word := Pair × Pair × Pair
abbrev Switches := Bool × Bool × Bool

def regular (w : Bool) : Pair := (true, w)
def middle (u v : Bool) : Pair := (u, !v)

def forbidden (a b c : Bool) : Word :=
  ((b, !b), (c, !c), (a, a))

def fails (x target : Word) (s : Switches) : Bool :=
  ((!s.1) && x.1 == target.1) ||
  (s.1 && (!s.2.1) && x.2.1.1 == target.2.1.1) ||
  (s.2.1 && (!s.2.2) && x.2.1.2 == target.2.1.2) ||
  (s.2.2 && x.2.2 == target.2.2)

/-- An incoming parent has its other child inactive. An outgoing
parent is the crossing itself. The two possible signals are exclusive. -/
def localWord (out flip which u v : Bool) : Word :=
  let z := middle u v
  let x := if out then regular v else z
  let y := if out then regular u else regular false
  let p := if out then z else regular (if which then u else v)
  if flip then (y, x, p) else (x, y, p)

def signal (out which a u v : Bool) : Bool :=
  if out then (if a then u else v) else (a && (if which then u else v))

/-- A switch triple can depend on just a single binary guard. Its
two alternatives are fixed before quantifying over the signals. -/
theorem crossing :
    ∀ out flip which a b c : Bool, ∀ t : Bool, ∃ s : Switches, ∀ u v : Bool,
      (u && v) = false → signal out which a u v = t →
        fails (localWord out flip which u v) (forbidden a b c) s = false := by
  decide

theorem center :
    ∀ u v : Bool, (u && v) = false →
      (!(xor (middle u v).1 (middle u v).2)) = (u || v) := by
  decide

/-- A unit-speed path from odd port p to odd port q in L even steps.
Here a remainder argument is used instead of division by a real slope. -/
def track (L p q j : ℤ) : ℤ :=
  p + j + 2 * (j * (q-p-L) / (2*L))

theorem step {L p q : ℤ} (pos : 0 < L) (lo : -L ≤ q-p) (hi : q-p ≤ L) (j : ℤ) :
    track L p q (j+1) = track L p q j + 1 ∨
    track L p q (j+1) = track L p q j - 1 := by
  let a := j * (q-p-L)
  let b := (j+1) * (q-p-L)
  have lower : a - 2*L ≤ b := by unfold a b; linarith
  have upper : b ≤ a := by unfold a b; linarith
  have h₁ := Int.ediv_le_ediv (by omega : 0 < 2*L) upper
  have h₂ := Int.ediv_le_ediv (by omega : 0 < 2*L) lower
  rw [Int.sub_ediv_of_dvd _ (dvd_refl (2*L)), Int.ediv_self (by omega : 2*L ≠ 0)] at h₂
  unfold track
  unfold a b at *
  omega

theorem ordered {L p q j u v k : ℤ} (atJ : 0 ≤ j) (top : j ≤ L)
    (u₀ : u = p + 2*k) (v₀ : q + 2 ≤ v) (gap : 1 ≤ k) :
    track L p q j + 2 ≤ track L u v j := by
  by_cases hL : L = 0
  · subst L
    simp [track]
    omega
  have lower : j*(q-p-L) + (1-k)*(2*L) ≤ j*(v-u-L) := by
    nlinarith [mul_nonneg atJ (show 0 ≤ v-q-2 by omega),
      mul_nonneg (show 0 ≤ L-j by omega) (show 0 ≤ k-1 by omega),
      congrArg (fun z => j*z) u₀]
  have h := Int.ediv_le_ediv (by omega : 0 < 2*L) lower
  rw [Int.add_mul_ediv_right _ _ (by omega : 2*L ≠ 0)] at h
  unfold track
  omega

#print axioms crossing
#print axioms center
#print axioms step
#print axioms ordered
end PyramidRails
