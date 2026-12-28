import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Tactic.Ring

/-!
A finite hitting set below a fixed physical top and the capacity of a prefix.
Use differences in the common direction space to count arbitrary affine fibers.
The group equations and monotone cost per point are established in product.md.
-/

namespace HardCopies
open Finset

private theorem firstTwo (m z n : ℕ) :
    m^(n+1) + (n+1)*z*m^n ≤ (m+z)^(n+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    calc
      _ ≤ m^(n.succ+1) + (n.succ+1)*z*m^n.succ + (n+1)*z^2*m^n :=
        Nat.le_add_right _ _
      _ = (m^(n+1) + (n+1)*z*m^n) * (m+z) := by
        rw [Nat.succ_eq_add_one]
        ring
      _ ≤ _ := by simpa only [pow_succ (m+z) (n+1)] using Nat.mul_le_mul_right (m+z) ih

/-- Among k independent draws at most half the lists miss the good set. -/
theorem missBound {m z k : ℕ} (hk : 0 < k) (hit : m+z ≤ k*z) :
    2 * m^k ≤ (m+z)^k := by
  cases k with
  | zero => omega
  | succ n =>
    have h := Nat.mul_le_mul_right (m^n) (show m ≤ (n+1)*z by omega)
    rw [← pow_succ'] at h
    have := firstTwo m z n
    omega

/-- P bounds the log of the number of distinct physical positives. k is the
    reciprocal density bound, instantiated with two to the drop budget. -/
theorem hitAll {X Y : Type} [Fintype X] [Nonempty X] [Fintype Y]
    (G : Y → Finset X) {P k : ℕ} (hk : 0 < k)
    (few : Fintype.card Y ≤ 2^P)
    (density : ∀ y, Fintype.card X ≤ k * (G y).card) :
    ∃ f : Fin (k*(P+1)) → X, ∀ y, ∃ i, f i ∈ G y := by
  classical
  let n := k*(P+1)
  let U := Fintype.card X
  let bad (y : Y) := (G y)ᶜ
  let avoid (y : Y) : Finset (Fin n → X) :=
    (univ : Finset (Fin n → ↥(bad y))).image (fun g i => (g i).val)
  have small (y : Y) : 2^(P+1) * (avoid y).card ≤ U^n := by
    have c : (bad y).card + (G y).card = U := by
      simp [bad, U, Finset.card_compl_add_card]
    have m := missBound hk (m := (bad y).card) (z := (G y).card)
      (by rw [c]; exact density y)
    rw [c] at m
    have size : (avoid y).card ≤ (bad y).card ^ n := by
      unfold avoid
      exact card_image_le.trans (by simp)
    calc
      _ ≤ 2^(P+1) * (bad y).card ^ n := Nat.mul_le_mul_left _ size
      _ = (2 * (bad y).card ^ k)^(P+1) := by rw [mul_pow, ← pow_mul]
      _ ≤ (U^k)^(P+1) := Nat.pow_le_pow_left m _
      _ = _ := (pow_mul _ _ _).symm
  by_contra! fail
  have cover : (univ : Finset (Fin n → X)) ⊆ univ.biUnion avoid := by
    intro f _
    obtain ⟨y, hy⟩ := fail f
    refine mem_biUnion.mpr ⟨y, mem_univ _, ?_⟩
    let g (i : Fin n) : ↥(bad y) := ⟨f i, mem_compl.mpr (hy i)⟩
    exact mem_image.mpr ⟨g, mem_univ _, rfl⟩
  have all : U^n ≤ ∑ y, (avoid y).card := by
    simpa [U] using (card_le_card cover).trans (card_biUnion_le)
  have bound : 2^(P+1) * U^n ≤ 2^P * U^n := by
    calc
      _ ≤ 2^(P+1) * ∑ y, (avoid y).card := Nat.mul_le_mul_left _ all
      _ = ∑ y, 2^(P+1) * (avoid y).card := Finset.mul_sum _ _ _
      _ ≤ ∑ _y : Y, U^n := Finset.sum_le_sum (fun y _ => small y)
      _ = Fintype.card Y * U^n := by simp
      _ ≤ _ := Nat.mul_le_mul_right _ few
  exact (Nat.not_le_of_lt (Nat.mul_lt_mul_of_pos_right
    (show 2^P < 2^(P+1) by rw [pow_succ]; have := Nat.two_pow_pos P; omega)
    (Nat.pow_pos (show 0 < U from Fintype.card_pos)))) bound

/-- Translate the nonempty top solution space to its direction group X.
    A tag records the extra equations at the smaller positive, padded to d bits.
    Equal tags have difference preserving every smaller solution. -/
theorem hitAffine {X Y : Type} [AddCommGroup X] [Fintype X] [Fintype Y]
    (G : Y → Finset X) {P d : ℕ} (few : Fintype.card Y ≤ 2^P)
    (nonempty : ∀ y, (G y).Nonempty)
    (tag : Y → X → (Fin d → Bool))
    (move : ∀ y z, z ∈ G y → ∀ a b, tag y a = tag y b → z + a - b ∈ G y) :
    ∃ f : Fin (2^d * (P+1)) → X, ∀ y, ∃ i, f i ∈ G y := by
  classical
  apply hitAll G (Nat.two_pow_pos d) few
  intro y
  obtain ⟨z, hz⟩ := nonempty y
  let r := Function.invFun (tag y)
  let enc : X → (Fin d → Bool) × ↥(G y) := fun a =>
    (tag y a, ⟨z + a - r (tag y a), move y z hz a _
      (Function.invFun_eq ⟨a, rfl⟩).symm⟩)
  have inj : Function.Injective enc := by
    intro a b e
    have t : tag y a = tag y b := congrArg Prod.fst e
    have h : z + a - r (tag y a) = z + b - r (tag y b) :=
      congrArg (fun v => v.2.val) e
    rw [t] at h
    exact add_left_cancel (sub_left_inj.mp h)
  simpa using Fintype.card_le_of_injective enc inj

/-- The positive attaining the large drop need not be the saved minimizer. -/
theorem binDrop {R S a d : ℕ} (drop : S + (d+1) ≤ R) (minimum : a ≤ S / 4) :
    a + (d+1) / 4 ≤ R / 4 := by omega

/-- Capacity of an arbitrary interval for a sequence with a uniform step.
    Apply to the transcript values in a single prefix, including the initial one. -/
theorem capacity {b W low : ℕ} (hb : 0 < b) (hW : 0 < W)
    (I : Type) [Fintype I] [LinearOrder I] (a : I → ℕ)
    (rangeBound : ∀ i, low ≤ a i ∧ a i < low + W)
    (spaced : ∀ i j, i < j → a j + b ≤ a i) :
    Fintype.card I ≤ (W-1) / b + 1 := by
  let f : I → Fin ((W-1)/b+1) := fun i =>
    ⟨(a i - low) / b, Nat.lt_succ_of_le (Nat.div_le_div_right (by
      have := rangeBound i
      omega))⟩
  have ant : StrictAnti f := by
    intro i j ij
    change (a j - low) / b < (a i - low) / b
    have h : (a j - low) + b ≤ a i - low := by
      have := rangeBound j
      have := spaced i j ij
      omega
    have t : (a j - low + b) / b ≤ (a i - low) / b := Nat.div_le_div_right h
    rwa [Nat.add_div_right _ hb] at t
  simpa using Fintype.card_le_of_injective f ant.injective

#print axioms missBound
#print axioms hitAll
#print axioms hitAffine
#print axioms binDrop
#print axioms capacity

end HardCopies
