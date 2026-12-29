import Mathlib.Tactic.NormNum

namespace SeamTilt

def dist (y z : ℤ) := max 12 (max (y-z) (12+z-y))
def ref (a k y : ℤ) :=
  max (max (-y) (y-4*a)) (min (y-2*a-1+k) (4*a-y-k))

-- Lower bound for either profile, upper bound for a general pair.
def low (a k y : ℤ) :=
  max (max (-y) (y-4*a)) (min (y-2*a-1+k-3) (4*a-y-k-3))
def high (a k y : ℤ) :=
  max (max (-y+3) (y-4*a)) (min (y-2*a-1+k+3) (4*a-y-k+3))

lemma mx (u v w z d : ℤ) (p : u-w ≤ d) (q : v-z ≤ d) :
    max u v - max w z ≤ d := by omega

lemma mn (u v w z d : ℤ) (p : u-w ≤ d) (q : v-z ≤ d) :
    min u v - min w z ≤ d := by omega

theorem link (a k y z u v : ℤ)
    (hu : low a k y ≤ u ∧ u ≤ high a k y)
    (hv : low a (k+6) z ≤ v ∧ v ≤ ref a (k+6) z) :
    u-v ≤ dist y z ∧ v-u ≤ dist y z := by
  have forward : high a k y - low a (k+6) z ≤ dist y z := by
    unfold low high dist
    apply mx
    · apply mx <;> omega
    · apply mn <;> omega
  have reverse : ref a (k+6) z - low a k y ≤ dist y z := by
    unfold ref low dist
    apply mx
    · apply mx <;> omega
    · apply mn <;> omega
  omega

def jump (s y : ℤ) := if y < 0 then 0 else if y = 0 then s else 3
def near (u v y : ℤ) := if y = -1 then -u else if y = 0 then 0 else v
def okay (u v s : ℤ) :=
  (0 ≤ u ∧ u ≤ 1) ∧ (0 ≤ v ∧ v ≤ 1) ∧
  (1 ≤ s ∧ s ≤ 2) ∧ s ≤ 1+u ∧ 2 ≤ s+v

-- Conditions at a step from column d to d+1. l and r are upper and
-- lower slopes at the left and right sites relative to each peak.
def moves (u v s w t h δ p : ℤ) :=
  (p = 0 ∧ δ+s ≤ 1+w ∧ δ+2 ≤ h+v) ∨
  (p = 1 ∧ h ≤ δ+u ∧ 3 ≤ δ+t+s ∧ h ≤ δ+s)

theorem vertical (u v s : ℤ) (h : okay u v s) :
    -1 ≤ u-s ∧ u-s ≤ 1 ∧ -1 ≤ v+s-3 ∧ v+s-3 ≤ 1 := by
  unfold okay at h
  omega

-- Compare the right value minus the left on every affected cross edge.
-- x here is the row relative to the site, e=0 horizontal, e=1 diagonal.
set_option maxHeartbeats 1600000 in
theorem crossing (u v s w t h δ p x e : ℤ)
    (ha : okay u v s) (hb : okay w t h) (hd : 0 ≤ δ ∧ δ ≤ 1)
    (he : e = 0 ∨ e = 1) (hm : moves u v s w t h δ p)
    (hcut : x = 0 ∨ x-e+p = 0) :
    let q := δ-p+near w t (x-e+p)-jump h (x-e+p)-near u v x+jump s x;
    -1 ≤ q ∧ q ≤ 1 := by
  unfold moves at hm
  unfold okay at ha hb
  obtain h|h := hm <;> obtain ⟨rfl, _⟩ := h <;> rcases he with rfl|rfl <;>
    rcases hcut with hu|hu <;> have vals : x = -1 ∨ x = 0 ∨ x = 1 := by omega
  all_goals rcases vals with rfl|rfl|rfl <;> norm_num [jump, near] at *
  all_goals omega

def amp (e u v : ℤ) := if u = 0 then 1 else if v = 0 then 2 else 1+e

theorem regular (e u v : ℤ) (he : e = 0 ∨ e = 1)
    (hu : u = 0 ∨ u = 1) (hv : v = 0 ∨ v = 1) (hn : u+v ≥ 1) :
    okay u v (amp e u v) := by
  unfold amp okay
  split_ifs <;> omega

-- For the rising and upper descending bands, the lower endpoint may
-- move down as the reference advances. The high endpoint behaves dually.
set_option maxHeartbeats 1600000 in
theorem drift (e u v w t p : ℤ) (he : e = 0 ∨ e = 1)
    (hu : u = 0 ∨ u = 1) (hv : v = 0 ∨ v = 1)
    (hw : w = 0 ∨ w = 1) (ht : t = 0 ∨ t = 1)
    (hp : p = 0 ∨ p = 1)
    (huv : 1 ≤ u+v) (hwt : 1 ≤ w+t)
    (flat : e = 1 → p = 0 → u = w ∧ v = t)
    (drop : e = 1 → p = 1 → u = 1 ∧ t = 1)
    (stay : e = 0 → p = 0 → w = 1 ∧ v = 1)
    (move : e = 0 → p = 1 → (u = 0 → w = 0) ∧ (t = 0 → v = 0)) :
    moves u v (amp e u v) w t (amp (1-e) w t) (1-e) p := by
  rcases he with rfl|rfl <;> rcases hp with rfl|rfl <;>
    rcases hu with rfl|rfl <;> rcases hv with rfl|rfl <;>
    rcases hw with rfl|rfl <;> rcases ht with rfl|rfl <;>
    norm_num [moves, amp] at *

-- In the lower descending band a drop is allowed on even layers only.
theorem lower (e v t p : ℤ) (he : e = 0 ∨ e = 1)
    (hv : v = 0 ∨ v = 1) (ht : t = 0 ∨ t = 1)
    (hp : p = 0 ∨ p = 1) (hk : p = 1 → e = 0 ∧ t = 1)
    (hs : p = 0 → v = 0 → t = 0) :
    moves 1 v (amp (1-e) 1 v) 1 t (amp e 1 t) 0 p := by
  unfold moves amp
  split_ifs <;> omega

#print axioms link
#print axioms vertical
#print axioms crossing
#print axioms regular
#print axioms drift
#print axioms lower
end SeamTilt
