import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Fintype.Prod

/-! Positive tests for signed modes, the interface involution, and a
    counting ingredient for the separate prefix obstruction. -/
namespace DeepMasks

abbrev Digit := Fin 5
abbrev State := Fin 4

def permit (e : State) (x : Digit) : Bool :=
  decide (e.val = 3 ∨ (x.val ≠ e.val ∧ x.val ≠ 3 + e.val % 2))

def test (m : Digit) (i : Fin 3) : Digit :=
  if m.val = i.val then ⟨(i.val + 1) % 3, Nat.mod_lt _ (by decide : 0 < 3) |>.trans (by decide : 3 < 5)⟩
  else ⟨i.val, by omega⟩

def modeOK (e : State) (m : Digit) : Bool :=
  decide (∀ i, permit e (test m i) = true)

theorem mode_shape : ∀ (e : State) (m : Digit),
    modeOK e m = true ↔ e.val = 3 ∨ m.val = e.val := by decide

/-- The decoder uses m and the known candidate state t, not the actual e. -/
theorem safeChoice : ∀ (m : Digit) (t : State), ∃ i : Fin 3,
    ∀ e : State, modeOK e m = true →
      ∀ e' : State, e' = e ∨ e' = t → permit e' (test m i) = true := by
  decide

def allowed (useModes : Bool) (e : State) (x : Digit) : Bool :=
  if useModes then modeOK e x else permit e x

def pref (useModes : Bool) (e : State) : Digit :=
  if useModes then if e = 3 then 2 else ⟨e.val, by omega⟩
  else if e = 0 then 1 else 0

def swapPair (x a b : Digit) : Digit :=
  if x = a then b else if x = b then a else x

def mate (m : Bool) (e : State) (x : Digit) : Digit :=
  if e = 3 then
    if m then swapPair (swapPair x 0 3) 1 4
    else swapPair (swapPair x 1 3) 2 4
  else if e = 0 then swapPair x 2 4
  else if e = 1 then swapPair x 2 3
  else swapPair x 1 4

abbrev Port := Bool × Digit

def ok (a b : Bool) (e f : State) (p : Port) : Bool :=
  if p.1 then allowed b f p.2 else allowed a e p.2

def step (a b : Bool) (e f : State) (p : Port) : Port :=
  if p.1 then
    if p.2 = pref b f then (false, pref a e) else (true, mate b f p.2)
  else
    if p.2 = pref a e then (true, pref b f) else (false, mate a e p.2)

def sign (p : Port) : Bool := xor p.1 (decide (p.2.val < 3))

theorem field_interface : ∀ a b e f p, ok a b e f p = true →
    ok a b e f (step a b e f p) = true ∧
    step a b e f (step a b e f p) = p ∧
    sign (step a b e f p) = !sign p := by
  set_option maxRecDepth 8000 in
  set_option maxHeartbeats 4000000 in
  decide +kernel

def side (j k : ℕ) : State :=
  if j < k then 1 else if j = k then 2 else 0

/-- A B-probe for the middle selected index forbids a possible value. -/
theorem middle {i j k : ℕ} (h : i < j) (g : j < k) (x : Digit)
    (a : permit (side i j) x = true) (b : permit (side j j) x = true)
    (c : permit (side k j) x = true) : False := by
  have bad : ∀ y : Digit, permit 1 y = true → permit 2 y = true →
      permit 0 y = true → False := by decide
  apply bad x
  · simpa [side, h] using a
  · simpa [side] using b
  · simpa [side, Nat.not_lt.mpr g.le, Nat.ne_of_gt g] using c

#print axioms mode_shape
#print axioms safeChoice
#print axioms field_interface
#print axioms middle
end DeepMasks
