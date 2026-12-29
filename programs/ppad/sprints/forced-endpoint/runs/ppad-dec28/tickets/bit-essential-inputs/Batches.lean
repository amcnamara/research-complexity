import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace EssentialBatches
open Finset

-- A tag-one label read through either of the two table directions.
def data (back : Bool) (x : Bool) := if back then x else !x

theorem tree {I W : Type} (back : Bool) (addr : I → W) (pairs : List (I × I)) :
    (∃ x : W → Bool, pairs.any (fun ij =>
      data back (x (addr ij.1)) ^^ data back (x (addr ij.2))) = true) ↔
    ∃ ij ∈ pairs, addr ij.1 ≠ addr ij.2 := by
  classical
  constructor
  · rintro ⟨x,hx⟩
    obtain ⟨ij,hi,h⟩ := List.any_eq_true.mp hx
    refine ⟨ij,hi,fun e => ?_⟩
    simp [e] at h
  · rintro ⟨ij,hi,ne⟩
    refine ⟨fun a => decide (a = addr ij.2), List.any_eq_true.mpr ⟨ij,hi, ?_⟩⟩
    cases back <;> simp [data,ne]

-- One pairing of addresses. P indexes the pairs of same-level digits
-- whose nonempty successor supports are disjoint and have size at most b.
-- The cap is from the terminal label injection for each record colouring.
theorem colours {R P : Type} [Fintype R] [Fintype P] [DecidableEq R]
    (L H : P → Finset R) (covered : (R → Bool) → Finset P) (b n : ℕ)
    (present : ∀ i, (L i).Nonempty)
    (small : ∀ i, (L i).card ≤ b ∧ (H i).card ≤ b)
    (separate : ∀ i, Disjoint (L i) (H i))
    (accept : ∀ i a (c : R → Bool), (∀ j ∈ L i, c j = a) →
      (∀ j ∈ H i, c j = !a) → i ∈ covered c)
    (cap : ∀ c, (covered c).card ≤ n) :
    2 * Fintype.card P ≤ 2^(2*b) * n := by
  classical
  let cuts := (univ : Finset (R → Bool))
  let T (i : P) := cuts.filter (fun c => i ∈ covered c)
  have cost (i : P) : 2 * cuts.card ≤ (T i).card * 2^(2*b) := by
    let A := L i ∪ H i
    let force (a : Bool) (c : R → Bool) (j : R) :=
      if j ∈ L i then a else if j ∈ H i then !a else c j
    have good (a : Bool) (c : R → Bool) : force a c ∈ T i := by
      refine mem_filter.mpr ⟨mem_univ _,accept i a _ ?_ ?_⟩
      · intro j hj
        simp [force,hj]
      · intro j hj
        have hn : j ∉ L i := fun h => disjoint_left.mp (separate i) h hj
        simp [force,hj,hn]
    let code (p : Bool × (R → Bool)) : ↥(T i) × (↥A → Bool) :=
      (⟨force p.1 p.2,good _ _⟩, fun j => p.2 j)
    have inj : Function.Injective code := by
      rintro ⟨a,c⟩ ⟨d,e⟩ eq
      have E : force a c = force d e := congrArg (fun w => w.1.val) eq
      have saved : (fun j : ↥A => c j) = (fun j : ↥A => e j) := congrArg Prod.snd eq
      refine Prod.ext ?_ ?_
      · obtain ⟨j,hj⟩ := present i
        simpa [force,hj] using congrFun E j
      · change c = e
        funext j
        by_cases hj : j ∈ A
        · exact congrFun saved ⟨j,hj⟩
        · have nl : j ∉ L i := fun h => hj (mem_union_left _ h)
          have nh : j ∉ H i := fun h => hj (mem_union_right _ h)
          simpa [force,nl,nh] using congrFun E j
    have raw : 2 * cuts.card ≤ (T i).card * 2^A.card := by
      simpa [cuts,Fintype.card_fun] using Fintype.card_le_of_injective code inj
    have sz : A.card ≤ 2*b := by
      have h : A.card ≤ (L i).card+(H i).card := card_union_le _ _
      obtain ⟨x,y⟩ := small i
      omega
    exact raw.trans (Nat.mul_le_mul_left _
      (Nat.pow_le_pow_right (by decide : 0 < 2) sz))
  have total : ∑ i, (T i).card ≤ cuts.card*n := by
    calc
      _ = ∑ i : P, ∑ c ∈ cuts, if i ∈ covered c then 1 else 0 := by
        simp [T, ← sum_filter]
      _ = ∑ c ∈ cuts, (covered c).card := by
        rw [sum_comm]
        simp
      _ ≤ ∑ _c ∈ cuts, n := sum_le_sum (fun c _ => cap c)
      _ = _ := by simp
  have bound := sum_le_sum (s := univ) (fun i _ => cost i)
  have left : ∑ _i : P, 2 * cuts.card = Fintype.card P * (2*cuts.card) := by simp
  rw [left, ← sum_mul] at bound
  have pos : 0 < cuts.card := card_pos.mpr ⟨fun _ => false,mem_univ _⟩
  apply Nat.le_of_mul_le_mul_right _ pos
  calc
    _ = Fintype.card P * (2*cuts.card) := by ac_rfl
    _ ≤ (∑ i, (T i).card) * 2^(2*b) := bound
    _ ≤ cuts.card*n * 2^(2*b) := Nat.mul_le_mul_right _ total
    _ = _ := by ac_rfl

#print axioms tree
#print axioms colours
end EssentialBatches
