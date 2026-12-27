import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Adding a wire replaces every entry at a touched site by a list of copies.
All touched sites must read the same index. Count accepting *inputs*. -/
namespace OddMasks

open scoped Classical

variable {A B : Type}

noncomputable def count (p : A → Prop) := Nat.card {a // p a}

theorem reindex (p : A → Prop) (e : A ≃ B) (q : B → Prop)
    (h : ∀ a, p a ↔ q (e a)) : count p = count q :=
  Nat.card_congr (Equiv.subtypeEquiv e h)

theorem partition [Fintype A] (p : A → Prop) :
    count p + count (fun a => ¬p a) = Nat.card A := by
  have h := Nat.card_congr (Equiv.sumCompl p)
  rw [Nat.card_sum] at h
  exact h

theorem by_first [Fintype A] [Fintype B] (p : A → B → Prop) :
    count (fun z : A × B => p z.1 z.2) = ∑ a, count (p a) := by
  unfold count
  rw [Nat.card_congr (Equiv.subtypeProdEquivSigmaSubtype p), Nat.card_sigma]

theorem all_bad (p : B → Prop) (d : ℕ) :
    count (fun ys : Fin (d+1) → B => ¬ ∃ j, p (ys j)) =
    count (fun b => ¬p b) ^ (d+1) := by
  let e : {ys : Fin (d+1) → B // ¬ ∃ j, p (ys j)} ≃
      (Fin (d+1) → {b // ¬p b}) :=
    { toFun := fun f j => ⟨f.val j, fun hj => f.property ⟨j,hj⟩⟩
      invFun := fun f => ⟨fun j => (f j).val, fun ⟨j,hj⟩ => (f j).property hj⟩
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl }
  unfold count
  rw [Nat.card_congr e, Nat.card_fun, Nat.card_eq_fintype_card (α := Fin (d+1)), Fintype.card_fin]

theorem power (m d : ℕ) : m ^ (d+1) ≡ m [MOD 2] := by
  change m ^ (d+1) % 2 = m % 2
  rw [Nat.pow_mod]
  rcases (by omega : m % 2 = 0 ∨ m % 2 = 1) with h | h <;> simp [h]

theorem duplicate [Fintype A] [Fintype B] (p : A → B → Prop) (d : ℕ) :
    count (fun z : A × (Fin (d+1) → B) => ∃ j, p z.1 (z.2 j)) ≡
    count (fun z : A × B => p z.1 z.2) [MOD 2] := by
  have bad :
      count (fun z : A × (Fin (d+1) → B) => ¬ ∃ j, p z.1 (z.2 j)) ≡
      count (fun z : A × B => ¬p z.1 z.2) [MOD 2] := by
    rw [by_first (fun a (f : Fin (d+1) → B) => ¬ ∃ j, p a (f j)),
        by_first (fun a b => ¬p a b)]
    unfold Nat.ModEq
    rw [Finset.sum_nat_mod, Finset.sum_nat_mod _ _ (fun a => count (fun b => ¬p a b))]
    apply congrArg (· % 2)
    refine Finset.sum_congr rfl ?_
    intro a _
    rw [all_bad (p a)]
    exact power _ _
  apply Nat.ModEq.add_right_cancel bad
  rw [partition, partition, Nat.card_prod, Nat.card_prod, Nat.card_fun,
      Nat.card_eq_fintype_card (α := Fin (d+1)), Fintype.card_fin]
  exact (power _ _).mul_left _

/-- A dense Boolean cube with one owning site for every coordinate. -/
structure Tables (V : Type) where
  Slot : Type
  [finiteSlots : Fintype Slot]
  owner : Slot → V
  yes : (Slot → Bool) → Prop

attribute [instance] Tables.finiteSlots
variable {V : Type}

structure Wire (V : Type) where
  touches : V → Prop
  extra : ℕ  -- size of alphabet minus one

noncomputable def bare [Fintype V] : Tables V where
  Slot := V
  owner := id
  yes x := ∀ v, x v = true

namespace Tables
variable (t : Tables V) (w : Wire V)

def outside (i : t.Slot) := ¬ w.touches (t.owner i)

abbrev Left := {i // t.outside w i}
abbrev Right := {i // ¬ t.outside w i}
abbrev Label := Fin (w.extra+1)
abbrev Next := t.Left w ⊕ (Label w × t.Right w)

noncomputable def splitOld : (t.Slot → Bool) ≃
    (t.Left w → Bool) × (t.Right w → Bool) :=
  Equiv.piEquivPiSubtypeProd (t.outside w) (fun _ => Bool)

noncomputable def splitNew : (t.Next w → Bool) ≃
    (t.Left w → Bool) × (Label w → t.Right w → Bool) :=
  (Equiv.sumArrowEquivProdArrow _ _ _).trans
    (Equiv.prodCongr (Equiv.refl _) (Equiv.curry _ _ _))

/-- Duplicate just the touched tables, selecting one common wire label. -/
noncomputable def add : Tables V where
  Slot := t.Next w
  owner := Sum.elim (fun u => t.owner u.val) (fun r => t.owner r.2.val)
  yes x := ∃ j, t.yes ((t.splitOld w).symm ((t.splitNew w x).1, (t.splitNew w x).2 j))

theorem add_preserves : count (t.add w).yes ≡ count t.yes [MOD 2] := by
  let p := fun a b => t.yes ((t.splitOld w).symm (a,b))
  have hn : count (t.add w).yes =
      count (fun z : (t.Left w → Bool) × (Label w → t.Right w → Bool) =>
        ∃ j, p z.1 (z.2 j)) :=
    reindex (t.add w).yes (t.splitNew w) _ (fun _ => Iff.rfl)
  have ho : count t.yes =
      count (fun z : (t.Left w → Bool) × (t.Right w → Bool) => p z.1 z.2) := by
    apply reindex _ (t.splitOld w)
    intro x
    simp [p]
  rw [hn, ho]
  exact duplicate p w.extra

end Tables

noncomputable def network [Fintype V] : List (Wire V) → Tables V
  | [] => bare
  | w :: ws => (network ws).add w

/-- Arbitrary finite sites, finite ordered list of wires, arbitrary incidence
and positive alphabet size per wire. No promise on the Boolean tables. -/
theorem odd_yes [Fintype V] (ws : List (Wire V)) :
    count (network ws).yes ≡ 1 [MOD 2] := by
  induction ws with
  | nil =>
    have eq : count (bare (V := V)).yes = 1 := by
      unfold count
      rw [Nat.card_eq_fintype_card]
      apply Fintype.card_eq_one_iff.mpr
      refine ⟨⟨fun _ => true, fun _ => rfl⟩, ?_⟩
      intro x
      exact Subtype.ext (funext x.property)
    rw [network, eq]
  | cons w ws ih =>
    rw [network]
    exact ((network ws).add_preserves w).trans ih

/-- Boolean value of the squarefree monomial with support s. -/
noncomputable def term (s : Finset A) (x : A → Bool) : ZMod 2 :=
  if ∀ i ∈ s, x i = true then 1 else 0

open Finset

theorem total [Fintype A] (s : Finset A) :
    (∑ x : A → Bool, term s x) = if s = univ then 1 else 0 := by
  split
  next h =>
    subst s
    rw [sum_eq_single (fun _ => true)]
    · simp [term]
    · intro x _ hx
      exact if_neg fun h => hx (funext fun i => h i (mem_univ _))
    · simp
  next h =>
    obtain ⟨i, hi⟩ : ∃ i, i ∉ s := by
      by_contra! he
      exact h (eq_univ_of_forall he)
    let flip := fun (x : A → Bool) j => if j = i then !(x j) else x j
    apply sum_ninvolution flip
    · intro x
      have e : term s (flip x) = term s x := by
        have same : ∀ j ∈ s, flip x j = x j := by
          intro j hj
          have : j ≠ i := fun eq => hi (eq ▸ hj)
          simp [flip, this]
        unfold term
        have iff' : (∀ j ∈ s, flip x j = true) ↔ (∀ j ∈ s, x j = true) :=
          ⟨fun u j hj => (same j hj) ▸ u j hj,
           fun u j hj => (same j hj).symm ▸ u j hj⟩
        by_cases holds : ∀ j ∈ s, x j = true
        · rw [if_pos (iff'.mpr holds), if_pos holds]
        · rw [if_neg (mt iff'.mp holds), if_neg holds]
      rw [e]
      exact (by decide : ∀ z : ZMod 2, z + z = 0) _
    · intro x _ he
      have := congrFun he i
      simp [flip] at this
    · intro x
      exact mem_univ _
    · intro x
      funext j
      by_cases hji : j = i <;> simp [flip, hji]

/-- Every multilinear representation of existence has full support coefficient one. -/
theorem top [Fintype V] (ws : List (Wire V))
    (c : Finset (network ws).Slot → ZMod 2)
    (h : ∀ x, (if (network ws).yes x then 1 else 0) = ∑ s, c s * term s x) :
    c univ = 1 := by
  have e := (ZMod.natCast_eq_natCast_iff _ _ _).mpr (odd_yes ws)
  unfold count at e
  rw [Nat.card_eq_fintype_card, Fintype.card_subtype, ← sum_boole, Nat.cast_one] at e
  simp_rw [h] at e
  rw [sum_comm] at e
  simpa only [← mul_sum, total, mul_ite, mul_one, mul_zero, sum_ite_eq', mem_univ,
    if_true] using e

#print axioms duplicate
#print axioms Tables.add_preserves
#print axioms odd_yes
#print axioms top
end OddMasks
