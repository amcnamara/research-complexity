import Count

/-!
Relate weighted prefixes to consistent machine runs. Only the diagonal
is needed for this transfer. No constraint on arbitrary graph paths
and no test for table exhaustion are used.
-/

namespace FullRead.Machine
open Adaptive (Plan allowance)

variable {n k : ℕ} {S : Type} (M : Machine n S)

def isProbe (z : Input n) (t : ℕ) := (M.wire t (M.run z t)).isLeft

/-- Count table runs starting strictly after layer zero through layer t.
We use this function only for t strictly below the horizon. -/
def restarts (z : Input n) : ℕ → ℕ
  | 0 => 0
  | t+1 => restarts z t + if M.isProbe z t ∧ ¬ M.isProbe z (t+1) then 1 else 0

def limited (k : ℕ) : Prop :=
  ∀ (a : Addr n) (V : Table n), M.restarts (diag a V) (length n - 1) ≤ k

theorem counts_mono (z : Input n) {t u : ℕ} (le : t ≤ u) :
    M.reads z t ≤ M.reads z u ∧ M.restarts z t ≤ M.restarts z u := by
  induction u,le using Nat.le_induction with
  | base => exact ⟨le_rfl,le_rfl⟩
  | succ u _ ih => rw [reads,restarts]; omega

variable (a : Addr n) (V : Table n)

theorem frozen_probe {t u : ℕ} (time : t+u = length n) (pos : 0 < u) :
    (M.freezeTable V).marked (u,M.run (diag a V) t) = M.isProbe (diag a V) t := by
  simp only [Plan.marked,freezeTable,show length n - u = t by omega,isProbe]
  cases M.wire t (M.run (diag a V) t) <;> simp [pos]

theorem frozen_step {t u : ℕ} (time : t+(u+1) = length n) :
    (M.freezeTable V).edge (u+1) (M.run (diag a V) t)
      (diag a V (M.wire t (M.run (diag a V) t))) = M.run (diag a V) (t+1) := by
  rw [run]
  simp only [Plan.edge,freezeTable,show length n - (u+1) = t by omega]
  cases M.wire t (M.run (diag a V) t) <;> rfl

theorem path_price (t : ℕ) (lt : t < length n) :
    let z := diag a V
    (M.freezeTable V).Walk (length n) M.initial (n^2) (length n-t) (M.run z t)
      (M.reads z t + n^2*M.restarts z t) := by
  let z := diag a V
  let P := M.freezeTable V
  induction t with
  | zero => simp only [Nat.sub_zero,reads,restarts,run,Nat.mul_zero,Nat.add_zero]; exact .init
  | succ t ih =>
    let u := length n-(t+1)
    have time : t+(u+1) = length n := by unfold u; omega
    have pos : 0 < u := by unfold u; omega
    have pre := ih (by omega)
    dsimp only at pre ⊢
    rw [show length n-t = u+1 by omega] at pre
    have step := pre.step (z (M.wire t (M.run z t)))
    have charge : P.charge (u+1) (M.run z t) = if M.isProbe z t then 1 else 0 := by
      have e := M.frozen_probe a V time (Nat.succ_pos _)
      simp [Plan.marked] at e
      simp only [Plan.charge,z,P,e]
    have close : P.endsBlock u (M.run z t) (M.run z (t+1)) =
        if M.isProbe z t ∧ ¬ M.isProbe z (t+1) then 1 else 0 := by
      rw [Plan.endsBlock,M.frozen_probe a V time (Nat.succ_pos _),
        M.frozen_probe a V (t := t+1) (by omega) pos]
    rw [M.frozen_step a V time,Plan.price,charge,close] at step
    rw [reads,restarts,Nat.mul_add]
    unfold isProbe at step ⊢
    dsimp only [z,u] at step
    convert step using 1
    omega

theorem actual_test [DecidableEq S] (quota : M.budget) (cap : M.limited k)
    {u t : ℕ} (time : t+(u+1) = length n)
    (probe : ((M.freezeTable V).ask (u+1) (M.run (diag a V) t)).isSome) :
    (u+1,M.run (diag a V) t) ∈
      (M.freezeTable V).chosen (length n) M.initial (n^2) k ∧
    M.reads (diag a V) t < n^2 := by
  let z := diag a V
  have one : M.isProbe z t := by
    rw [← M.frozen_probe a V time (Nat.succ_pos _)]
    simp only [Plan.marked,decide_eq_true (Nat.succ_pos _),Bool.true_and]
    exact probe
  have more := (M.counts_mono z (t := t+1) (u := length n) (by omega)).1.trans (quota a V)
  unfold isProbe at one
  rw [reads,if_pos one] at more
  have le := (M.counts_mono z (t := t) (u := length n-1) (by omega)).2.trans (cap a V)
  have pre := M.path_price a V t (by omega)
  rw [show length n-t = u+1 by omega] at pre
  refine ⟨(M.freezeTable V).chosen_mem _ _ _ _ pre ?_ probe,more⟩
  have bound := Nat.mul_le_mul_left (n^2) le
  rw [allowance,Nat.mul_succ]
  unfold z at more bound
  omega

#print axioms path_price
#print axioms actual_test
end FullRead.Machine
