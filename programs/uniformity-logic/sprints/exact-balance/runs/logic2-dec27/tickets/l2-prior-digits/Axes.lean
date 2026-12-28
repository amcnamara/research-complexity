import Std

/- Compare two complete-block arrays on an m by m square, after fixing
the common corner and the two axis words. Values outside it are immaterial. -/
namespace PriorAxes

variable {α : Type} {m : Nat} {fits : α → α → α → Prop}

def Inside (fits : α → α → α → Prop) (m : Nat) (a : Nat → Nat → α) : Prop :=
  ∀ i j, i + 1 < m → j + 1 < m →
    fits (a i (j + 1)) (a (i + 1) j) (a (i + 1) (j + 1))

theorem forced
    (det : ∀ w n s t, fits w n s → fits w n t → s = t)
    {a b : Nat → Nat → α} (ha : Inside fits m a) (hb : Inside fits m b)
    (firstRow : ∀ i, i < m → a i 0 = b i 0)
    (firstCol : ∀ j, j < m → a 0 j = b 0 j) :
    ∀ j, j < m → ∀ i, i < m → a i j = b i j := by
  intro j
  induction j with
  | zero => exact fun _ => firstRow
  | succ j row =>
    intro hj i
    induction i with
    | zero => exact fun _ => firstCol _ hj
    | succ i col =>
      intro hi
      have h := ha i j hi hj
      rw [col (by omega), row (by omega) _ hi] at h
      exact det _ _ _ _ h (hb i j hi hj)

#print axioms forced

end PriorAxes
