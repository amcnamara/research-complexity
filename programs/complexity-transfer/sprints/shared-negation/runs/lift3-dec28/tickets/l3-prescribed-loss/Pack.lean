import Layout
import Mathlib.Data.Nat.Find

namespace PrescribedLoss
open Finset

def inside (A : Finset ℕ) (dest : ℕ → ℕ) (a b : ℕ) :=
  A.filter (fun i => a ≤ i ∧ dest i < b)

def arcs (A : Finset ℕ) (dest : ℕ → ℕ) (i j : ℕ) := i ∈ A ∧ j = dest i

/-- A product of factors 1 + number of pairs in a block. An initial
prefix may be skipped. Gaps can be taken as blocks with factors ≥ 1. -/
inductive Pack (A : Finset ℕ) (dest : ℕ → ℕ) : ℕ → ℕ → Prop where
  | base (p) : Pack A dest p 1
  | step {a b v} (old : Pack A dest a v) (lt : a < b) :
      Pack A dest b (v * ((inside A dest a b).card + 1))

namespace Pack
variable {A : Finset ℕ} {dest : ℕ → ℕ} {k v : ℕ}

theorem finite (p : Pack A dest k v) : v ≤ (A.card + 1)^k := by
  induction p with
  | base n => exact Nat.one_le_pow _ _ (by omega)
  | @step a b x old lt h =>
    have sub : (inside A dest a b).card ≤ A.card := card_le_card (filter_subset _ _)
    calc
      _ ≤ (A.card+1)^a * (A.card+1) := Nat.mul_le_mul h (by omega)
      _ = (A.card+1)^(a+1) := (pow_succ _ _).symm
      _ ≤ _ := pow_le_pow_right₀ (by omega) lt

open scoped Classical in
noncomputable def best (A : Finset ℕ) (dest : ℕ → ℕ) (p : ℕ) :=
  Nat.findGreatest (Pack A dest p) ((A.card+1)^p)

theorem attains (A : Finset ℕ) (dest : ℕ → ℕ) (p : ℕ) :
    Pack A dest p (best A dest p) := by
  classical
  exact Nat.findGreatest_spec (base (A := A) (dest := dest) p).finite (base p)

theorem dominated (p : Pack A dest k v) : v ≤ best A dest k := by
  classical
  exact Nat.le_findGreatest p.finite p

theorem append (A : Finset ℕ) (dest : ℕ → ℕ) {a b : ℕ} (lt : a < b) :
    best A dest a * ((inside A dest a b).card+1) ≤ best A dest b :=
  ((attains A dest a).step lt).dominated

theorem monoBest (A : Finset ℕ) (dest : ℕ → ℕ) : Monotone (best A dest) := by
  intro a b le
  rcases eq_or_lt_of_le le with eq|lt
  · rw [eq]
  · exact (Nat.le_mul_of_pos_right _ (Nat.succ_pos _)).trans (append A dest lt)

noncomputable def time (A : Finset ℕ) (dest : ℕ → ℕ) (p : ℕ) :=
  Nat.log 2 (best A dest p)

theorem lowerPow (A : Finset ℕ) (dest : ℕ → ℕ) (p : ℕ) :
    2^(time A dest p) ≤ best A dest p :=
  Nat.pow_log_le_self 2 (Nat.ne_of_gt (base p).dominated)

theorem monoTime (A : Finset ℕ) (dest : ℕ → ℕ) : Monotone (time A dest) :=
  fun _ _ le => Nat.log_mono_right (monoBest A dest le)

theorem localMass (pair : ∀ i ∈ A, i < dest i ∧ dest i < k ∧ dest i ∉ A)
    (a b : ℕ) (ab : a ≤ b) :
    (inside A dest a b).card + 1 < 2^(time A dest b - time A dest a + 1) := by
  rcases eq_or_lt_of_le ab with eq|lt
  · subst b
    have nil : inside A dest a a = ∅ := by
      apply not_nonempty_iff_eq_empty.mp
      rintro ⟨i,hi⟩
      obtain ⟨m,l,h⟩ := mem_filter.mp hi
      have := (pair i m).1
      omega
    rw [nil,card_empty,Nat.sub_self]
    decide
  have mo := monoTime A dest ab
  apply Nat.lt_of_mul_lt_mul_left
  calc
    2^(time A dest a) * ((inside A dest a b).card+1) ≤ best A dest b :=
      (Nat.mul_le_mul_right _ (lowerPow A dest a)).trans (append A dest lt)
    _ < 2^(time A dest b + 1) := Nat.lt_pow_succ_log_self (by decide) _
    _ = 2^(time A dest a) * 2^(time A dest b - time A dest a + 1) := by
      rw [← pow_add,show time A dest a + (time A dest b - time A dest a + 1) =
                          time A dest b + 1 by omega]

/-- No given coloring, layout, interval budget or packing assumption.
Even repeated ends are allowed if no end is a start. -/
theorem largeList (pair : ∀ i ∈ A, i < dest i ∧ dest i < k ∧ dest i ∉ A) :
    ∃ S ⊆ (range k).powerset, Legal (arcs A dest) S ∧
      2^k ≤ (best A dest k)^24 * S.card := by
  let g : Input k :=
    ⟨A,dest,time A dest,monoTime A dest,pair,fun a b le _ => localMass pair a b le⟩
  obtain ⟨S,sub,ok,size⟩ := g.prescribed
  refine ⟨S,sub,ok, size.trans (Nat.mul_le_mul_right _ ?_)⟩
  change 2^(24*time A dest k) ≤ _
  rw [Nat.mul_comm, pow_mul]
  exact Nat.pow_le_pow_left (lowerPow A dest k) _

#print axioms attains
#print axioms dominated
#print axioms localMass
#print axioms largeList
end Pack
end PrescribedLoss
