import Std

namespace Region.Extension

/-- A forest of partial guesses. The node's two masses are evaluated
    at the real inclusion rate and at the higher cover rate. Scale
    both by one common denominator. -/
inductive Forest where
  | nil
  | cons (low high depth : Nat) (next rest : Forest)
open Forest

def roots : Forest → Nat
  | nil => 0
  | cons _ w _ _ rest => w + roots rest

def ok (h : Nat) : Forest → Prop
  | nil => True
  | cons p w d sub rest =>
    h^d*p ≤ w ∧ 2*roots sub ≤ w ∧ ok h sub ∧ ok h rest

def mass (cut : Nat) : Forest → Nat
  | nil => 0
  | cons p _ d sub rest =>
    (if cut ≤ d then p else 0) + mass cut sub + mass cut rest

/-- Includes every intermediate node in the tail, even if it has
    several children with overlapping possible events. -/
theorem charge (h cut : Nat) (positive : 1 ≤ h) (f : Forest) (good : ok h f) :
    h^cut * mass cut f ≤ 2*roots f := by
  induction f with
  | nil => simp [mass,roots]
  | cons p w d sub rest ih ir =>
    obtain ⟨weigh,cheap,g1,g2⟩ := good
    have a := ih g1
    have b := ir g2
    have part : h^cut * (if cut ≤ d then p else 0) ≤ w := by
      split
      · next le =>
        have mono := Nat.pow_le_pow_right positive le
        exact Nat.le_trans (Nat.mul_le_mul_right p mono) weigh
      · simp
    simp only [mass, roots, Nat.mul_add]
    omega

variable {I : Type}

/-- If the restricted tree is correct on a point and on each
    changed block, its path must hit every such block. -/
theorem hit (x : I → Bool) (pass : (I → Bool) → Prop)
    (path : List I) (correct : ∀ y, (∀ i ∈ path, x i = y i) → pass y)
    (block : I → Prop) (y : I → Bool)
    (changed : ∀ i, ¬ block i → x i = y i) (fails : ¬ pass y) :
    ∃ i ∈ path, block i := by
  apply Classical.byContradiction
  intro none
  exact fails (correct y (fun i mem => changed i (fun yes => none ⟨i, mem, yes⟩)))

/-- A wrong retained column forces an extension in the true
    unguessed positions, even if the test is not monotone. -/
theorem next (fail : (I → Prop) → Prop) (children : (I → Prop) → Prop)
    (cover : ∀ s, fail s → ∃ a, children a ∧ ∀ i, a i → s i)
    (hidden : I → Prop) (witness : ∃ s, fail s ∧ ∀ i, s i → hidden i) :
    ∃ a, children a ∧ ∀ i, a i → hidden i := by
  obtain ⟨s, hs, ok⟩ := witness
  obtain ⟨a, ha, sub⟩ := cover s hs
  exact ⟨a,ha,fun i mem => ok i (sub i mem)⟩

#print axioms charge
#print axioms hit
#print axioms next
end Region.Extension
