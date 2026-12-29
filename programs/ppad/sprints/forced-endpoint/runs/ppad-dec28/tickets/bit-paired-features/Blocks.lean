import Mathlib.Data.Matrix.Rank
import Mathlib.Data.ZMod.Basic

/- Each leaf is allowed its own bipartition, provided it separates all
   matched pairs. Index the two sides by the same abstract words at each
   cut. Only diagonal inputs need a common labelling across leaves. -/
namespace PairedBlocks
open Finset

abbrev F := ZMod 2
variable {X A : Type} [Fintype X] [Fintype A] {R D : ℕ}

def factors (M : X → X → F) (n : ℕ) : Prop :=
  ∃ (u : X → Fin n → F) (v : Fin n → X → F), ∀ x y, M x y = ∑ i, u x i * v i y

open scoped Classical in
theorem crossing (route : X → A) (P M : A → X → X → F)
    (exactLeaf : ∀ a x y, P a x y * M a x y =
      if x = y ∧ route x = a then 1 else 0)
    (testRank : ∀ a, factors (P a) R)
    (leafRank : ∀ a, factors (M a) D) :
    Fintype.card X ≤ Fintype.card A * (R * D) := by
  classical
  choose u v huv using testRank
  choose f g hfg using leafRank
  let L : Matrix X (A × Fin R × Fin D) F :=
    Matrix.of (fun x i => u i.1 x i.2.1 * f i.1 x i.2.2)
  let H : Matrix (A × Fin R × Fin D) X F :=
    Matrix.of (fun i y => v i.1 i.2.1 y * g i.1 i.2.2 y)
  have one : L * H = 1 := by
    ext x y
    have prod : (L * H) x y = ∑ a, P a x y * M a x y := by
      rw [Matrix.mul_apply, Fintype.sum_prod_type]
      apply sum_congr rfl
      intro a _
      rw [huv, hfg, Finset.sum_mul_sum, Fintype.sum_prod_type]
      apply sum_congr rfl
      intro i _
      apply sum_congr rfl
      intro j _
      exact mul_mul_mul_comm _ _ _ _
    rw [prod, Matrix.one_apply]
    by_cases h : x = y <;> simp [exactLeaf, h]
  have rank := (Matrix.rank_mul_le_left L H).trans L.rank_le_card_width
  rw [one, Matrix.rank_one] at rank
  simpa using rank

#print axioms crossing

section Classes
variable {V U : Type} [AddCommGroup V] [AddCommGroup U]
variable (label : V →+ U) (move : U → V) (right : ∀ i, label (move i) = i)

def center (x : V) : V := x - move (label x)

include right in
/-- Every class has one word for each displacement, even for a nonlinear section. -/
def split : V ≃ ({c : V // label c = 0} × U) where
  toFun x := (⟨center label move x, by simp [center, right]⟩, label x)
  invFun p := p.1.val + move p.2
  left_inv x := sub_add_cancel _ _
  right_inv p := by
    obtain ⟨⟨c,hc⟩,i⟩ := p
    simp [center, hc, right]

include right in
theorem classes [Fintype V] [Fintype U] [DecidableEq U] :
    Fintype.card V = Fintype.card {c : V // label c = 0} * Fintype.card U := by
  rw [Fintype.card_congr (split label move right), Fintype.card_prod]

/-- A test of the word difference rejects every distinct pair in a class. -/
theorem safe (test : V → F)
    (sep : ∀ i j, i ≠ j → test (move i - move j) = 1)
    {x y : V} (h : test (x-y) = 0) :
    center label move x = center label move y ↔ x = y := by
  constructor
  · intro same
    have diff : x-y = move (label x) - move (label y) := by
      unfold center at same
      rw [sub_eq_sub_iff_add_eq_add] at same ⊢
      rw [same, add_comm y]
    by_cases eq : label x = label y
    · rw [eq, sub_self] at diff
      exact sub_eq_zero.mp diff
    rw [diff, sep _ _ eq] at h
    exact (one_ne_zero h).elim
  · rintro rfl
    rfl

#print axioms classes
#print axioms safe
end Classes
end PairedBlocks
