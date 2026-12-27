import Mathlib.FieldTheory.Finite.GaloisField
import Mathlib.Tactic.LinearCombination

/-! One seed per line. Inputs are fixed in the error count. The same
bucket rule is used on each word, with arbitrary seed dependence. -/

namespace Rare
open Finset
open scoped Classical
noncomputable section

variable {P : Type} [Fintype P] {C : Type}
abbrev Word (P : Type) := P → Bool

def weight (S : Finset P) (x : Word P) := ∑ p ∈ S, (x p).toNat

def pass (S : Finset P) (bucket : Word P → C) (x i : Word P) : Prop :=
  bucket x = bucket i ∧ weight S x % 2 = weight S i % 2 ∧ ∀ j, j ∉ S → x j = i j

def output (S : Finset P) (bucket : Word P → C) (x i : Word P) (V : Word P → Bool) :=
  if pass S bucket x i then V i else false

omit [Fintype P] in
theorem diagonal (S : Finset P) (bucket : Word P → C) (i : Word P) (V : Word P → Bool) :
    output S bucket i i V = V i := by simp [output,pass]

omit [Fintype P] in
theorem pair {S : Finset P} {bucket : Word P → C} {x i : Word P}
    (h : pass S bucket x i) (ne : x ≠ i) :
    ∃ p ∈ S, ∃ q ∈ S, x p ≠ i p ∧ x q ≠ i q ∧ p ≠ q := by
  obtain ⟨p,hp⟩ := Function.ne_iff.mp ne
  have mem : p ∈ S := Classical.byContradiction fun no => hp (h.2.2 _ no)
  by_contra! single
  have eq : weight (S.erase p) x = weight (S.erase p) i := by
    refine sum_congr rfl fun q hq => ?_
    obtain ⟨neq,sub⟩ := mem_erase.mp hq
    have e : x q = i q := Classical.byContradiction fun bad => neq (single p mem q sub hp bad).symm
    rw [e]
  have par := h.2.1
  unfold weight at par
  rw [← sum_erase_add _ _ mem,← sum_erase_add _ (fun j => (i j).toNat) mem] at par
  unfold weight at eq
  rw [eq] at par
  cases a : x p <;> cases b : i p <;> simp [a,b] at hp par <;> omega

variable {K : Type} [Field K]
def sampled (D : Finset K) (s : K × K) :=
  D.image (fun u => (u,s.1*u+s.2))

lemma sample_size (D : Finset K) (s : K × K) : (sampled D s).card = D.card :=
  card_image_of_injective _ fun _ _ eq => congrArg Prod.fst eq

lemma on_line {D : Finset K} {s p : K × K} (hp : p ∈ sampled D s) :
    s.1*p.1+s.2 = p.2 := by
  obtain ⟨u,_,rfl⟩ := mem_image.mp hp
  rfl

theorem unique_line {D : Finset K} {s r p q : K × K}
    (a : p ∈ sampled D s) (b : q ∈ sampled D s) (ne : p ≠ q)
    (c : p ∈ sampled D r) (d : q ∈ sampled D r) : s = r := by
  have cut : p.1 ≠ q.1 := by
    intro h
    apply ne
    exact Prod.ext h (by rw [← on_line a,← on_line b,h])
  have slope : s.1 = r.1 := by
    apply sub_eq_zero.mp
    apply (mul_eq_zero.mp (show (s.1-r.1)*(p.1-q.1) = 0 by
      linear_combination on_line a - on_line b - on_line c + on_line d)).resolve_right
    exact sub_ne_zero.mpr cut
  exact Prod.ext slope (add_left_cancel (a := r.1*p.1) (by rw [← slope,on_line a,slope,on_line c]))

variable [Fintype K]
theorem bad_seeds (D : Finset K) (bucket : K × K → Word (K × K) → C)
    (x i : Word (K × K)) (V : Word (K × K) → Bool) :
    (univ.filter fun s => output (sampled D s) (bucket s) x i V ≠
        (if x = i then V i else false)).card ≤ 1 := by
  by_cases e : x = i
  · simp [e,diagonal]
  have ok (s) (hs : output (sampled D s) (bucket s) x i V ≠
      (if x = i then V i else false)) : pass (sampled D s) (bucket s) x i := by
    by_contra no
    simp [output,no,e] at hs
  refine card_le_one.mpr ?_
  intro s hs r hr
  obtain ⟨p,a,q,b,hp,hq,ne⟩ := pair (ok s (mem_filter.mp hs).2) e
  have same := (ok r (mem_filter.mp hr).2).2.2
  exact unique_line a b ne (Classical.byContradiction fun h => hp (same _ h)) (Classical.byContradiction fun h => hq (same _ h))

theorem family (t c : ℕ) (ht : 2 ≤ t) (hc : c ≤ 2^(2*t)) :
    let K := GaloisField 2 (2*t)
    Nat.card (K × K) = 2^(4*t) ∧ ∃ D : Finset K, ∀ s : K × K, (sampled D s).card = c := by
  intro K
  have key : Nat.card K = 2^(2*t) := GaloisField.card _ _ (by omega)
  refine ⟨?_,?_⟩
  · rw [Nat.card_prod,key,← pow_add,show 2*t+2*t = 4*t by omega]
  letI := Fintype.ofFinite K
  have h : c ≤ (univ : Finset K).card := by
    rw [card_univ,← Nat.card_eq_fintype_card,key]
    exact hc
  obtain ⟨D,_,eq⟩ := le_card_iff_exists_subset_card.mp h
  exact ⟨D,fun s => (sample_size D s).trans eq⟩

#print axioms diagonal
#print axioms bad_seeds
#print axioms family
end
end Rare
