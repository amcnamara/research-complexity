import Cofactor
import Descending
import Freeze
import Stock

/-! From a reserve of disjoint copies to the residual negation bound.
The geometric part, including placement of all the unused edges, is a premise. -/

namespace Cslib.Circuits.Boolean.Avoid
open Cslib.BitString Finset Convexity Signed Host

variable {N e B b v r q s : ℕ}

theorem prune (H : Fin B → Finset (Fin e))
    (room : b * (v+1) + (∑ j, (H j).card) ≤ B * (v+1)) :
    ∃ idx : Fin b ↪ Fin B, ∀ i, (H (idx i)).card ≤ v := by
  let G := univ.filter (fun i => (H i).card ≤ v)
  let D := univ.filter (fun i => ¬ (H i).card ≤ v)
  have split : G.card + D.card = B := by
    simpa [G, D] using univ.card_filter_add_card_filter_not (fun i => (H i).card ≤ v)
  have cost : D.card * (v+1) ≤ ∑ j, (H j).card := by
    calc
      _ = ∑ _j ∈ D, (v+1) := by simp
      _ ≤ ∑ j ∈ D, (H j).card :=
        sum_le_sum fun _ h => Nat.lt_of_not_ge (mem_filter.mp h).2
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ D) (fun _ _ _ => Nat.zero_le _)
  have cap : b ≤ G.card := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < v+1 by omega)
    have h := congrArg (fun x => x * (v+1)) split
    rw [Nat.add_mul] at h
    omega
  obtain ⟨j⟩ := Function.Embedding.nonempty_of_card_le
    (show Fintype.card (Fin b) ≤ Fintype.card ↥G by simpa using cap)
  exact ⟨j.trans (Function.Embedding.subtype _), fun i => (mem_filter.mp (j i).property).2⟩

/-- The reserve is specified before cofactor choices. It allows the physical
placement and centering constants to depend on which b candidates were kept. -/
def Reserve (F : BooleanFunction N) (A : BitString N → Prop) (S : Finset (Fin N))
    (b v : ℕ) : Prop :=
  ∃ (e B : ℕ) (g : BooleanFunction e) (H : Fin B → Finset (Fin e)),
    e ≤ N ∧ b*e ≤ N ∧ Monotone g ∧
    (∀ k, IsTest k g → 2 ^ (2*v) < e + k + 2) ∧
    (∑ j, (H j).card) ≤ S.card ∧ b * (v+1) + S.card ≤ B * (v+1) ∧
    ∀ idx : Fin b ↪ Fin B, ∃ ρ : Fin N → Fin (b*e) ⊕ Bool,
      (∀ y, A (substitute ρ y)) ∧
      (∀ k ∈ S, ∀ j, ρ k = .inl j →
        (finProdFinEquiv.symm j).2 ∈ H (idx (finProdFinEquiv.symm j).1)) ∧
      ∀ x, F (substitute ρ (flat x)) = true ↔ ∀ i, g (x i) = true

private def mask (H : Fin b → Finset (Fin e)) (a : Fin b → BitString e)
    (j : Fin (b*e)) : Fin (b*e) ⊕ Bool :=
  if (finProdFinEquiv.symm j).2 ∈ H (finProdFinEquiv.symm j).1
  then .inr (flat a j) else .inl j

private theorem mask_flat (H : Fin b → Finset (Fin e)) (a x : Fin b → BitString e) :
    substitute (mask H a) (flat x) = flat (fun i => patch (H i) (a i) (x i)) := by
  funext j
  dsimp only [substitute, mask, flat, patch]
  split <;> rfl

theorem restrict_reserve {F : BooleanFunction N} {A : BitString N → Prop} {S : Finset (Fin N)}
    (stock : Reserve F A S b v)
    (price : ∀ e, e ≤ N → b*e ≤ N → e + voteCost (b*e) s q + 2 ≤ 2^v) :
    ∃ (e : ℕ) (σ : Fin N → Fin (b*e) ⊕ Bool) (f : Fin b → BooleanFunction e),
      (∀ k ∈ S, ∃ u, σ k = .inr u) ∧ (∀ y, A (substitute σ y)) ∧
      (∀ x, F (substitute σ (flat x)) = true ↔ ∀ i, f i (x i) = true) ∧
      (∀ i, f i (fun _ => true) = true) ∧
      ∀ i, ¬ IsTest (voteCost (b*e) s q) (f i) := by
  obtain ⟨e, B, g, H, he, hm, hg, hard, loss, room, place⟩ := stock
  obtain ⟨idx, keep⟩ := prune H (b := b) (v := v) (by omega)
  obtain ⟨ρ, ok, hit, product⟩ := place idx
  have pos : 1 ≤ voteCost (b*e) s q := by dsimp only [voteCost]; omega
  let h := fun i => H (idx i)
  choose a top tough using fun i =>
    avoid (h i) (keep i) g hg hard (price e he hm) pos
  refine ⟨e, fun k => (ρ k).elim (mask h a) Sum.inr,
    fun i y => g (patch (h i) (a i) y), ?_, ?_, ?_, top, tough⟩
  · intro k hk
    change ∃ u, (ρ k).elim (mask h a) Sum.inr = Sum.inr u
    cases eq : ρ k with
    | inr u => exact ⟨u, rfl⟩
    | inl j =>
      have bad := hit k hk j eq
      exact ⟨flat a j, ite_eq_left bad⟩
  · intro y
    rw [substitute_bind]
    exact ok _
  · intro x
    rw [substitute_bind, mask_flat, product]

theorem saved_budget {F : BooleanFunction N} {A : BitString N → Prop} {S : Finset (Fin N)}
    {L D C : ℕ} (length : N ≤ 12*s+6) (scale : s+2 ≤ 2^L)
    (stock : C * copies q * (128*L) < D → 2^q ≤ N ∧ Reserve F A S (copies q) (128*L))
    {ι : Type*} [Fintype ι] (p : StdSimplex ℝ ι) (c : ι → Circuit signature N 1)
    (size : ∀ i, (c i).size ≤ s) (rem : ∀ i, Remaining A S (c i) q)
    (good : ∀ x, A x → (2 : ℝ) / 3 ≤ ∑ j, p.weights j *
      ((decide ((c j).eval interpretation x 0 = F x)).toNat : ℝ)) :
    D ≤ C * copies q * (128*L) := by
  by_contra! big
  obtain ⟨cap, blocks⟩ := stock big
  obtain ⟨e, σ, f, shield, ok, product, top, hard⟩ :=
    restrict_reserve (s := s+2) (q := q) blocks (fun _ he hm => by
      rw [show 128*L = 2*(64*L) by omega]
      exact Host.price length scale cap he hm)
  have same (k) (hk : k ∈ S) (y z) : substitute σ y k = substitute σ z k := by
    obtain ⟨u, hu⟩ := shield k hk
    rw [substitute_inr hu, substitute_inr hu]
  choose d small few eval using fun i => freeze (c i) (rem i) σ ok same
  have h := mixed_and (F := fun y => F (substitute σ y)) f product top hard p d
    (fun j => (small j).trans (Nat.add_le_add_right (size _) 2)) few (fun y => by
      simp_rw [eval]
      exact good _ (ok y))
  unfold copies at h
  omega

#print axioms prune
#print axioms restrict_reserve
#print axioms saved_budget
end Cslib.Circuits.Boolean.Avoid
