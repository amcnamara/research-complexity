import Std

namespace CellCheck

-- The same three values serve two purposes. For a vertex, none denotes
-- label 2. For a face it denotes absence, so that vote zero stays visible.
abbrev Mark := Option Bool

def face (right : Bool) : Mark → Mark → Mark → Mark
  | some false, some true, none
  | some true, none, some false
  | none, some false, some true => some right
  | some true, some false, none
  | some false, none, some true
  | none, some true, some false => some (!right)
  | _, _, _ => none

def seam (s : Nat → Mark) (y : Nat) : Mark :=
  if y = 0 then some true
  else if y % 4 = 2 then s (y/4)
  else if y % 4 = 3 then (s (y/4)).map (!·)
  else none

-- Take s to be none past the last slot. This extends the labelling by
-- background outside the board. The bottom two points are explicit.
def ink (w : Nat) (s : Nat → Mark) (x y : Nat) : Mark :=
  if x = w then seam s y
  else if x+1 = w ∧ y = 0 then some false
  else if x = w+2 ∧ y = 2 then some false
  else if x = w+3 ∧ y = 3 then some true
  else none

def cell (w : Nat) (s : Nat → Mark) (flip : Bool) (x y : Nat) : Mark × Mark :=
  let a := ink w s x y
  let b := ink w s (x+1) y
  let c := ink w s (x+1) (y+1)
  let d := ink w s x (y+1)
  let right := decide (w ≤ x)
  if x = w+2 ∧ y = 2 ∧ flip = true then
    (face right a b d, face right b c d)
  else (face right a b c, face right a c d)

private theorem cases3 (u : Mark) : u = none ∨ u = some false ∨ u = some true := by
  cases u with
  | none => simp
  | some b => cases b <;> simp

private theorem vacant (r : Bool) (a b c : Mark) (k : Bool)
    (ha : a ≠ some k) (hb : b ≠ some k) (hc : c ≠ some k) :
    face r a b c = none := by
  rcases cases3 a with rfl|rfl|rfl <;> rcases cases3 b with rfl|rfl|rfl <;>
    rcases cases3 c with rfl|rfl|rfl <;> cases k <;> simp_all [face]

/-- Off both columns touching the seam, the only possible 0-1 pair
is the optional diagonal. -/
theorem remote (w x y : Nat) (s : Nat → Mark) (flip : Bool)
    (left : x+1 ≠ w) (right : x ≠ w) :
    cell w s flip x y =
      if x = w+2 ∧ y = 2 ∧ flip = false then (some false, some true)
      else (none, none) := by
  by_cases atPair : x = w+2 ∧ y = 2
  · obtain ⟨rfl,rfl⟩ := atPair
    cases flip <;> simp [cell, ink, face, left]
  have missing : ∃ k : Bool, ink w s x y ≠ some k ∧ ink w s (x+1) y ≠ some k ∧
      ink w s (x+1) (y+1) ≠ some k ∧ ink w s x (y+1) ≠ some k := by
    by_cases nearOne : (x = w+3 ∨ x+1 = w+3) ∧ (y = 3 ∨ y+1 = 3)
    · refine ⟨false, ?_⟩
      simp only [ink, if_neg left, if_neg right]
      refine ⟨?_, ?_, ?_, ?_⟩ <;> (repeat' split) <;> first | decide | omega
    · refine ⟨true, ?_⟩
      simp only [ink, if_neg left, if_neg right]
      refine ⟨?_, ?_, ?_, ?_⟩ <;> (repeat' split) <;> first | decide | omega
  obtain ⟨k,ha,hb,hc,hd⟩ := missing
  have noFlip (b : Bool) : ¬(x = w+2 ∧ y = 2 ∧ flip = b) := by omega
  simp only [cell, if_neg (noFlip _), vacant _ _ _ _ k ha hb hc, vacant _ _ _ _ k ha hc hd]

private def pair (a b : Mark) : Mark :=
  if a = b ∨ b = none then none else a

private theorem faces (a b : Mark) :
    (face false none a b, face false none b none) = (pair a b, none) ∧
    (face true a none none, face true a none b) = (none, pair a b) := by
  rcases cases3 a with rfl|rfl|rfl <;> rcases cases3 b with rfl|rfl|rfl <;> decide

theorem across (s : Nat → Mark) (y : Nat) :
    pair (seam s y) (seam s (y+1)) = if y%4 = 2 then s (y/4) else none := by
  by_cases e : y%4 = 2
  · have h : (y+1)%4 = 3 := by omega
    have same : (y+1)/4 = y/4 := by omega
    simp [seam, e, h, same, show y ≠ 0 by omega]
    rcases cases3 (s (y/4)) with a|a|a <;> rw [a] <;> decide
  by_cases last : y%4 = 3 ∨ y = 0
  · have h : (y+1)%4 ≠ 3 := by omega
    have j : (y+1)%4 ≠ 2 := by omega
    simp [pair, seam, e, j, h]
  · have h : y%4 ≠ 3 := by omega
    have j : y ≠ 0 := by omega
    simp [pair, seam, e, h, j]

theorem west (x y : Nat) (s : Nat → Mark) (flip : Bool) :
    cell (x+1) s flip x y =
      (if y = 0 then some false else if y%4 = 2 then s (y/4) else none, none) := by
  cases y with
  | zero => simp [cell, ink, seam, face]
  | succ y =>
    simpa [cell, ink, across, show x ≠ x+1+2 by omega,
      show x ≠ x+1+3 by omega, show ¬(x+1 ≤ x) by omega] using
      (faces (seam s (y+1)) (seam s (y+1+1))).1

theorem east (w y : Nat) (s : Nat → Mark) (flip : Bool) :
    cell w s flip w y = (none, if y%4 = 2 then s (y/4) else none) := by
  simpa [cell, ink, across, show w+1+1 ≠ w by omega] using
    (faces (seam s y) (seam s (y+1))).2

-- A raw sum over all columns and heights. A 0 vote is counted in
-- exactly the same way as a 1 vote. No signs cancel.
def prefixSum (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => prefixSum f n + f n

private theorem addSum (f g : Nat → Nat) (n : Nat) :
    prefixSum (fun i => f i + g i) n = prefixSum f n + prefixSum g n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [prefixSum, ih]; omega

private theorem impulse (j v n : Nat) :
    prefixSum (fun i => if i = j then v else 0) n = if j < n then v else 0 := by
  induction n with
  | zero => simp [prefixSum]
  | succ n ih =>
    simp only [prefixSum, ih]
    split <;> split <;> split <;> omega

def hit (z : Bool) (u : Mark) := if u = some z then 1 else 0
def both (z : Bool) (u : Mark × Mark) := hit z u.1 + hit z u.2
def stripe (z : Bool) (s : Nat → Mark) (y : Nat) :=
  if y%4 = 2 then hit z (s (y/4)) else 0

private theorem each (w x y : Nat) (hw : 4 ≤ w) (z flip : Bool) (s : Nat → Mark) :
    both z (cell w s flip x y) =
      (if x = w-1 then (if y = 0 then hit z (some false) else 0) + stripe z s y else 0) +
      (if x = w then stripe z s y else 0) +
      (if x = w+2 then (if y = 2 then (if flip then 0 else 1) else 0) else 0) := by
  by_cases a : x+1 = w
  · subst w
    rw [west]
    by_cases e : y = 0
    · simp [e, both, stripe, hit, show x ≠ x+1+2 by omega]
    · by_cases j : y%4 = 2 <;>
        simp [e, j, both, stripe, hit, show x ≠ x+1+2 by omega]
  by_cases b : x = w
  · subst x
    rw [east]
    by_cases j : y%4 = 2 <;>
      simp [j, both, stripe, hit, show w ≠ w-1 by omega]
  rw [remote w x y s flip a b]
  by_cases c : x = w+2
  · by_cases d : y = 2 <;> cases z <;> cases flip <;>
      simp [show w+2 ≠ w-1 by omega, b, c, d, both, hit]
  · simp [show x ≠ w-1 by omega, b, c, both, hit]

theorem row (w y : Nat) (hw : 4 ≤ w) (z flip : Bool) (s : Nat → Mark) :
    prefixSum (fun x => both z (cell w s flip x y)) (2*w) =
      (if y = 0 then hit z (some false) else 0) + stripe z s y + stripe z s y +
      (if y = 2 then (if flip then 0 else 1) else 0) := by
  simp only [each w _ _ hw, addSum, impulse, if_pos (show w-1 < 2*w by omega),
    if_pos (show w < 2*w by omega), if_pos (show w+2 < 2*w by omega)]

private theorem four (z : Bool) (s : Nat → Mark) (n : Nat) :
    prefixSum (stripe z s) (4*n) = prefixSum (fun i => hit z (s i)) n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Nat.mul_succ]
    simp only [prefixSum, ih]
    have a : 4*n%4 ≠ 2 := by omega
    have b : (4*n+1)%4 ≠ 2 := by omega
    have c : (4*n+2)%4 = 2 := by omega
    have d : (4*n+3)%4 ≠ 2 := by omega
    simp [stripe, a, b, c, d, show (4*n+2)/4 = n by omega]

private theorem stripeSum (z : Bool) (s : Nat → Mark) (n h : Nat)
    (fits : 4*n ≤ h) (blank : ∀ i, n ≤ i → s i = none) :
    prefixSum (stripe z s) h = prefixSum (fun i => hit z (s i)) n := by
  obtain ⟨k,rfl⟩ := Nat.le.dest fits
  clear fits
  induction k with
  | zero => exact four z s n
  | succ k ih =>
    rw [← Nat.add_assoc, prefixSum, ih]
    simp [stripe, blank _ (show n ≤ (4*n+k)/4 by omega), hit]

/-- Raw sum over the rectangle including the two fixed features. -/
theorem rectangle (w h n : Nat) (hw : 4 ≤ w) (hh : 6 ≤ h)
    (z flip : Bool) (s : Nat → Mark) (fits : 4*n ≤ h)
    (blank : ∀ i, n ≤ i → s i = none) :
    prefixSum (fun y => prefixSum (fun x => both z (cell w s flip x y)) (2*w)) h =
      2 * prefixSum (fun i => hit z (s i)) n + (if z then 0 else 1) +
      (if flip then 0 else 1) := by
  simp only [row w _ hw, addSum, impulse, if_pos (show 0 < h by omega),
    if_pos (show 2 < h by omega), stripeSum z s n h fits blank]
  cases z <;> simp only [hit] <;> simp <;> omega

private theorem splitSum (f : Nat → Nat) (i j : Nat) :
    prefixSum f (i+j) = prefixSum f i + prefixSum (fun k => f (i+k)) j := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [← Nat.add_assoc, prefixSum, prefixSum, ih, Nat.add_assoc]

private theorem sameSum (f g : Nat → Nat) (m : Nat) (same : ∀ i, i < m → f i = g i) :
    prefixSum f m = prefixSum g m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [prefixSum, prefixSum, same m (by omega), ih (by intros; apply same; omega)]

/-- The low address selects the word. Every word appears exactly c
times, followed by background all the way to the upper boundary. -/
def replicated (a : Nat → Mark) (n c i : Nat) : Mark :=
  if i < c*n then a (i%n) else none

theorem copies (a : Nat → Mark) (n c : Nat) (z : Bool) :
    prefixSum (fun i => hit z (replicated a n c i)) (c*n) =
      c * prefixSum (fun i => hit z (a i)) n := by
  let f := fun i => hit z (a (i%n))
  refine Eq.trans (b := prefixSum f (c*n)) ?_ ?_
  · apply sameSum
    intro i hi
    simp [f, replicated, hi]
  induction c with
  | zero => simp [prefixSum]
  | succ c ih =>
    rw [Nat.succ_mul, Nat.succ_mul, splitSum, ih]
    apply congrArg (Nat.add _)
    apply sameSum
    intro i hi
    dsimp [f]
    rw [Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hi]

theorem population (w h n c : Nat) (hw : 4 ≤ w) (hh : 6 ≤ h)
    (z flip : Bool) (a : Nat → Mark) (fits : 4*(c*n) ≤ h) :
    prefixSum (fun y => prefixSum (fun x =>
      both z (cell w (replicated a n c) flip x y)) (2*w)) h =
      2 * (c * prefixSum (fun i => hit z (a i)) n) + (if z then 0 else 1) +
      (if flip then 0 else 1) := by
  have blank : ∀ i, c*n ≤ i → replicated a n c i = none := by
    intro i hi
    simp [replicated, Nat.not_lt_of_ge hi]
  rw [rectangle w h (c*n) hw hh z flip _ fits blank, copies]

#print axioms copies
#print axioms population
#print axioms rectangle

#print axioms remote
#print axioms across
#print axioms west
#print axioms east

end CellCheck
