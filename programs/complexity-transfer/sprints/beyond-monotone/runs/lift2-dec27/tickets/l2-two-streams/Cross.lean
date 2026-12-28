/- The two digit streams are reliable through their first equal pair.
   No condition on the remaining gates after a decision. -/
namespace Crossing

structure Cell where
  x : Bool
  y : Bool
  c : Bool
  b : Bool

def readNum (f : Cell → Bool) : List Cell → Nat
  | [] => 0
  | u :: us => (if f u then 2 ^ us.length else 0) + readNum f us

def through : List Cell → Prop
  | [] => True
  | u :: us => u.c = u.x ∧ u.b = u.y ∧ (u.x ≠ u.y → through us)

def gate : List Cell → Bool
  | [] => false
  | u :: us => (u.c && u.b) || ((u.c || u.b) && gate us)

theorem below (f : Cell → Bool) (us : List Cell) :
    readNum f us < 2 ^ us.length := by
  induction us with
  | nil => simp [readNum]
  | cons u us ih =>
    rw [readNum, List.length_cons, Nat.pow_succ]
    split <;> omega

theorem compare (us : List Cell) (h : through us) :
    gate us = true ↔ 2 ^ us.length ≤ readNum Cell.x us + readNum Cell.y us := by
  induction us with
  | nil => decide
  | cons u us ih =>
    obtain ⟨hc,hb,ht⟩ := h
    have hx := below Cell.x us
    have hy := below Cell.y us
    rw [gate, hc, hb, List.length_cons, Nat.pow_succ, readNum, readNum]
    by_cases e : u.x = u.y
    · rw [e]
      cases u.y <;> simp <;> omega
    · have r := ih (ht e)
      cases a : u.x <;> cases b : u.y <;> simp_all <;> omega

theorem replay (us : List Cell) (h : through us)
    (tie : readNum Cell.x us + readNum Cell.y us + 1 = 2 ^ us.length) :
    ∀ u ∈ us, u.c = u.x ∧ u.b = !u.x := by
  induction us with
  | nil => simp
  | cons u us ih =>
    obtain ⟨hc,hb,ht⟩ := h
    have hx := below Cell.x us
    have hy := below Cell.y us
    rw [List.length_cons, Nat.pow_succ, readNum, readNum] at tie
    have fact : u.x ≠ u.y ∧ readNum Cell.x us + readNum Cell.y us + 1 = 2 ^ us.length := by
      cases a : u.x <;> cases b : u.y <;> simp [a,b] at tie ⊢ <;> omega
    intro v hv
    rcases List.mem_cons.mp hv with hv | hv
    · subst v
      refine ⟨hc, ?_⟩
      rw [hb]
      have ne := fact.1
      cases a : u.x <;> cases b : u.y <;> simp [a,b] at ne ⊢
    · exact ih (ht fact.1) fact.2 v hv

def clipped (n q a : Nat) := min (n-1) (n+q-a)

theorem clip (n p q a : Nat) (hp : p < n) :
    a ≤ p+q ↔ a ≤ q ∨ n ≤ p + clipped n q a := by
  unfold clipped
  omega

theorem digit (n q a lo mid : Nat) (hm : 0 < mid) (hi : lo+mid < n) :
    lo+mid ≤ clipped n q a ↔ a+lo+mid ≤ n+q := by
  unfold clipped
  omega

theorem final_query (n p q : Nat) (hp : p < n) :
    p + clipped n q (p+q+1) + 1 = n := by
  unfold clipped
  omega

#print axioms below
#print axioms compare
#print axioms replay
#print axioms clip
#print axioms digit
#print axioms final_query
end Crossing
