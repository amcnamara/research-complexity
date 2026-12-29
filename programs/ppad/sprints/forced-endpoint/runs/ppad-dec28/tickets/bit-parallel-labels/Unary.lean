import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Pi

/-! A locality-one graph cannot realize the product of two three-answer
graphs. We use triple XOR as in the bit-partition argument, then halve
a nontrivial closed set by a coordinate on which two words disagree. -/
namespace UnaryProduct

open Finset

variable {ι : Type}
abbrev Word (ι : Type) := ι → Bool

def tri (a b c : Word ι) : Word ι := fun i => a i ^^ b i ^^ c i

def Closed (s : Finset (Word ι)) : Prop :=
  ∀ a ∈ s, ∀ b ∈ s, ∀ c ∈ s, tri a b c ∈ s

theorem power (s : Finset (Word ι)) (cs : Closed s) :
    s.card = 0 ∨ ∃ d : ℕ, s.card = 2^d := by
  classical
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases large : 1 < s.card
    case neg =>
      by_cases e : s.card = 0
      · exact .inl e
      · exact .inr ⟨0, by simp; omega⟩
    obtain ⟨a, ha, b, hb, ne⟩ := one_lt_card.mp large
    obtain ⟨i, diff⟩ := Function.ne_iff.mp ne
    let t := s.filter fun x => x i = a i
    have sub : t ⊆ s := filter_subset _ _
    have strict : t ⊂ s :=
      ⟨sub, fun h => diff (mem_filter.mp (h hb)).2.symm⟩
    have small : Closed t := by
      intro u hu v hv w hw
      refine mem_filter.mpr ⟨cs _ (sub hu) _ (sub hv) _ (sub hw), ?_⟩
      simp only [tri, (mem_filter.mp hu).2, (mem_filter.mp hv).2, (mem_filter.mp hw).2]
      cases a i <;> rfl
    have flip (x : Word ι) : (tri a b x) i = a i ↔ x i ≠ a i := by
      unfold tri
      cases hx : x i <;> cases ha' : a i <;> cases hb' : b i <;>
        simp_all only [Bool.xor_true, Bool.xor_false, Bool.not_true,
          Bool.not_false, ne_eq, not_true_eq_false, not_false_eq_true,
          Bool.false_eq_true, Bool.true_eq_false, iff_self]
    have inv (x : Word ι) : tri a b (tri a b x) = x := by
      funext j
      unfold tri
      cases a j <;> cases b j <;> cases x j <;> rfl
    have halves : t.card = (s \ t).card := by
      apply card_nbij' (tri a b) (tri a b)
      · intro x hx
        refine mem_sdiff.mpr ⟨cs _ ha _ hb _ (sub hx), fun h => ?_⟩
        exact (flip x).mp (mem_filter.mp h).2 (mem_filter.mp hx).2
      · intro x hx
        obtain ⟨hs, ht⟩ := mem_sdiff.mp hx
        exact mem_filter.mpr ⟨cs _ ha _ hb _ hs, (flip x).mpr
          (fun he => ht (mem_filter.mpr ⟨hs, he⟩))⟩
      · exact fun x _ => inv x
      · exact fun x _ => inv x
    have tot := card_sdiff_add_card_inter s t
    rw [inter_eq_right.mpr sub] at tot
    rcases ih t strict small with h | ⟨d, h⟩
    · omega
    · exact .inr ⟨d + 1, by rw [pow_succ]; omega⟩

def Unary (f : Word ι → Word ι) : Prop :=
  ∀ i, ∃ j, ∃ op : Bool → Bool, ∀ x, f x i = op (x j)

theorem preserves {f : Word ι → Word ι} (hf : Unary f) (a b c : Word ι) :
    f (tri a b c) = tri (f a) (f b) (f c) := by
  funext i
  obtain ⟨j, q, h⟩ := hf i
  simp only [tri, h]
  cases a j <;> cases b j <;> cases c j <;> simp <;>
    cases q true <;> cases q false <;> rfl

variable [Fintype ι] [DecidableEq ι]

def fixed (s p : Word ι → Word ι) : Finset (Word ι) :=
  univ.filter fun x => s (p x) = x

theorem closed_fixed {s p : Word ι → Word ι} (hs : Unary s) (hp : Unary p) :
    Closed (fixed s p) := by
  simp only [Closed, fixed, mem_filter, mem_univ, true_and]
  intro x hx y hy z hz
  rw [preserves hp, preserves hs, hx, hy, hz]

theorem small_residue (r : ℕ) (h : r = 0 ∨ ∃ d : ℕ, r = 2^d) :
    r % 16 = 0 ∨ r % 16 = 1 ∨ r % 16 = 2 ∨ r % 16 = 4 ∨ r % 16 = 8 := by
  rcases h with rfl | ⟨d, rfl⟩
  · decide
  match d with
  | 0 | 1 | 2 | 3 => decide
  | k + 4 =>
    left
    rw [pow_add]
    exact Nat.mod_eq_zero_of_dvd ⟨2^k, Nat.mul_comm _ 16⟩

theorem no_five {s p : Word ι → Word ι} (hs : Unary s) (hp : Unary p) :
    (fixed s p \ fixed p s).card ≠ 5 := by
  have a := closed_fixed hs hp
  have b := closed_fixed hp hs
  have c : Closed (fixed s p ∩ fixed p s) := by
    intro x hx y hy z hz
    simp only [mem_inter] at hx hy hz ⊢
    exact ⟨a _ hx.1 _ hy.1 _ hz.1, b _ hx.2 _ hy.2 _ hz.2⟩
  have hb := small_residue _ (power _ a)
  have hi := small_residue _ (power _ c)
  have tot := card_sdiff_add_card_inter (fixed s p) (fixed p s)
  omega

theorem mem_fixed (s p : Word ι → Word ι) (x : Word ι) :
    x ∈ fixed s p ↔ s (p x) = x := by simp [fixed]

theorem equal_ports (s p : Word ι → Word ι) :
    (fixed s p).card = (fixed p s).card := by
  apply card_nbij' p s
  · intro x hx
    rw [mem_fixed] at hx ⊢
    rw [hx]
  · intro x hx
    rw [mem_fixed] at hx ⊢
    rw [hx]
  · exact fun x hx => (mem_fixed s p x).mp hx
  · exact fun x hx => (mem_fixed p s x).mp hx

def answers (s p : Word ι → Word ι) (r : Word ι) :=
  ((fixed s p \ fixed p s) ∪ (fixed p s \ fixed s p)).erase r

theorem no_nine {s p : Word ι → Word ι} (hs : Unary s) (hp : Unary p)
    (r : Word ι) (hprev : p r = r) (hstep : s r ≠ r) (hfirst : p (s r) = r) :
    (answers s p r).card ≠ 9 := by
  have root : r ∈ (fixed s p \ fixed p s) ∪ (fixed p s \ fixed s p) := by
    apply mem_union_right
    rw [mem_sdiff, mem_fixed, mem_fixed, hprev]
    exact ⟨hfirst, hstep⟩
  have dj : Disjoint (fixed s p \ fixed p s) (fixed p s \ fixed s p) :=
    disjoint_left.mpr fun _ a b => (mem_sdiff.mp a).2 (mem_sdiff.mp b).1
  unfold answers
  rw [card_erase_of_mem root, card_union_of_disjoint dj]
  have ha := card_sdiff_add_card_inter (fixed s p) (fixed p s)
  have hb := card_sdiff_add_card_inter (fixed p s) (fixed s p)
  rw [inter_comm] at hb
  have he := equal_ports s p
  have bad := no_five hs hp
  omega

#print axioms power
#print axioms no_five
#print axioms no_nine
end UnaryProduct
