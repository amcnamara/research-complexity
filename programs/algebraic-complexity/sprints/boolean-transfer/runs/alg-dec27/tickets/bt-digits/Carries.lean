/- Support of the ordered correction operators in lift.md.
Each letter is its multiplicity before carries. Each branch skips
(skip), retains (stay), or propagates (send) a correction. -/
namespace DigitCarry

inductive Step where
  | skip
  | stay
  | send

def actual : List Nat → Nat → Nat
  | [], _ => 0
  | a :: xs, u => if a + u ≥ 2 then 1 + actual xs 1 else actual xs 0

/-- Number of nonidentity operators picked in a branch that survives. -/
inductive Survives : List Nat → Nat → List Step → Nat → Prop
  | nil (u : Nat) : Survives [] u [] 0
  | skip {a u xs ss n} : Survives xs 0 ss n → Survives (a :: xs) u (.skip :: ss) n
  | stay {a u xs ss n} : a + u ≥ 2 → Survives xs 0 ss n →
      Survives (a :: xs) u (.stay :: ss) (n + 1)
  | send {a u xs ss n} : a + u ≥ 2 → Survives xs 1 ss n →
      Survives (a :: xs) u (.send :: ss) (n + 1)

theorem selected_le_actual {xs : List Nat} {ss : List Step} {u n : Nat} (h : Survives xs u ss n)
    (v : Nat) (hu : u ≤ v) : n ≤ actual xs v := by
  induction h generalizing v with
  | nil => simp [actual]
  | skip _ ih =>
    rw [actual]
    split
    · have := ih 1 (by decide)
      omega
    · exact ih 0 (by decide)
  | stay he _ ih =>
    rw [actual, if_pos (by omega)]
    have := ih 1 (by decide)
    omega
  | send he _ ih =>
    rw [actual, if_pos (by omega)]
    have := ih 1 (by decide)
    omega

#print axioms DigitCarry.selected_le_actual
end DigitCarry
