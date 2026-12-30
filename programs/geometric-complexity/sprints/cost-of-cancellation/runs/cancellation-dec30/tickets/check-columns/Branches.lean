import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith

/-! From the original real arrays to a bit budget per threshold.
Only constancy on the selected fiber and spanning of the masks are used. -/
namespace ColumnBits
open Finset
noncomputable section

variable {I J U S : Type*} [Fintype I] [Fintype J] [DecidableEq J]

abbrev Table (J U : Type*) := J → U → J → U → ℝ
abbrev Factors (I J U : Type*) := (I × Bool) → J → U → ℝ

def gate (x y : Factors I J U) (i : I) : Table J U := fun k v j u =>
  y (i, false) k v * x (i, false) j u + y (i, true) k v * x (i, true) j u

def mask (t : Table J U) : Table J U := fun k v j u => if k = j then 0 else t k v j u

omit [Fintype J] [DecidableEq J] in
theorem atEntry {k j : J} {u v : U} {T : Table J U} {A : Set (Table J U)}
    (zero : ∀ t ∈ A, t k v j u = 0) (span : T ∈ Submodule.span ℝ A) :
    T k v j u = 0 := by
  induction span using Submodule.span_induction with
  | mem t ht => exact zero t ht
  | zero => rfl
  | add a b _ _ ha hb => simp [ha, hb]
  | smul c a _ ha => simp [ha]

theorem splitZero (a b x y : ℝ) (dis : x * y = 0) (off : a*x + b*y = 0) :
    a*x = 0 ∧ b*y = 0 := by
  rcases mul_eq_zero.mp dis with h | h
  · rw [h, mul_zero, zero_add] at off
    exact ⟨by rw [h, mul_zero], off⟩
  · rw [h, mul_zero, add_zero] at off
    exact ⟨off, by rw [h, mul_zero]⟩

theorem codeBound {Z : Type*} [Fintype Z] (F : Finset U) (L : U → ℝ) (code : U → Z)
    (key : ∀ u ∈ F, ∀ v ∈ F, code u = code v → L u = L v) :
    (F.image L).card ≤ Fintype.card Z := by
  classical
  have h : ∀ w : ↥(F.image L), ∃ u ∈ F, L u = w.val :=
    fun w => mem_image.mp w.property
  choose rep hr hv using h
  have hinj : Function.Injective (fun w => code (rep w)) := by
    intro a b hab
    apply Subtype.ext
    exact (hv a).symm.trans ((key _ (hr a) _ (hr b) hab).trans (hv b))
  simpa only [Fintype.card_coe] using Fintype.card_le_of_injective _ hinj

theorem budget (E : Finset I) (F : Finset U) (s : I → U → S)
    (x y : Factors I J U) (L : J → U → ℝ)
    (dis : ∀ i j u, x (i, false) j u * x (i, true) j u = 0)
    (kill : ∀ (p : I × Bool) k v j u, s p.1 u = s p.1 v → y p k v * x p j u = 0)
    (diag : ∀ j u v, (∑ i, gate x y i j v j u) = L j u - L j v)
    (spans : ∀ i, mask (gate x y i) ∈
      Submodule.span ℝ ((fun i => mask (gate x y i)) '' (E : Set I)))
    (fiber : ∀ i ∈ E, ∀ u ∈ F, ∀ v ∈ F, s i u = s i v) :
    ∃ b : J → ℕ, (∑ j, b j) ≤ 2 * (Fintype.card I - E.card) ∧
      ∀ j, (F.image (L j)).card ≤ 2 ^ b j := by
  classical
  have off : ∀ (p : I × Bool) k v, v ∈ F → ∀ j u, u ∈ F → k ≠ j →
      y p k v * x p j u = 0 := by
    rintro ⟨i, t⟩ k v hv j u hu hkj
    have hz : mask (gate x y i) k v j u = 0 := by
      refine atEntry ?_ (spans i)
      rintro _ ⟨r, hr, rfl⟩
      change mask (gate x y r) k v j u = 0
      rw [mask, if_neg hkj, gate, kill (r, false) k v j u (fiber r hr u hu v hv),
          kill (r, true) k v j u (fiber r hr u hu v hv), add_zero]
    rw [mask, if_neg hkj, gate] at hz
    have h := splitZero _ _ _ _ (dis i j u) hz
    cases t
    · exact h.1
    · exact h.2
  let live (j : J) := univ.filter (fun p : I × Bool =>
    ∃ u ∈ F, ∃ v ∈ F, y p j v * x p j u ≠ 0)
  have unique : (↑(univ : Finset J) : Set J).PairwiseDisjoint live := by
    intro j _ k _ hne
    apply Finset.disjoint_left.mpr
    intro p hj hk
    obtain ⟨u, hu, _, _, h⟩ := (mem_filter.mp hj).2
    obtain ⟨_, _, v, hv, g⟩ := (mem_filter.mp hk).2
    rcases mul_eq_zero.mp (off p k v hv j u hu (Ne.symm hne)) with a | a
    · exact g (by rw [a, zero_mul])
    · exact h (by rw [a, mul_zero])
  have sub : univ.biUnion live ⊆ (Eᶜ ×ˢ (univ : Finset Bool)) := by
    intro p hp
    obtain ⟨j, _, hj⟩ := mem_biUnion.mp hp
    obtain ⟨u, hu, v, hv, h⟩ := (mem_filter.mp hj).2
    exact mem_product.mpr ⟨mem_compl.mpr fun he =>
      h (kill _ _ _ _ _ (fiber p.1 he u hu v hv)), mem_univ _⟩
  refine ⟨fun j => (live j).card, ?_, ?_⟩
  · have a := card_le_card sub
    rw [card_biUnion unique, card_product, card_compl, card_univ, Fintype.card_bool,
      Nat.mul_comm] at a
    exact a
  · intro j
    let c (u : U) (p : ↥(live j)) := decide (x p.val j u ≠ 0)
    suffices (F.image (L j)).card ≤ Fintype.card (↥(live j) → Bool) by
      simpa only [Fintype.card_fun, Fintype.card_bool, Fintype.card_coe] using this
    apply codeBound F (L j) c
    intro u hu v hv eq
    have zero : ∀ p, y p j v * x p j u = 0 := by
      intro p
      apply Classical.byContradiction
      intro hn
      have hp : p ∈ live j := mem_filter.mpr ⟨mem_univ _, u, hu, v, hv, hn⟩
      have xu : x p j u ≠ 0 := fun z => hn (by rw [z, mul_zero])
      have xv : x p j v ≠ 0 := by
        have H := congrFun eq ⟨p, hp⟩
        simpa [c, xu] using H
      exact hn (by rw [(mul_eq_zero.mp (kill p j v j v rfl)).resolve_right xv, zero_mul])
    apply sub_eq_zero.mp
    rw [← diag]
    exact sum_eq_zero fun i _ => by rw [gate, zero, zero, add_zero]

#print axioms atEntry
#print axioms splitZero
#print axioms codeBound
#print axioms budget
end
end ColumnBits
