import Std

/-!
Local facts for a bank lookup. Coordinates are relative to the data center.
A guard is at distance 4 on either side. The center itself may be nonblank.
-/
namespace Bank

def sign (s : Int) : Int := if s < 0 then -1 else 1
def mark (s : Int) : Int := 4 * sign s
def offset (s guess : Int) := s + (mark guess - guess)

theorem guardCheck {s guess : Int}
    (hs : -1 ≤ s ∧ s ≤ 1) (hg : -1 ≤ guess ∧ guess ≤ 1) :
    let p := offset s guess;
    -5 ≤ p ∧ p ≤ 5 ∧ p ≠ 0 ∧ ((p = -4 ∨ p = 4) ↔ guess = s) := by
  dsimp [offset, mark, sign]
  split <;> omega

-- An idle tape points two steps from its center on the cleared side.
-- Dummy deposits can move it either way by one.
theorem safeDummy (s e : Int) (he : e = 1 ∨ e = -1) :
    let p := 2 * sign s + e
    p ≠ 0 ∧ -3 ≤ p ∧ p ≤ 3 := by
  dsimp [sign]
  split <;> omega

-- Margins of the interval [0,T]. Deposit numbers start at one.
def slot (j : Int) := 16*j-8
def center (j T s : Int) := if s < 0 then T-8 else slot j

theorem slack {K T j s : Int} (hj : 1 ≤ j ∧ j ≤ K) (ht : 16*K+32 ≤ T) :
    let target := center j T s
    0 ≤ target-5 ∧ target+5 ≤ T ∧
    (∀ i : Int, 1 ≤ i → i < j → slot i < target-5) ∧
    (s < 0 → T-16 < target-5) ∧
    (0 ≤ s → target+5 < 16*K) ∧
    16*K ≤ T-16 := by
  dsimp [center, slot]
  split <;> refine ⟨by omega, by omega, ?_, ?_, ?_, by omega⟩ <;> intros <;> omega

-- Two children can each leave a high-symbol set and an unisolated set.
theorem merge {u v a b c d : Nat} (h : u ≤ 2*v)
    (ha : a ≤ u) (hb : b ≤ u) (hc : c ≤ u) (hd : d ≤ u) :
    a+b+c+d ≤ 16*v := by omega

-- In chronological order, a deposit's tag is its symbol. In the given
-- reverse order, the first mask meeting a tape gives its final read.
structure Event (I : Type) where
  selected : I → Bool
  value : Nat

def onTape {I : Type} (i : I) (u : Nat) (e : Event I) :=
  if e.selected i then e.value else u

theorem lastValue {I : Type} (i : I) (initial : Nat) (rev : List (Event I)) :
    rev.reverse.foldl (onTape i) initial =
      match rev.find? (fun e => e.selected i) with
      | some e => e.value
      | none => initial := by
  induction rev with
  | nil => rfl
  | cons e l ih =>
    cases he : e.selected i <;>
      simp [List.reverse_cons, List.foldl_append, List.find?, onTape, he] at ih ⊢
    exact ih

#print axioms guardCheck
#print axioms safeDummy
#print axioms slack
#print axioms merge
#print axioms lastValue
end Bank
