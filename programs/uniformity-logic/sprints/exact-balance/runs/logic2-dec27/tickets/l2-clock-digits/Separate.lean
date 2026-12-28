import Std

/-!
A pair (x,y) encodes a carry vector (x,y,y,y).
Read the list of choices in reverse block order. True indicates the outgoing test.
The reduction of the four carry matrices to the pair maps is checked separately.
-/
namespace ClockRows

abbrev V := Nat × Nat

def valid (x : V) := 0 < x.1 ∧ 0 < x.2

def bounded (x : V) (m : Nat) := x.1 ≤ 16^m ∧ x.2 ≤ 16^m

def block (out bit : Bool) (x : V) : V :=
  if out then
    if bit then (35*x.1+100*x.2, 40*x.1+115*x.2)
    else (22*x.1+117*x.2, 26*x.1+139*x.2)
  else
    if bit then (3*x.1+56*x.2, 4*x.1+75*x.2)
    else (9*x.1+80*x.2, 10*x.1+89*x.2)

def code (out : Bool) (s : V) : List Bool → V
  | [] => s
  | b::bs => block out b (code out s bs)

theorem next (r b : Bool) (u : V) (m : Nat)
    (h : valid u ∧ bounded u m) :
    valid (block r b u) ∧ bounded (block r b u) (m+2) := by
  cases r <;> cases b <;>
    simp only [block, bounded, valid, Bool.false_eq_true, if_true, if_false,
               Nat.pow_succ] at * <;> omega

theorem sizes (r : Bool) (s : V) (m : Nat) (bs : List Bool)
    (hs : valid s ∧ bounded s m) :
    valid (code r s bs) ∧ bounded (code r s bs) (m + 2*bs.length) := by
  induction bs with
  | nil => simpa [code] using hs
  | cons b bs ih =>
    rw [List.length_cons, show m + 2*(bs.length+1) = m + 2*bs.length+2 by omega]
    exact next r b _ _ ih

theorem distinguish (r b c : Bool) (x y : V) (hx : valid x) (hy : valid y)
    (e : block r b x = block r c y) : b = c ∧ x = y := by
  cases r <;> cases b <;> cases c <;>
    simp [valid, block, Prod.ext_iff] at * <;> omega

theorem decode (r : Bool) (s : V) (m : Nat) (bs cs : List Bool)
    (hs : valid s ∧ bounded s m) (eq : bs.length = cs.length)
    (e : code r s bs = code r s cs) : bs = cs := by
  induction bs generalizing cs with
  | nil => cases cs <;> simp_all
  | cons b bs ih =>
    cases cs with
    | nil => simp at eq
    | cons c cs =>
      have h := distinguish r b c _ _ (sizes r s m bs hs).1 (sizes r s m cs hs).1 e
      rw [h.1, ih cs (Nat.succ.inj eq) h.2]

def pair (out : Bool) (x : V) : V :=
  if out then (2*x.1+9*x.2, 2*x.1+11*x.2)
  else (x.1+8*x.2, x.1+9*x.2)

def triple (r : Bool) (u : V) := pair r (pair r (pair r u))

def trail (r : Bool) : Nat → V → V
  | 0, x => x
  | n+1, x => trail r n (triple r x)

def gap (x y : V) (d : Nat) := x.1+d ≤ y.1 ∧ y.2 < x.2

theorem expand (r : Bool) (x y : V) (d : Nat)
    (h : gap (triple r x) (triple r y) d) : gap x y (16*d) := by
  cases r <;> simp [gap, triple, pair] at * <;> omega

theorem large (r : Bool) (n : Nat) (x y : V)
    (h : gap (trail r n x) (trail r n y) 1) : gap x y (16^n) := by
  induction n generalizing x y with
  | zero => simpa [trail] using h
  | succ n ih =>
    rw [Nat.pow_succ, Nat.mul_comm]
    exact expand r x y _ (ih _ _ h)

theorem reversePair (r : Bool) {x y : V} (h : pair r x = pair r y) : x = y := by
  cases r <;> simp [pair, Prod.ext_iff] at h ⊢ <;> omega

theorem reverseTrail (r : Bool) (n : Nat) (x y : V)
    (h : trail r n x = trail r n y) : x = y := by
  induction n generalizing x y with
  | zero => exact h
  | succ n ih =>
    have e := ih (triple r x) (triple r y) h
    exact reversePair r (reversePair r (reversePair r e))

def readout (r : Bool) (x : V) := x.1 + (if r then 3 else 9)*x.2

theorem recover (r : Bool) (n : Nat) (x y : V)
    (hx : valid x ∧ bounded x n) (hy : valid y ∧ bounded y n)
    (e : readout r (trail r n x) = readout r (trail r n y)) : x = y := by
  have split : trail r n x = trail r n y ∨
      gap (trail r n x) (trail r n y) 1 ∨ gap (trail r n y) (trail r n x) 1 := by
    cases r <;> simp [gap, readout, Prod.ext_iff] at * <;> omega
  rcases split with h | h | h
  · exact reverseTrail r n x y h
  · have g := large r n x y h
    unfold valid bounded at hx hy
    unfold gap at g
    omega
  · have g := large r n y x h
    unfold valid bounded at hx hy
    unfold gap at g
    omega

theorem separate (r : Bool) (s : V) (k : Nat) (bs cs : List Bool)
    (hs : valid s ∧ bounded s k) (hb : bs.length = k) (hc : cs.length = k)
    (e : readout r (trail r (3*k) (code r s bs)) =
         readout r (trail r (3*k) (code r s cs))) : bs = cs := by
  have x := sizes r s k bs hs
  have y := sizes r s k cs hs
  rw [show k+2*bs.length = 3*k by omega] at x
  rw [show k+2*cs.length = 3*k by omega] at y
  exact decode r s k bs cs hs (hb.trans hc.symm) (recover r (3*k) _ _ x y e)

#print axioms separate

end ClockRows
