import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Push

/- An equation index is a subset of the original checks. Length counts
   checks, supp records the unmarked variables of odd multiplicity,
   and fails is the residual after substituting the fixed marks. -/
namespace Marked

variable {I E : Type} [DecidableEq I]

structure Equations (I E : Type) [DecidableEq I] where
  len : E → ℕ
  supp : E → Finset I
  fails : E → (I → Bool) → Bool
  combine : E → E → E
  zero : ∀ e, len e = 0 → ∀ x, fails e x = false
  length : ∀ e f, len (combine e f) ≤ len e + len f
  cancel : ∀ e f i, i ∈ supp (combine e f) ↔
    (i ∈ supp e ∧ i ∉ supp f) ∨ (i ∈ supp f ∧ i ∉ supp e)
  value : ∀ e f x, fails (combine e f) x = (fails e x ^^ fails f x)
  fixed : ∀ e i x, i ∉ supp e →
    fails e (Function.update x i (!x i)) = fails e x
  flip : ∀ e i x, i ∈ supp e →
    fails e (Function.update x i (!x i)) = !fails e x

variable (L : Equations I E) (k : ℕ)

def Expands : Prop :=
  ∀ e, 0 < L.len e → L.len e ≤ k+k → L.len e < (L.supp e).card

def Good (s : Finset I) (x : I → Bool) : Prop :=
  ∀ e, L.len e ≤ k → L.supp e ⊆ s → L.fails e x = false

theorem empty (grow : Expands L k) (x : I → Bool) : Good L k ∅ x := by
  intro e low fits
  by_cases h : L.len e = 0
  · exact L.zero e h x
  have one := grow e (Nat.pos_of_ne_zero h) (by omega)
  have two := Finset.card_le_card fits
  rw [Finset.card_empty] at two
  omega

theorem restrict {s t : Finset I} {x : I → Bool} (sub : s ⊆ t)
    (ok : Good L k t x) : Good L k s x :=
  fun e h h' => ok e h (h'.trans sub)

theorem step (grow : Expands L k) (s : Finset I) (i : I) (x : I → Bool)
    (size : s.card ≤ k) (ok : Good L k s x) :
    Good L k (insert i s) x ∨
      Good L k (insert i s) (Function.update x i (!x i)) := by
  classical
  by_contra h
  unfold Good at h
  push_neg at h
  obtain ⟨⟨e,le,se,ne⟩,⟨f,lf,sf,nf⟩⟩ := h
  have ie : i ∈ L.supp e := by
    by_contra h'
    exact ne (ok e le (fun a ha => (Finset.mem_insert.mp (se ha)).resolve_left
      (by rintro rfl; exact h' ha)))
  by_cases iF : i ∈ L.supp f
  · have clean : L.supp (L.combine e f) ⊆ s := by
      intro a ha
      rcases (L.cancel e f a).mp ha with ⟨m,n⟩ | ⟨m,n⟩
      · exact (Finset.mem_insert.mp (se m)).resolve_left (by rintro rfl; exact n iF)
      · exact (Finset.mem_insert.mp (sf m)).resolve_left (by rintro rfl; exact n ie)
    have short : L.len (L.combine e f) ≤ k := by
      by_contra h'
      have upper := L.length e f
      have expand := grow (L.combine e f) (by omega) (by omega)
      have bound := Finset.card_le_card clean
      omega
    have eq := ok (L.combine e f) short clean
    rw [L.value] at eq
    rw [L.flip f i x iF] at nf
    cases h₁ : L.fails e x <;> cases h₂ : L.fails f x <;> simp_all
  · have eq := ok f lf (fun a ha => (Finset.mem_insert.mp (sf ha)).resolve_left
      (by rintro rfl; exact iF ha))
    have eq' : L.fails f (Function.update x i (!x i)) = L.fails f x := by
      exact L.fixed f i x iF
    exact nf (eq'.trans eq)

theorem extend (grow : Expands L k) (s t : Finset I) (x : I → Bool)
    (ok : Good L k s x) (size : (s ∪ t).card ≤ k) :
    ∃ y, Good L k (s ∪ t) y ∧ ∀ i ∈ s, x i = y i := by
  induction t using Finset.induction_on with
  | empty =>
    rw [Finset.union_empty]
    exact ⟨x,ok,fun _ _ => rfl⟩
  | @insert i t hi ih =>
    rw [Finset.union_insert] at size ⊢
    have bound := le_trans (Finset.card_le_card (Finset.subset_insert i (s ∪ t))) size
    obtain ⟨y, h, agree⟩ := ih bound
    by_cases old : i ∈ s ∪ t
    · rw [Finset.insert_eq_of_mem old]
      exact ⟨y, h, agree⟩
    rcases step L k grow (s ∪ t) i y bound h with yes | no
    · exact ⟨y,yes,agree⟩
    refine ⟨_,no,?_⟩
    intro j hj
    have distinct : j ≠ i := by
      intro eq
      apply old
      exact Finset.mem_union.mpr (Or.inl (eq ▸ hj))
    rw [Function.update_of_ne distinct, agree j hj]

#print axioms empty
#print axioms restrict
#print axioms step
#print axioms extend
end Marked
