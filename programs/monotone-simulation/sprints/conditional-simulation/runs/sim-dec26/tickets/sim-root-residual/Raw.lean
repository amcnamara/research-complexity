import Std

namespace RawProjection

theorem spare (outside root core etaLoss : Nat)
    (kept : root ≤ outside + core + etaLoss)
    (fraction : 2 * etaLoss ≤ root) :
    root ≤ 2 * (outside + core) := by omega

theorem residual (total heavy light observed : Nat)
    (parts : total = heavy + light)
    (onlyLight : observed ≤ light) :
    heavy ≤ total-observed := by omega

theorem counts (l f heavy extra cheap : Nat) (fit : f ≤ l)
    (size : heavy = f + extra) :
    l - f + heavy + cheap = l + (extra + cheap) := by omega

theorem outsideDistance (inside outside original bound : Nat)
    (same : inside = 0) (add : original = inside + outside)
    (far : bound < original) : bound < outside := by omega

def total (sizes : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => total sizes n + sizes n

theorem smallCover (blocks rows k : Nat) (sizes : Nat → Nat)
    (covered : rows ≤ total sizes blocks)
    (large : blocks * k < rows) : ∃ i, i < blocks ∧ k < sizes i := by
  apply Classical.byContradiction
  intro no
  have aux : ∀ n, n ≤ blocks → total sizes n ≤ n * k := by
    intro n
    induction n with
    | zero => simp [total]
    | succ n ih =>
      intro h
      have up : sizes n ≤ k := Nat.le_of_not_lt (fun bad => no ⟨n,h,bad⟩)
      rw [total, Nat.succ_mul]
      exact Nat.add_le_add (ih (Nat.le_of_succ_le h)) up
  exact Nat.not_lt_of_ge (Nat.le_trans covered (aux blocks (Nat.le_refl _))) large

theorem commonChoice {X V : Type} (sub : V → X → Prop)
    (z : V) (good : X → Prop) (allOffer : ∀ x, good x → sub z x)
    (w : X) (ok : good w) : ∃ x, good x ∧ sub z x :=
  ⟨w,ok,allOffer w ok⟩

#print axioms spare
#print axioms residual
#print axioms counts
#print axioms outsideDistance
#print axioms smallCover
#print axioms commonChoice
end RawProjection
