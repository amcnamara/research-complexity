import Interval

namespace BandGlue
open Interval

/-- Distinct attained rows are in increasing order, indexed from 0 to n.
    On this interface every initial wire is constant or an upper suffix. -/
def rowCuts (n : Nat) : Store (Fin (n+1)) :=
  fun w => ∀ i j, i.val ≤ j.val → w i → w j

def drops (y : Nat → Bool) : Nat → Nat
  | 0 => 0
  | i+1 => drops y i + if y i && !(y (i+1)) then 1 else 0

def score (y : Nat → Bool) (i : Nat) := 2 * drops y i + (y i).toNat

theorem order (y : Nat → Bool) {i j : Nat} (le : i ≤ j) :
    drops y i ≤ drops y j ∧ score y i ≤ score y j := by
  induction j with
  | zero =>
    have : i = 0 := by omega
    subst i; exact ⟨Nat.le_refl _, Nat.le_refl _⟩
  | succ j ih =>
    by_cases eq : i = j+1
    · subst i; exact ⟨Nat.le_refl _, Nat.le_refl _⟩
    obtain ⟨lh, sh⟩ := ih (by omega)
    unfold score at sh ⊢
    rw [drops]
    cases e : y j <;> cases f : y (j+1) <;>
      simp [e, f, Bool.toNat] at sh ⊢ <;> omega

/-- Minimum NOT count measured in the ordered interface, allowing any
    downstream DAG. The input chain here consists of the cut vectors. -/
theorem necessary {n s p : Nat} {B : Store (Fin (n+1))} (y : Nat → Bool)
    (b : Build (rowCuts n) B s p) (out : B (fun i => y i.val = true)) :
    drops y n + 1 ≤ 2^p := by
  obtain ⟨r, bound, mono⟩ := transcript b
  have aux : ∀ j, ∀ hj : j ≤ n, drops y j ≤ r ⟨j, by omega⟩ := by
    intro j
    induction j with
    | zero => exact fun _ => Nat.zero_le _
    | succ j ih =>
      intro hj
      let a : Fin (n+1) := ⟨j, by omega⟩
      let c : Fin (n+1) := ⟨j+1, by omega⟩
      have prev : drops y j ≤ r a := ih (by omega)
      have inc : Inc (rowCuts n) a c := fun _ w => w _ _ (Nat.le_succ _)
      obtain ⟨le, same⟩ := mono _ _ inc
      have transfer : r a = r c → y j = true → y (j+1) = true :=
        fun eq => same eq out
      change drops y (j+1) ≤ r c
      rw [drops]
      cases e : y j <;> cases f : y (j+1) <;>
        simp [e, f] at transfer ⊢ <;> omega
  have h := aux n (Nat.le_refl _)
  exact Nat.lt_of_le_of_lt h (bound _)

/-- The compressed even and odd tests are upper suffixes. Apply the
    pinned pair decoder on the rank equal to the preceding drop count. -/
theorem sufficient (n p : Nat) (y : Nat → Bool) (fits : drops y n + 1 ≤ 2^p) :
    ∃ B q, Build (rowCuts n) B (5 * (drops y n + 1) - 4) q ∧ q ≤ p ∧
      B (fun i => y i.val = true) := by
  let r : Fin (n+1) → Nat := fun i => drops y i.val
  let d : Nat → Wire (Fin (n+1)) := fun a i => 2*a+1 ≤ score y i.val
  have range : ∀ i, r i < drops y n + 1 := fun i =>
    Nat.lt_succ_of_le (order y (Nat.le_of_lt_succ i.isLt)).1
  have even : Cuts (rowCuts n) r (drops y n+1) :=
    fun _ _ _ _ _ le h => Nat.le_trans h (order y le).1
  have odd : ∀ i < drops y n+1, rowCuts n (d i) :=
    fun _ _ _ _ le h => Nat.le_trans h (order y le).2
  have live : rowCuts n (fun _ => True) := fun _ _ _ h => h
  obtain ⟨B, q, gates, hp, out⟩ :=
    select _ live p r (by omega) fits range even d odd
  have eq : (fun i => True ∧ d (r i) i) = (fun i => y i.val = true) := by
    funext i
    apply propext
    dsimp [r, d, score]
    cases y i.val <;> simp [Bool.toNat] <;> omega
  rw [eq] at out
  exact ⟨B, q, gates, hp, out⟩

/-- A clipped comparison is made only on the block where its source is
    correct. Below and above it both arbitrary local outputs are harmless. -/
theorem clip {w a b : Nat} (test localBit : Prop)
    (ok : a ≤ w → w ≤ b → (test ↔ localBit)) :
    (b < w ∨ (a ≤ w ∧ test)) ↔ (b < w ∨ (a ≤ w ∧ w ≤ b ∧ localBit)) := by
  by_cases hi : b < w
  · simp [hi]
  by_cases lo : a ≤ w
  · have le : w ≤ b := by omega
    simp [hi, lo, le, ok lo le]
  · have h : w ≤ b := by omega
    simp [hi, lo, h]

#print axioms necessary
#print axioms sufficient
#print axioms clip

end BandGlue
