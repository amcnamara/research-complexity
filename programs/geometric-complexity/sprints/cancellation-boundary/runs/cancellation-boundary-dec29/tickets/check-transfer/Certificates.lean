import Buckets
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.EquivFin

/- Turn the four kinds of positive slack witness into a cover.
   The geometric hypothesis goes into the equivalence in 'bound'.
   There is no count of odd cuts and no choice of matching per row. -/

open Finset
namespace TransferCheck
abbrev Word (n : ℕ) := Finset (Fin n)
abbrev Pair (e : ℕ) := ↥((univ : Finset (Fin e)).powersetCard 2)
abbrev Triple := Bool × Bool × Bool
abbrev Witness (e h : ℕ) := Unit ⊕ Fin e ⊕ Pair e ⊕ (Fin h × Triple)

def budget (e h : ℕ) := 1 + e + e.choose 2 + 8 * h

theorem count (e h : ℕ) : Fintype.card (Witness e h) = budget e h := by
  simp [budget, Witness, Pair, Triple, Fintype.card_coe, card_powersetCard]
  omega

structure Data (n e h : ℕ) where
  used : Word n → Word e
  pattern : Word n → Fin h → Triple
  strict : Word n → Prop
  absent : Word n → Fin e → Prop
  tight : Word n → Word e → Prop
  loss : Word n → Fin h → Triple → Prop

variable {n e h : ℕ} (d : Data n e h)

def positive (a b : Word n) : Prop :=
  d.strict a ∨ (∃ i ∈ d.used b, d.absent a i) ∨
    (∃ c, d.tight a c ∧ 2 ≤ (c ∩ d.used b).card) ∨
    (∃ i, d.loss a i (d.pattern b i))

def row : Witness e h → Word n → Prop
  | .inl _, a => d.strict a
  | .inr (.inl i), a => d.absent a i
  | .inr (.inr (.inl p)), a => ∃ c, d.tight a c ∧ p.val ⊆ c
  | .inr (.inr (.inr t)), a => d.loss a t.1 t.2

def col : Witness e h → Word n → Prop
  | .inl _, _ => True
  | .inr (.inl i), b => i ∈ d.used b
  | .inr (.inr (.inl p)), b => p.val ⊆ d.used b
  | .inr (.inr (.inr t)), b => d.pattern b t.1 = t.2

theorem separate (a b : Word n) :
    positive d a b ↔ ∃ w, row d w a ∧ col d w b := by
  constructor
  · rintro (s | ⟨i,u,l⟩ | ⟨c,t,z⟩ | ⟨i,l⟩)
    · exact ⟨.inl (),s,trivial⟩
    · exact ⟨.inr (.inl i),l,u⟩
    · obtain ⟨p,sub,sz⟩ := exists_subset_card_eq z
      have mem : p ∈ (univ : Word e).powersetCard 2 :=
        mem_powersetCard.mpr ⟨subset_univ _,sz⟩
      obtain ⟨pc,pu⟩ := subset_inter_iff.mp sub
      exact ⟨.inr (.inr (.inl ⟨p,mem⟩)),⟨c,t,pc⟩,pu⟩
    · exact ⟨.inr (.inr (.inr (i,d.pattern b i))),l,rfl⟩
  · rintro ⟨(_ | i | p | t),l,u⟩
    · exact .inl l
    · exact .inr (.inl ⟨i,u,l⟩)
    · obtain ⟨c,tc,pc⟩ := l
      have bound := card_le_card (subset_inter pc (show p.val ⊆ d.used b from u))
      rw [(mem_powersetCard.mp p.property).2] at bound
      exact .inr (.inr (.inl ⟨c,tc,bound⟩))
    · refine .inr (.inr (.inr ⟨t.1,?_⟩))
      rw [show d.pattern b t.1 = t.2 from u]
      exact l

theorem cover {f : Finset (Word n)}
    (ok : ∀ a b, b ∈ f → ((a ∩ b).card ≠ 1 ↔ positive d a b)) :
    PortBuckets.HasCover f (budget e h) := by
  let equiv := Fintype.equivFinOfCardEq (count e h)
  refine ⟨fun j => row d (equiv.symm j),fun j => col d (equiv.symm j),?_⟩
  intro a b hb
  rw [ok a b hb, separate]
  constructor
  · rintro ⟨w,hw⟩
    exact ⟨equiv w,by simpa using hw⟩
  · rintro ⟨j,hj⟩
    exact ⟨equiv.symm j,hj⟩

def volume (n k : ℕ) :=
  ∑ j ∈ (range (n+1)).filter (fun j => 3^j ≤ k * 2^j), n.choose j

theorem bySize (n k : ℕ) :
    (univ.filter (fun s : Word n => 3^s.card ≤ k * 2^s.card)).card = volume n k := by
  let t := (range (n+1)).filter (fun j => 3^j ≤ k * 2^j)
  have eq : (univ.filter (fun s : Word n => 3^s.card ≤ k * 2^s.card)) =
      (univ.filter (fun s : Word n => s.card ∈ t)) := by
    ext s
    have h : s.card < n+1 := Nat.lt_succ_of_le (by simpa using card_le_univ s)
    simp [t, h]
  rw [eq, ← sum_card_fiberwise_eq_card_filter univ t Finset.card]
  refine sum_congr rfl ?_
  intro j _
  have f : univ.filter (fun s : Word n => s.card = j) =
      (univ : Word n).powersetCard j := by ext; simp
  rw [f, card_powersetCard, card_univ, Fintype.card_fin]

theorem bound {r E m : ℕ} (bucket : Word r → Finset (Word n))
    (full : ∀ b, ∃ j, b ∈ bucket j) (d : Word r → Data n e h)
    (ok : ∀ j a b, b ∈ bucket j → ((a ∩ b).card ≠ 1 ↔ positive (d j) a b))
    (he : e ≤ E) (hh : h ≤ m) :
    2^n ≤ 2^r * volume n (budget E m) := by
  have p := PortBuckets.price bucket full (fun j => cover (d j) (ok j))
  rw [← bySize]
  have le : budget e h ≤ budget E m := by
    have := Nat.choose_le_choose 2 he
    unfold budget
    omega
  refine p.trans (Nat.mul_le_mul_left _ (card_le_card ?_))
  intro s hs
  exact mem_filter.mpr ⟨mem_univ _,(mem_filter.mp hs).2.trans (Nat.mul_le_mul_right _ le)⟩

#print axioms count
#print axioms separate
#print axioms cover
#print axioms bySize
#print axioms bound
end TransferCheck
