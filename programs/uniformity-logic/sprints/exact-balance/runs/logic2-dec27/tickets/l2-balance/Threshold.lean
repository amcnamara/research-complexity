import Std

/- S a m means a positive square areas totaling m.
   Can is the integer criterion after extraction, with x = n/2.
   The graph equivalence, clock and supply of representations are external. -/
namespace Tolerance

def Can (S : Nat → Nat → Prop) (c x D : Nat) : Prop :=
  ∃ m a j r : Nat, S a m ∧ 0 < a ∧ 0 < j ∧ r ≠ 1 ∧
    2*x + a = 2*(c*m) + j + r ∧
    j + r + a ≤ 2*(D + (if j = 1 then 1 else 0))

def Few (S : Nat → Nat → Prop) (k limit : Nat) : Prop :=
  ∃ a, S a k ∧ 0 < a ∧ a ≤ limit

variable {S : Nat → Nat → Prop} {c k h u D : Nat}

/-- Pad a representation on the left of the requested size. The
    two-square case at u = 0 requires two isolates. -/
theorem fromLeft {L : Nat} (few : Few S k L) (money : u + L ≤ D + 1)
    (two : 2 ≤ D) : Can S c (c*k+u) D := by
  obtain ⟨a, adm, pos, bound⟩ := few
  by_cases one : 2*u + a = 2
  · exact ⟨k, a, 2, 0, adm, pos, by decide, by decide, by omega, by simp; omega⟩
  · exact ⟨k, a, 1, 2*u+a-1, adm, pos, by decide, by omega, by omega,
      by simp; omega⟩

/-- Use a representation one cell area to the right. Short offsets
    can use seven summands. Longer offsets take exactly 2t+1. -/
theorem fromRight (cost : c = 2*h+1) (room : 5 ≤ h) (fit : h ≤ u) (last : u < c)
    (pay : h+1 ≤ D)
    (supply : ∀ a, 7 ≤ a → a ≤ 2*h+3 → S a (k+1)) :
    Can S c (c*k+u) D := by
  by_cases small : c-u ≤ 2
  · refine ⟨k+1, 7, 1, 6-2*(c-u), supply 7 (by decide) (by omega),
      by decide, by decide, by omega, ?_, ?_⟩
    · rw [Nat.mul_succ]
      omega
    · simp
      omega
  · refine ⟨k+1, 2*(c-u)+1, 1, 0, supply _ (by omega) (by omega),
      by omega, by decide, by decide, ?_, ?_⟩
    · rw [Nat.mul_succ]
      omega
    · simp
      omega

/-- At the one remaining residue, no other cell count is affordable. -/
theorem onlyThree (cost : c = 2*h+1) (room : 5 ≤ h) (residue : u+1 = h)
    (yes : Can S c (c*k+u) (h+1)) : Few S k 3 := by
  obtain ⟨m,a,j,r,adm,ha,hj,_,sz,budget⟩ := yes
  have bound : j + r + a ≤ 2*(h+2) := by split at budget <;> omega
  have mk : m = k := by
    rcases Nat.lt_trichotomy m k with lt | eq | gt
    · have le := Nat.mul_le_mul_left c (show m+1 ≤ k from lt)
      rw [Nat.mul_succ] at le
      omega
    · exact eq
    · have le := Nat.mul_le_mul_left c (show k+1 ≤ m from gt)
      rw [Nat.mul_succ] at le
      omega
  subst m
  exact ⟨a, adm, ha, by omega⟩

theorem middle (cost : c = 2*h+1) (room : 5 ≤ h) (last : u < c)
    (four : Few S k 4) (supply : ∀ a, 7 ≤ a → a ≤ 2*h+3 → S a (k+1)) :
    Can S c (c*k+u) (h+1) ↔ u+1 ≠ h ∨ Few S k 3 := by
  constructor
  · intro yes
    by_cases eq : u+1 = h
    · exact Or.inr (onlyThree cost room eq yes)
    · exact Or.inl eq
  · intro cases
    by_cases fit : h ≤ u
    · exact fromRight cost room fit last (by omega) supply
    · rcases cases with neq | three
      · exact fromLeft four (by omega) (by omega)
      · exact fromLeft three (by omega) (by omega)

theorem allSizes (cost : c = 2*h+1) (room : 5 ≤ h) (last : u < c) (pay : h+2 ≤ D)
    (four : Few S k 4) (supply : ∀ a, 7 ≤ a → a ≤ 2*h+3 → S a (k+1)) :
    Can S c (c*k+u) D := by
  by_cases fit : h ≤ u
  · exact fromRight cost room fit last (by omega) supply
  · exact fromLeft four (by omega) (by omega)

/-- Repeated summands are allowed. 25 is both one area and the sum
    of two areas. Choosing three copies compensates for zero coordinates
    after a four-square representation. -/
theorem fill {a M : Nat}
    (four : ∀ x, 0 < x → Few S x 4)
    (add : ∀ {i j x y}, S i x → S j y → S (i+j) (x+y))
    (unit : S 1 1) (sq : S 1 25) (pair : S 2 25)
    (lo : 7 ≤ a) (large : a+69 ≤ M) : S a M := by
  have base : ∀ x, 76 ≤ x → S 7 x := by
    intro x hx
    obtain ⟨l, rep, pos, lim⟩ := four (x-75) (by omega)
    have gap : S (7-l) 75 := by
      have options : l = 1 ∨ l = 2 ∨ l = 3 ∨ l = 4 := by omega
      rcases options with rfl | rfl | rfl | rfl
      · exact add pair (add pair pair)
      · exact add sq (add pair pair)
      · exact add sq (add sq pair)
      · exact add sq (add sq sq)
    have join := add gap rep
    rw [show 7-l+l = 7 by omega, show 75+(x-75) = x by omega] at join
    exact join
  obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le lo
  clear lo
  induction t generalizing M with
  | zero => exact base M (by omega)
  | succ t ih =>
    have join := add (ih (M := M-1) (by omega)) unit
    rw [show M-1+1 = M by omega] at join
    exact join

/-- Given the available-area facts, classify every later positive
    input at the transition allowance and above. -/
theorem transition (cost : c = 2*h+1) (room : 5 ≤ h) (last : u < c)
    (start : 2*h+71 ≤ k)
    (four : ∀ x, 0 < x → Few S x 4)
    (add : ∀ {i j x y}, S i x → S j y → S (i+j) (x+y))
    (unit : S 1 1) (sq : S 1 25) (pair : S 2 25) :
    (Can S c (c*k+u) (h+1) ↔ u+1 ≠ h ∨ Few S k 3) ∧
    (∀ D, h+2 ≤ D → Can S c (c*k+u) D) := by
  have supply : ∀ a, 7 ≤ a → a ≤ 2*h+3 → S a (k+1) := by
    intro a lo hi
    exact fill four add unit sq pair lo (by omega)
  have pos := four k (by omega)
  exact ⟨middle cost room last pos supply,
    fun _ pay => allSizes cost room last pay pos supply⟩

#print axioms fill
#print axioms transition
#print axioms fromLeft
#print axioms fromRight
#print axioms onlyThree
#print axioms middle
#print axioms allSizes
end Tolerance
