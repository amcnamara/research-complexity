import SlqWindow
import SlqPatch
import Mathlib.Combinatorics.Hall.Finite

/- Every region gets one store. Hall assigns disjoint labels to every
   request that must be honored there, and to all coordinate requests.
   No store chosen here has to work in a different region. -/
namespace SlqMatching
open Finset SlqQuery SlqWindow SlqPatch Submodule
noncomputable section
open scoped Classical

variable {u l H : ℕ} {S : Policy u}

theorem assign (h : Spread S u l H) (A : Finset (Request u)) (bound : A.card ≤ H) :
    ∃ f : (↥A × Fin u) → Index u, Function.Injective f ∧
      ∀ p, f p ∈ S p.1.val := by
  refine (all_card_le_biUnion_card_iff_existsInjective'
    (fun p : ↥A × Fin u => S p.1.val)).mp ?_
  intro B
  let T := B.image (fun p => p.1)
  let Y := T.image (fun a => a.val)
  have sub : Y ⊆ A := by
    intro a ha
    obtain ⟨b,_,rfl⟩ := mem_image.mp ha
    exact b.property
  have eq : Y.card = T.card := card_image_of_injective _ Subtype.val_injective
  have le : B.card ≤ (u+l)*Y.card := by
    have cover : B ⊆ T ×ˢ (univ : Finset (Fin u)) :=
      fun p hp => mem_product.mpr ⟨mem_image_of_mem _ hp,mem_univ _⟩
    have e := card_le_card cover
    rw [card_product,card_univ,Fintype.card_fin,Nat.mul_comm] at e
    rw [eq]
    exact e.trans (Nat.mul_le_mul_right _ (Nat.le_add_right _ _))
  refine le.trans ((h Y ((card_le_card sub).trans bound)).trans (card_le_card ?_))
  intro i hi
  obtain ⟨a,ha,hj⟩ := mem_biUnion.mp hi
  obtain ⟨t,ht,rfl⟩ := mem_image.mp ha
  obtain ⟨p,hp,rfl⟩ := mem_image.mp ht
  exact mem_biUnion.mpr ⟨p,hp,hj⟩

theorem simultaneous (h : Spread S u l H) (A : Finset (Request u)) (bound : A.card ≤ H) :
    ∃ D : Store u, ∀ a ∈ A, ∀ z : Fin u → ℝ,
      (fun i j => ((a i).val : ℝ) * z j) ∈ span ℝ (D '' (S a : Set (Index u))) := by
  obtain ⟨f,inj,uses⟩ := assign h A bound
  let d (p : ↥A × Fin u) : Square u :=
    fun i j => if p.2 = j then ((p.1.val i).val : ℝ) else 0
  let D : Store u := Function.extend f d (fun _ => 0)
  have fixed (p) : D (f p) = d p := inj.extend_apply _ _ _
  refine ⟨D,fun a ha z => ?_⟩
  let p (j : Fin u) : ↥A × Fin u := (⟨a,ha⟩,j)
  have eq : (fun i j => ((a i).val : ℝ) * z j) =
      ∑ j, z j • D (f (p j)) := by
    funext i j
    simp only [sum_apply,Pi.smul_apply,smul_eq_mul,fixed]
    simp [d,p,mul_ite,mul_comm]
  rw [eq]
  apply Submodule.sum_mem
  intro j _
  exact Submodule.smul_mem _ _
    (subset_span (Set.mem_image_of_mem D (show f (p j) ∈ (S a : Set (Index u)) from uses _)))

theorem regional (hu : 2 ≤ u) (h : Spread S u l H) (hl : 0 < l)
    (cap : u^2+l*u ≤ l*H) : Windows S := by
  intro X hx
  obtain ⟨A,best,_,room⟩ := select h hl ((Nat.add_le_add_right hx _).trans cap)
  have hp : 1 < u^4 := by
    simpa using Nat.pow_lt_pow_left (show 1 < u by omega) (by decide : 4 ≠ 0)
  let e (i : Fin u) : Request u := fun j => if i = j then ⟨1,hp⟩ else ⟨0,by omega⟩
  let B := A ∪ univ.image e
  have sz : B.card ≤ H := by
    have le : (univ.image e).card ≤ u := by simpa using card_image_le (s := univ) (f := e)
    exact (card_union_le _ _).trans ((Nat.add_le_add_left le _).trans room)
  obtain ⟨D,hd⟩ := simultaneous h B sz
  let P : Policy u := fun a => if a ∈ A then S a else univ
  refine ⟨D,P,?_,fun a ha => if_pos (hits best (by omega) ha)⟩
  intro a z
  by_cases ha : a ∈ A
  · rw [show P a = S a from if_pos ha]
    exact hd a (mem_union_left _ ha) z
  rw [show P a = univ from if_neg ha]
  let part (i : Fin u) : Square u :=
    fun j k => (((e i) j).val : ℝ) * (((a i).val : ℝ) * z k)
  have eq : (fun i j => ((a i).val : ℝ) * z j) = ∑ i, part i := by
    funext i j
    simp [sum_apply,part,e,ite_mul,apply_ite]
  rw [eq]
  apply Submodule.sum_mem
  intro i _
  have mem : e i ∈ B := mem_union_right _ (mem_image_of_mem _ (mem_univ i))
  exact Submodule.span_mono (Set.image_mono (show (S (e i) : Set (Index u)) ⊆
    (univ : Finset (Index u)) from fun x _ => mem_univ x))
    (hd (e i) mem (fun k => ((a i).val : ℝ) * z k))

#print axioms assign
#print axioms simultaneous
#print axioms regional
end
end SlqMatching
