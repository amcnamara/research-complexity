import Std

namespace GridCheck

inductive C | zero | one | two deriving DecidableEq

open C

def edge : C → C → Int
  | zero, one => 1
  | one, zero => -1
  | _, _ => 0

def tri : C → C → C → Int
  | zero, one, two | one, two, zero | two, zero, one => 1
  | one, zero, two | zero, two, one | two, one, zero => -1
  | _, _, _ => 0

theorem triangle (a b c : C) :
    tri a b c = edge a b + edge b c + edge c a := by
  cases a <;> cases b <;> cases c <;> rfl

theorem flip (a b : C) : edge a b = - edge b a := by
  cases a <;> cases b <;> rfl

abbrev Board := Nat → Nat → C
variable (g : Board)

-- The diagonal runs from the first vertex to the opposite corner.
def lower (x y : Nat) := tri (g x y) (g (x+1) y) (g (x+1) (y+1))
def upper (x y : Nat) := tri (g x y) (g (x+1) (y+1)) (g x (y+1))
def east (x y : Nat) := edge (g x y) (g (x+1) y)
def down (x y : Nat) := edge (g x (y+1)) (g x y)

theorem cell (x y : Nat) :
    lower g x y + upper g x y =
      east g x y - east g x (y+1) + down g x y - down g (x+1) y := by
  unfold lower upper east down
  rw [triangle, triangle, flip (g (x+1) (y+1)) (g x y),
    flip (g (x+1) (y+1)) (g x (y+1)), flip (g (x+1) y) (g (x+1) (y+1))]
  omega

def add (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => add f n + f n

def row (w y : Nat) := add (fun x => lower g x y + upper g x y) w
def hor (w y : Nat) := add (fun x => east g x y) w
def ver (x h : Nat) := add (down g x) h
def rect (w h : Nat) := add (row g w) h

-- Translate the grid before applying these identities to a box.
theorem strip (w y : Nat) :
    row g w y = hor g w y - hor g w (y+1) + down g 0 y - down g w y := by
  unfold row hor
  induction w with
  | zero => simp [add]
  | succ w ih => simp only [add]; rw [cell]; omega

theorem boundary (w h : Nat) :
    rect g w h = hor g w 0 - hor g w h + ver g 0 h - ver g w h := by
  unfold rect ver
  induction h with
  | zero => simp [add]
  | succ h ih => simp only [add, strip]; omega

theorem sumZero (f : Nat → Int) (n : Nat) (hf : ∀ i, i < n → f i = 0) :
    add f n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [add, hf n (by omega), ih (fun i hi => hf _ (by omega)), Int.add_zero]

-- Right half in coordinates translated so column zero is the seam.
-- Its bottom left corner may have any label.
theorem right (w : Nat)
    (bottom : ∀ i, 0 < i → i ≤ w → g i 0 = two)
    (top : ∀ i, i ≤ w → g i w = two)
    (outside : ∀ j, j ≤ w → g w j = two) :
    rect g w w = ver g 0 w := by
  have twoR (a : C) : edge a two = 0 := by cases a <;> rfl
  have hb : hor g w 0 = 0 := by
    apply sumZero
    intro i hi
    unfold east
    rw [bottom (i+1) (by omega) (by omega), twoR]
  have ht : hor g w w = 0 := by
    apply sumZero
    intro i hi
    unfold east
    rw [top (i+1) (by omega), twoR]
  have ho : ver g w w = 0 := by
    apply sumZero
    intro i hi
    unfold down
    rw [outside i (by omega), twoR]
  rw [boundary, hb, ht, ho]
  omega


-- Conditions met by the constructed family. Vertices outside the
-- rectangle can be set to background, so no clipping is needed.
structure Shape (w s : Nat) : Prop where
  positive : 0 < w
  bottom : ∀ x, g x 0 = if x+1 = w then zero else if x = w then one else two
  first : g w 1 = two
  off : ∀ x y, x ≠ w → 0 < y → g x y = two
  high : ∀ y, s ≤ y → g w y = two

theorem lowerFormula {w s : Nat} (h : Shape g w s) (x y : Nat) :
    lower g x y = if x+1 = w then (if y = 0 then 1 else -down g w y) else 0 := by
  unfold lower down
  by_cases e : x+1 = w
  · rw [if_pos e, e]
    cases y with
    | zero =>
      rw [h.bottom, h.bottom, h.first, if_pos e, if_neg (by omega : w+1 ≠ w),
        if_pos (Eq.refl w), if_pos rfl]
      rfl
    | succ y =>
      rw [h.off x _ (by omega) (by omega), if_neg (by omega : y+1 ≠ 0)]
      cases g w (y+1) <;> cases g w (y+1+1) <;> rfl
  · rw [if_neg e, h.off _ (y+1) e (by omega)]
    cases y with
    | zero =>
      rw [h.bottom, h.bottom, if_neg e, if_neg e]
      by_cases z : x = w
      · rw [if_pos z, if_neg (by omega : x+1+1 ≠ w)]
        rfl
      · rw [if_neg z]
        split <;> rfl
    | succ y =>
      rw [h.off _ _ e (by omega)]
      cases g x (y+1) <;> rfl

theorem upperFormula {w s : Nat} (h : Shape g w s) (x y : Nat) :
    upper g x y = if x = w then down g w y else 0 := by
  unfold upper down
  by_cases e : x = w
  · subst x
    rw [if_pos rfl, h.off (w+1) _ (by omega) (by omega)]
    cases g w y <;> cases g w (y+1) <;> rfl
  · rw [if_neg e, h.off _ (y+1) e (by omega)]
    cases y with
    | zero =>
      have ht : g (x+1) 1 = two := by
        by_cases eq : x+1 = w
        · exact eq ▸ h.first
        · exact h.off _ _ eq (by omega)
      rw [ht]
      cases g x 0 <;> rfl
    | succ y =>
      rw [h.off _ _ e (by omega)]
      cases g (x+1) (y+1+1) <;> rfl

theorem anchor {w s : Nat} (h : Shape g w s) :
    lower g (w-1) 0 = 1 := by
  rw [lowerFormula g h, if_pos (Nat.sub_add_cancel h.positive)]
  rfl

theorem support {w s : Nat} (h : Shape g w s) (hs : 0 < s) (x y : Nat)
    (full : lower g x y ≠ 0 ∨ upper g x y ≠ 0) :
    (x+1 = w ∨ x = w) ∧ y < s := by
  rw [lowerFormula g h, upperFormula g h] at full
  constructor
  · by_cases e : x+1 = w
    · exact .inl e
    by_cases f : x = w
    · exact .inr f
    simp [e,f] at full
  · by_cases e : y < s
    · exact e
    have hd : down g w y = 0 := by
      rw [down, h.high _ (by omega), h.high _ (by omega)]
      rfl
    simp [hd,show y ≠ 0 by omega] at full

theorem boxes {w s t : Nat} (h : Shape g w s) (hs : 0 < s) (ht : 2 ≤ t)
    (hw : w = t*s) (x y : Nat) (full : lower g x y ≠ 0 ∨ upper g x y ≠ 0) :
    (x / s = t-1 ∨ x / s = t) ∧ y / s = 0 := by
  obtain ⟨hx,hy⟩ := support g h hs x y full
  refine ⟨?_,Nat.div_eq_of_lt hy⟩
  rcases hx with left | right
  · left
    apply Nat.div_eq_of_lt_le
    · have e := Nat.succ_mul (t-1) s
      rw [Nat.succ_eq_add_one, Nat.sub_add_cancel (by omega : 1 ≤ t)] at e
      omega
    · rw [Nat.sub_add_cancel (by omega : 1 ≤ t)]
      omega
  · right
    rw [right, hw, Nat.mul_div_cancel _ hs]

def atX (x : Nat) : Board := fun i j => g (x+i) j

theorem vertical (x i y : Nat) : ver (atX g x) i y = ver g (x+i) y := rfl

-- The two bottom boxes. Only the first has the exterior edge.
theorem pairSums {w s : Nat} (h : Shape g w s) (hs : 2 ≤ s) (hw : s ≤ w) :
    rect (atX g (w-s)) s s = 1 - ver g w s ∧
    rect (atX g w) s s = ver g w s := by
  have plain (x : Nat) (a : x+1 ≠ w) (b : x ≠ w) : g x 0 = two := by
    rw [h.bottom, if_neg a, if_neg b]
  have above (x : Nat) : g x s = two := by
    by_cases e : x = w
    · rw [e, h.high _ (by omega)]
    exact h.off x _ e (by omega)
  have e : w-s+s = w := by omega
  have lo : hor (atX g (w-s)) (s-1) 0 = 0 := by
    apply sumZero
    intro i hi
    unfold east atX
    rw [plain (w-s+i) (by omega) (by omega)]
    cases g (w-s+(i+1)) 0 <;> rfl
  have bot : hor (atX g (w-s)) s 0 = 1 := by
    have peel (f : Nat → Int) : add f s = add f (s-1) + f (s-1) := by
      have z : s-1+1 = s := by omega
      exact (congrArg (add f) z).symm
    unfold hor
    rw [peel]
    have last : east (atX g (w-s)) (s-1) 0 = 1 := by
      unfold east atX
      rw [h.bottom, h.bottom, if_pos (by omega : w-s+(s-1)+1 = w),
        if_neg (by omega : w-s+(s-1+1)+1 ≠ w), if_pos (by omega : w-s+(s-1+1) = w)]
      rfl
    rw [last]
    exact congrArg (fun z : Int => z + 1) lo
  have top : hor (atX g (w-s)) s s = 0 := by
    apply sumZero
    intro i hi
    unfold east atX
    rw [above, above]
    rfl
  have outside : ver g (w-s) s = 0 := by
    apply sumZero
    intro i hi
    unfold down
    rw [h.off (w-s) (i+1) (by omega) (by omega)]
    cases g (w-s) i <;> rfl
  constructor
  · rw [boundary, bot, top, vertical, vertical, e, Nat.add_zero, outside]
    omega
  · have r := right (atX g w) s
      (fun i hi _ => plain (w+i) (by omega) (by omega))
      (fun i _ => above (w+i))
      (fun j _ => by
        change g (w+s) j = _
        cases j with
        | zero => exact plain _ (by omega) (by omega)
        | succ j => exact h.off _ _ (by omega) (by omega))
    rw [r, vertical, Nat.add_zero]

#print axioms boxes
#print axioms pairSums

#print axioms triangle
#print axioms boundary
#print axioms right
#print axioms lowerFormula
#print axioms upperFormula
#print axioms anchor
#print axioms support

end GridCheck
