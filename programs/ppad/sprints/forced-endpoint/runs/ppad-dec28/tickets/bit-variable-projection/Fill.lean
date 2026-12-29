import Std

namespace VariableProjection.Fill

-- On a root-to-leaf path, t levels in the sending word have filled.
-- t=0 at the central zero, t=j+1 at T_j(0), t>H elsewhere.
def value (p : Bool) (t j : Nat) := p && decide (j < t)
def marker (t j : Nat) := decide (j = t)

structure Pair (p : Bool) (H t : Nat) (x y : Nat → Bool) : Prop where
  root : y 0 = p
  children : ∀ j, j < H → y (j+1) = x j
  back : ∀ j, j ≤ H → x j = (y j && !marker t j)

variable {p : Bool} {H t : Nat} {x y : Nat → Bool}

theorem planned (p : Bool) (H t : Nat) :
    Pair p H t (value p t) (value p (t+1)) := by
  constructor
  · simp [value]
  · intro j _
    simp [value]
  · intro j _
    by_cases early : j < t
    · simp [value, marker, early, show j < t+1 by omega, show j ≠ t by omega]
    by_cases same : j = t
    · subst j
      simp [value, marker]
    simp [value, marker, early, same, show ¬j < t+1 by omega]

theorem exact (hp : Pair p H t x y) (j : Nat) (le : j ≤ H) :
    x j = value p t j ∧ y j = value p (t+1) j := by
  have correct := planned p H t
  induction j with
  | zero =>
    have hy := hp.root.trans correct.root.symm
    exact ⟨by rw [hp.back _ le, correct.back _ le, hy], hy⟩
  | succ i ih =>
    have lt : i < H := by omega
    have hy : y (i+1) = value p (t+1) (i+1) := by
      rw [hp.children i lt, correct.children i lt, (ih (by omega)).1]
    exact ⟨by rw [hp.back _ le, correct.back _ le, hy], hy⟩

theorem filled (hp : Pair p H t x y) (done : H < t) :
    x H = p ∧ y H = p := by
  rw [(exact hp H (Nat.le_refl _)).1, (exact hp H (Nat.le_refl _)).2]
  simp [value, done, show H < t+1 by omega]

-- For each gate used on this link, either the argument is zero on both
-- sides or the tree has filled. The values on opposite sides need not agree.
theorem substitute (hp : Pair p H t x y) (a b : Bool)
    (delay : t ≤ H → a = false ∧ b = false) :
    (a && x H) = (a && p) ∧ (b && y H) = (b && p) := by
  by_cases h : t ≤ H
  · simp [(delay h).1, (delay h).2]
  · obtain ⟨hx, hy⟩ := filled hp (by omega)
    simp [hx, hy]

-- The reciprocal equations hold on the idle loop, too.
theorem constant_pair (p : Bool) (H t : Nat) (h : H < t) :
    Pair p H t (fun _ => p) (fun _ => p) := by
  constructor
  · rfl
  · intros
    rfl
  · intro j le
    simp [marker, show j ≠ t by omega]

#print axioms planned
#print axioms exact
#print axioms filled
#print axioms substitute
#print axioms constant_pair
end VariableProjection.Fill
