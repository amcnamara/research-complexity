import Projections
import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.StdBasis
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Finite counting for a small binary subspace with uniform projections.
The image formulation also permits a rank-deficient sampling matrix. -/
namespace ProjectionGap.Space

noncomputable section
open scoped Classical
open Module
variable {I : Type} [Fintype I] {a : ℕ}

abbrev Word (a : ℕ) := Fin a → Bit

def bad (a : ℕ) (S : Finset I) : Finset (I → Word a) :=
  Finset.univ.filter fun g => ∑ i ∈ S, g i = 0

/-- On a nonempty set, a zero sum costs an entire row of the matrix.
Add an arbitrary vector in one location. Its value is recoverable as the sum. -/
theorem one (S : Finset I) (h : S.Nonempty) (a : ℕ) :
    (bad a S).card * 2^a ≤ Fintype.card (I → Word a) := by
  obtain ⟨k,hk⟩ := h
  let mix (z : (bad a S) × Word a) := fun i => z.1.val i + if i = k then z.2 else 0
  have recover (z : (bad a S) × Word a) : ∑ i ∈ S, mix z i = z.2 := by
    have hz := (Finset.mem_filter.mp z.1.property).2
    simp [mix, Finset.sum_add_distrib, hz, hk]
  have inj : Function.Injective mix := by
    intro x y eq
    have same : x.2 = y.2 := by rw [← recover x, ← recover y, eq]
    refine Prod.ext (Subtype.ext (funext fun i => ?_)) same
    have sameRow := congrFun eq i
    simpa [mix, same] using sameRow
  simpa [Fintype.card_prod, Word, Fintype.card_fun, Bit, ZMod.card] using
    Fintype.card_le_of_injective mix inj

theorem matrix (s a : ℕ)
    (small : (∑ j ∈ Finset.range s, (Fintype.card I).choose (j+1)) < 2^a) :
    ∃ g : I → Word a, ∀ S : Finset I, S.Nonempty → S.card ≤ s → ∑ i ∈ S, g i ≠ 0 := by
  let pieces (j : ℕ) := Finset.powersetCard (j+1) (Finset.univ : Finset I)
  let sets := (Finset.range s).biUnion pieces
  have few : sets.card < 2^a := by
    apply lt_of_le_of_lt Finset.card_biUnion_le
    simpa [pieces, Finset.card_powersetCard] using small
  have pos (S : Finset I) (h : S ∈ sets) : S.Nonempty := by
    obtain ⟨j,_,hj⟩ := Finset.mem_biUnion.mp h
    rw [← Finset.card_pos, (Finset.mem_powersetCard.mp hj).2]
    exact Nat.succ_pos _
  let all := Fintype.card (I → Word a)
  have cost : (sets.biUnion (bad a)).card * 2^a < all * 2^a := by
    calc
      _ ≤ (∑ S ∈ sets, (bad a S).card) * 2^a :=
        Nat.mul_le_mul_right _ Finset.card_biUnion_le
      _ ≤ ∑ _S ∈ sets, all := by
        rw [Finset.sum_mul]
        exact Finset.sum_le_sum fun S h => one S (pos S h) a
      _ = all * sets.card := by simp [Nat.mul_comm]
      _ < _ := Nat.mul_lt_mul_of_pos_left few Fintype.card_pos
  obtain ⟨g,hg⟩ : ∃ g, g ∉ sets.biUnion (bad a) := by
    by_contra! h
    have hits : sets.biUnion (bad a) = Finset.univ := Finset.eq_univ_of_forall h
    rw [hits, Finset.card_univ] at cost
    exact Nat.lt_irrefl _ cost
  refine ⟨g, ?_⟩
  intro S hp hc hz
  have mem : S ∈ sets := by
    have non := Finset.card_pos.mpr hp
    exact Finset.mem_biUnion.mpr ⟨S.card-1, Finset.mem_range.mpr (by omega),
      Finset.mem_powersetCard.mpr ⟨Finset.subset_univ S, by omega⟩⟩
  exact hg (Finset.mem_biUnion.mpr
    ⟨S,mem,Finset.mem_filter.mpr ⟨Finset.mem_univ _,hz⟩⟩)

omit [Fintype I] in
def image (g : I → Word a) : AddSubgroup (I → Bit) where
  carrier := {x | ∃ f : Word a →ₗ[Bit] Bit, x = fun i => f (g i)}
  zero_mem' := ⟨0,rfl⟩
  add_mem' := by
    rintro _ _ ⟨p,rfl⟩ ⟨q,rfl⟩
    exact ⟨p+q,rfl⟩
  neg_mem' := by
    rintro _ ⟨p,rfl⟩
    exact ⟨-p,rfl⟩

theorem size (g : I → Word a) : Fintype.card (image g) ≤ 2^a := by
  let b := Pi.basisFun Bit (Fin a)
  have lifts (x : image g) : ∃ f : Word a →ₗ[Bit] Bit, x.val = fun i => f (g i) :=
    x.property
  choose lift hl using lifts
  let code (x : image g) (j : Fin a) := lift x (b j)
  have inj : Function.Injective code := by
    intro x y h
    have same : lift x = lift y := b.ext (fun j => congrFun h j)
    apply Subtype.ext
    rw [hl x, hl y, same]
  simpa [Fintype.card_fun, Bit, ZMod.card] using Fintype.card_le_of_injective code inj

omit [Fintype I] in
theorem onto (g : I → Word a) {s : ℕ}
    (good : ∀ S : Finset I, S.Nonempty → S.card ≤ s → ∑ i ∈ S, g i ≠ 0) :
    projects (image g) s := by
  intro S hs x
  let v (i : S) := g i.val
  have li : LinearIndependent Bit v := by
    rw [Fintype.linearIndependent_iff]
    intro coefficients eq i
    by_contra hi
    let T := Finset.univ.filter fun j : S => coefficients j ≠ 0
    let incl : S ↪ I := ⟨Subtype.val, Subtype.val_injective⟩
    have non : (T.map incl).Nonempty :=
      ⟨incl i,Finset.mem_map.mpr ⟨i,Finset.mem_filter.mpr ⟨Finset.mem_univ _,hi⟩,rfl⟩⟩
    have card : (T.map incl).card ≤ s := by
      rw [Finset.card_map]
      have h := Finset.card_le_univ T
      exact h.trans (by simpa using hs)
    apply good _ non card
    rw [Finset.sum_map, ← eq]
    unfold T
    rw [Finset.sum_filter]
    refine Finset.sum_congr rfl fun j _ => ?_
    have cases : ∀ b : Bit, b = 0 ∨ b = 1 := by decide
    rcases cases (coefficients j) with h|h <;> simp [h, incl, v]
  let b := Basis.span li
  let y (i : S) := x i.val
  obtain ⟨f, hf⟩ := LinearMap.exists_extend (K := Bit) (V := Word a) (V' := Bit)
    (p := Submodule.span Bit (Set.range v))
    (b.constr (M' := Bit) Bit y)
  refine ⟨fun i => f (g i), ⟨f,rfl⟩, ?_⟩
  intro i hi
  let j : S := ⟨i,hi⟩
  have step := DFunLike.congr_fun hf (b j)
  rw [LinearMap.comp_apply, Basis.constr_basis] at step
  change f ((b j).val) = y j at step
  rw [show (b j).val = v j from Basis.span_apply li j] at step
  exact step

/-- Strict union bound on all nonempty subsets of size at most s. -/
theorem smallSpace (s a : ℕ)
    (small : (∑ j ∈ Finset.range s, (Fintype.card I).choose (j+1)) < 2^a) :
    ∃ C : AddSubgroup (I → Bit), projects C s ∧ Fintype.card C ≤ 2^a := by
  obtain ⟨g,hg⟩ := matrix s a small
  exact ⟨image g, onto g hg, size g⟩

#print axioms smallSpace
end
end ProjectionGap.Space
