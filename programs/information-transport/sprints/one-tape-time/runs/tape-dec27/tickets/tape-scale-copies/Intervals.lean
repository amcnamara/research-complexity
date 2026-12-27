import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
A submitted word has two partitions into half-open intervals, one by
copy phrases and one by contributing visits with a possible fixed prefix.
A cut inside a copied phrase changes only its starting address.
-/
namespace CopyIntervals
open Finset

abbrev Span := ℕ × ℕ

def Owns (s : Span) (i : ℕ) : Prop := s.1 ≤ i ∧ i < s.2

def Unique (A : Finset Span) : Prop :=
  ∀ s ∈ A, ∀ t ∈ A, ∀ i, Owns s i → Owns t i → s = t

def start (st : Span × Span) : ℕ := max st.1.1 st.2.1

def parts (A B : Finset Span) : Finset (Span × Span) :=
  (A ×ˢ B).filter fun st => start st < min st.1.2 st.2.2

theorem refined (A B : Finset Span) (ha : Unique A) (hb : Unique B)
    (a0 : ∃ s ∈ A, s.1 = 0) (b0 : ∃ t ∈ B, t.1 = 0) :
    #(parts A B) + 1 ≤ #A + #B := by
  have left (st) (h : st ∈ parts A B) : Owns st.1 (start st) ∧ Owns st.2 (start st) := by
    obtain ⟨h₁, h₂⟩ := lt_min_iff.mp (mem_filter.mp h).2
    exact ⟨⟨le_max_left _ _, h₁⟩, le_max_right _ _, h₂⟩
  have inj : Set.InjOn start (parts A B) := by
    intro x hx y hy hxy
    have mx := mem_product.mp (mem_filter.mp hx).1
    have my := mem_product.mp (mem_filter.mp hy).1
    have h := left x hx
    rw [hxy] at h
    exact Prod.ext (ha _ mx.1 _ my.1 _ h.1 (left y hy).1)
      (hb _ mx.2 _ my.2 _ h.2 (left y hy).2)
  let U := A.image Prod.fst
  let V := B.image Prod.fst
  have sub : (parts A B).image start ⊆ U ∪ V := by
    intro i hi
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hi
    obtain ⟨hl, hr⟩ := mem_product.mp (mem_filter.mp hx).1
    unfold start
    rcases le_total x.1.1 x.2.1 with h|h
    · rw [max_eq_right h]
      exact mem_union_right _ (mem_image_of_mem _ hr)
    · rw [max_eq_left h]
      exact mem_union_left _ (mem_image_of_mem _ hl)
  have overlap : 0 ∈ U ∩ V := mem_inter.mpr ⟨mem_image.mpr a0, mem_image.mpr b0⟩
  have pos : 1 ≤ #(U ∩ V) := card_pos.mpr ⟨_, overlap⟩
  rw [← card_image_of_injOn inj]
  exact (Nat.add_le_add (card_le_card sub) pos).trans <|
    (card_union_add_card_inter U V).le.trans (Nat.add_le_add card_image_le card_image_le)

def addr (rev : Bool) (base : ℤ) (i : ℕ) : ℤ :=
  if rev then base - i else base + i

def bit (ref : ℤ → Bool) (rev flip : Bool) (base : ℤ) (i : ℕ) : Bool :=
  (ref (addr rev base i)).xor flip

theorem restrict_bit (ref : ℤ → Bool) (rev flip : Bool) (base : ℤ) (cut i : ℕ) :
    bit ref rev flip (addr rev base cut) i = bit ref rev flip base (cut + i) := by
  have eq : addr rev (addr rev base cut) i = addr rev base (cut + i) := by
    cases rev <;> simp [addr] <;> omega
  unfold bit
  rw [eq]

theorem aggregate {Q : Type*} (calls : Finset Q) (a b : Q → Finset Span)
    (visits : Q → ℕ) (V F : ℕ)
    (uniqueA : ∀ i ∈ calls, Unique (a i)) (uniqueB : ∀ i ∈ calls, Unique (b i))
    (leftA : ∀ i ∈ calls, ∃ s ∈ a i, s.1 = 0)
    (leftB : ∀ i ∈ calls, ∃ s ∈ b i, s.1 = 0)
    (pending : ∀ i ∈ calls, #(b i) ≤ visits i + 1)
    (count : ∑ i ∈ calls, #(a i) ≤ F)
    (used : ∑ i ∈ calls, visits i ≤ 2 * V) :
    ∑ i ∈ calls, #(parts (a i) (b i)) ≤ F + 2 * V := by
  have each (i) (hi : i ∈ calls) : #(parts (a i) (b i)) ≤ #(a i) + visits i := by
    have h := refined _ _ (uniqueA i hi) (uniqueB i hi) (leftA i hi) (leftB i hi)
    have h' := pending i hi
    omega
  refine (sum_le_sum each).trans ?_
  rw [sum_add_distrib]
  exact Nat.add_le_add count used

#print axioms refined
#print axioms restrict_bit
#print axioms aggregate

end CopyIntervals
