import Std

namespace Shift

/- Same progress lemma as the earlier repeat proof, but with the
   final witness as a fixed lower set at *each* live node. -/
theorem progress (m l u w q a : Nat) (data : q ≤ w)
    (small : m ≤ l+u → m ≤ l+a)
    (debit : l+u < m → u + min (w-q) (m-u-l) ≤ a) :
    (m+1 ≤ l+(a+1) ∨ w+u+1 ≤ q+(a+1)) ∧
    (m ≤ l+u → m+1 ≤ l+(a+1)) := by omega

theorem terminal (m r l : Nat) (w u : Nat → Nat)
    (root : m ≤ w 0 + u 0)
    (last : w (r+1) + u (r+1) ≤ m+r)
    (step : ∀ i, i ≤ r → (m+1 ≤ l+u (i+1) ∨
                            w i + u i + 1 ≤ w (i+1) + u (i+1)) ∧
                          (m ≤ l+u i → m+1 ≤ l+u (i+1))) :
    m+1 ≤ l + u (r+1) := by
  have bound (j : Nat) (hle : j ≤ r+1) :
      m+1 ≤ l+u j ∨ m+j ≤ w j + u j := by
    induction j with
    | zero => right; omega
    | succ i ih =>
      have hs := step i (by omega)
      have hi := ih (by omega)
      omega
  have b := bound (r+1) (by omega)
  omega

theorem virtualGap (m r l v up un : Nat) (inside : v+un ≤ m+r)
    (order : up ≤ un) (hit : m+1 ≤ l+up) :
    v+1 ≤ l+r := by omega

/- At all corresponding earlier stages the new word is below the old
   one. Later the trace may continue, but data only decrease. -/
theorem comparePaths {α : Type} (le : α → α → Prop)
    (f : α → α) (mono : ∀ x y, le x y → le (f x) (f y))
    (x y : Nat → α) (root : le (x 0) (y 0))
    (stepX : ∀ i, x (i+1) = f (x i)) (stepY : ∀ i, y (i+1) = f (y i)) :
    ∀ i, le (x i) (y i) := by
  intro i
  induction i with
  | zero => exact root
  | succ i ih =>
    rw [stepX, stepY]
    exact mono _ _ ih

theorem commonLoss {α : Type} (earlier later : Bool → α → Prop) (i : α)
    (fixedStart : earlier true i ↔ earlier false i)
    (fixedEnd : later true i ↔ later false i) :
    (earlier true i ∧ ¬later true i) ↔ (earlier false i ∧ ¬later false i) := by
  rw [fixedStart, fixedEnd]

theorem mixed {α β : Type} (W X : α → Prop) (v : β → α → Prop)
    (contains : ∀ j i, W i → v j i) (below : ∀ j i, v j i → X i)
    (choice : α → β) :
    (∀ i, W i → v (choice i) i) ∧ (∀ i, v (choice i) i → X i) :=
  ⟨fun i => contains _ i, fun i => below _ i⟩

#print axioms progress
#print axioms terminal
#print axioms virtualGap
#print axioms comparePaths
#print axioms commonLoss
#print axioms mixed
end Shift
