import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Union
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/- The completion z is fixed before the final set of live coordinates.
   A certificate P x can depend on the whole input x. The list of
   candidates constructed below depends on P and z alone. -/
namespace AdaptiveExposure
open Finset

variable {E T : Type} [DecidableEq E]
abbrev Word (E : Type) := E → Bool
abbrev Paths (E : Type) := Word E → Finset E

def certifies (F : Word E → T) (P : Paths E) : Prop :=
  ∀ x y, (∀ e ∈ P x, x e = y e) → F x = F y

def follows (z : Word E) (D : Finset E) (x : Word E) : Prop :=
  ∀ e, e ∉ D → x e = z e

def relevant (F : Word E → T) (z : Word E) (D : Finset E) (e : E) : Prop :=
  ∃ x y, follows z D x ∧ follows z D y ∧ (∀ i, i ≠ e → x i = y i) ∧ F x ≠ F y

def change (z : Word E) (B : Finset E) : Word E :=
  fun i => if i ∈ B then !z i else z i

def options (P : Paths E) (z : Word E) (A : Finset E) :=
  A.powerset.biUnion (fun B => P (change z B))

theorem number (P : Paths E) (z : Word E) (A : Finset E) (K : ℕ)
    (few : ∀ x, (P x).card ≤ K) :
    (options P z A).card ≤ 2^A.card * K := by
  unfold options
  refine card_biUnion_le.trans ?_
  simpa [card_powerset] using
    sum_le_card_nsmul A.powerset (fun B => (P (change z B)).card) K (fun _ _ => few _)

-- If no new live coordinate appears in any of the tested certificates,
-- the transcript already depends only on A throughout the restricted cube.
theorem nextEdge {F : Word E → T} {P : Paths E} {z : Word E}
    {D A : Finset E} {e : E} (ok : certifies F P)
    (active : relevant F z D e) (miss : e ∉ A) :
    ∃ i ∈ options P z A, i ∈ D ∧ i ∉ A := by
  obtain ⟨x,y,hx,hy,same,diff⟩ := active
  let B := A.filter (fun i => x i ≠ z i)
  have sub : B ⊆ A := filter_subset _ _
  have onA (i : E) (h : i ∈ A) : change z B i = x i := by
    cases a : x i <;> cases b : z i <;> simp [change, B, h, a, b]
  by_contra h
  apply diff
  have both (i : E) (hi : i ∈ P (change z B)) :
      change z B i = x i ∧ change z B i = y i := by
    by_cases mem : i ∈ A
    · exact ⟨onA i mem, (onA i mem).trans (same i (fun he => miss (he ▸ mem)))⟩
    · have fixed : i ∉ D := fun live =>
        h ⟨i, mem_biUnion.mpr ⟨B, mem_powerset.mpr sub, hi⟩, live, mem⟩
      have outside : i ∉ B := fun m => mem (sub m)
      simp [change, outside, hx i fixed, hy i fixed]
  exact (ok _ x (fun i hi => (both i hi).1)).symm.trans
    (ok _ y (fun i hi => (both i hi).2))

def lists (P : Paths E) (z : Word E) : ℕ → Finset (Finset E)
  | 0 => {∅}
  | j+1 => (lists P z j).biUnion fun A =>
      (options P z A).image (fun e => insert e A)

def count (K : ℕ) : ℕ → ℕ
  | 0 => 1
  | j+1 => count K j * (2^j * K)

theorem bounded (P : Paths E) (z : Word E) (K : ℕ)
    (few : ∀ x, (P x).card ≤ K) (j : ℕ) :
    (lists P z j).card ≤ count K j ∧ ∀ A ∈ lists P z j, A.card ≤ j := by
  induction j with
  | zero => simp [lists, count]
  | succ j ih =>
    rw [lists, count]
    constructor
    · refine card_biUnion_le.trans ?_
      refine le_trans (sum_le_card_nsmul _ _ (2^j * K) ?_) ?_
      · intro A hA
        exact card_image_le.trans ((number P z A K few).trans
          (Nat.mul_le_mul_right K (Nat.pow_le_pow_right (by decide) (ih.2 A hA))))
      · simpa using Nat.mul_le_mul_right (2^j * K) ih.1
    · intro A hA
      obtain ⟨B,hB,h⟩ := mem_biUnion.mp hA
      obtain ⟨e,_,rfl⟩ := mem_image.mp h
      exact (card_insert_le _ _).trans (Nat.succ_le_succ (ih.2 B hB))

-- Each listed set of the requested size gives a small witness event
-- in the final vertex experiment. The set need not equal the support.
theorem witnesses {F : Word E → T} {P : Paths E} {z : Word E} {D S : Finset E}
    (ok : certifies F P) (live : ∀ e ∈ S, relevant F z D e)
    (j : ℕ) (many : j ≤ S.card) :
    ∃ A ∈ lists P z j, A ⊆ D ∧ A.card = j := by
  induction j with
  | zero => exact ⟨∅, by simp [lists], empty_subset _, rfl⟩
  | succ j ih =>
    obtain ⟨A,hA,sub,size⟩ := ih (by omega)
    have missing : ∃ e ∈ S, e ∉ A := by
      by_contra bad
      have le : S ⊆ A := by
        intro i hi
        by_contra h
        exact bad ⟨i,hi,h⟩
      have := card_le_card le
      omega
    obtain ⟨e,he,miss⟩ := missing
    obtain ⟨i,hi,hD,new⟩ := nextEdge ok (live e he) miss
    refine ⟨insert i A, ?_, insert_subset_iff.mpr ⟨hD,sub⟩, ?_⟩
    · rw [lists]
      exact mem_biUnion.mpr ⟨A,hA,mem_image.mpr ⟨i,hi,rfl⟩⟩
    · simp [new, size]

#print axioms nextEdge
#print axioms bounded
#print axioms witnesses
end AdaptiveExposure
