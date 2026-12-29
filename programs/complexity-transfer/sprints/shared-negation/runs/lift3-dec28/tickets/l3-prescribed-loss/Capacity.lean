import Budget
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.BigOperators.Ring.Finset

open Finset
namespace PrescribedLoss

/-- A second use of the odd multiple trick. Code a slot by its midpoint
in twice the budget scale. -/
def middle (D : Slot) := 2 * start D + len D

theorem midForm (D : Slot) : middle D = len D * (2 * D.index + 1) := by
  unfold middle start
  ring

theorem midSeparate {D E : Slot} (h : D.level < E.level) : middle D ≠ middle E := by
  intro eq
  have q : 2^(D.level+1) ∣ middle E :=
    (pow_dvd_pow 2 h).trans (by rw [midForm]; exact dvd_mul_right _ _)
  rw [← eq, pow_succ, midForm, ← show len D = 2^D.level from rfl] at q
  obtain ⟨t,ht⟩ := q
  rw [Nat.mul_assoc] at ht
  have := Nat.eq_of_mul_eq_mul_left (lenPos D) ht
  omega

theorem midInj : Function.Injective middle := by
  intro D E eq
  have h : D.level = E.level := by
    rcases lt_trichotomy D.level E.level with l|e|r
    · exact False.elim (midSeparate l eq)
    · exact e
    · exact False.elim (midSeparate r eq.symm)
  have dl : len D = len E := by unfold len; rw [h]
  apply distinct
  unfold middle at eq
  unfold expn
  omega

theorem slots (s : Finset Slot) (T : ℕ) (last : ∀ E ∈ s, stop E ≤ T) : s.card ≤ 2*T := by
  have h : s.card ≤ (range (2*T)).card := by
    apply card_le_card_of_injOn middle _ midInj.injOn
    intro D hd
    have b := last D hd
    have p := lenPos D
    rw [mem_range]
    unfold middle
    unfold stop at b
    omega
  simpa using h

/-- Conditions on the assignment in (3)-(5), before any word is chosen.
The function u gives the budget just before each position. -/
structure Layout (M : ℕ → ℕ → Prop) (T : ℕ) where
  s : Finset Slot
  u : ℕ → ℕ
  rank : ℕ → ℕ
  part : Slot → Finset ℕ
  mono : Monotone u
  last : ∀ E ∈ s, stop E ≤ T
  buffer : ∀ E ∈ s, ∀ p ∈ part E, u p + len E ≤ start E
  order : ∀ E ∈ s, ∀ i ∈ part E, ∀ p ∈ part E, i < p → rank i < rank p
  bound : ∀ E ∈ s, ∑ p ∈ part E, rank p ≤ 2^(5*len E)
  assign : ∀ i j, M i j → i < j → ∃ D ∈ s, i ∈ part D ∧
    (∀ E ∈ s, i ∈ part E → E = D) ∧ start D < u i + 2 * len D ∧
    stop D ≤ u (j+1) ∧ j ∉ s.biUnion part

variable {M : ℕ → ℕ → Prop} {T : ℕ}

def shade (g : Layout M T) (X : Finset ℕ) : Finset Slot × ℕ :=
  (g.s.filter (fun E => (g.part E ∩ X).card % 2 = 1),
    ∑ E ∈ g.s, price (score X g.part g.rank) E)

def colors (g : Layout M T) := g.s.powerset ×ˢ range (2^(6*T))

theorem capAt (g : Layout M T) (X : Finset ℕ) (E : Slot) (e : E ∈ g.s) :
    score X g.part g.rank E ≤ 2^(5*len E) :=
  (sum_le_sum_of_subset (f := g.rank) inter_subset_left).trans (g.bound E e)

theorem maps (g : Layout M T) (X : Finset ℕ) : shade g X ∈ colors g := by
  rw [colors, shade, mem_product]
  exact ⟨mem_powerset.mpr (filter_subset _ _), mem_range.mpr
    (lowSum _ _ _ g.last (capAt g X))⟩

theorem colorCount (g : Layout M T) : (colors g).card ≤ 2^(8*T) := by
  rw [colors, card_product, card_powerset, card_range, ← pow_add]
  have h := slots g.s T g.last
  exact pow_le_pow_right₀ (by decide) (by omega)

def Legal (M : ℕ → ℕ → Prop) (S : Finset (Finset ℕ)) : Prop :=
  ∀ X ∈ S, ∀ Y ∈ S, ∀ i j, M i j → i < j →
    (∀ p < i, p ∈ X ↔ p ∈ Y) →
    (∀ p < j, (p ∉ X ∧ p ∈ Y) ↔ p = i) → False

/-- This stronger property of one color class does not require bit j to drop. -/
theorem legalShade (g : Layout M T) (s : Finset (Finset ℕ)) (w : Finset Slot × ℕ) :
    Legal M (s.filter (fun X => shade g X = w)) := by
  intro X hx Y hy i j edge ij same only
  obtain ⟨D,d,atD,un,first,last,no⟩ := g.assign i j edge ij
  have eq : shade g X = shade g Y :=
    (mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm
  have equal := congrArg Prod.snd eq
  apply forbid g.s D g.u g.rank g.part X Y i j d atD un first g.buffer
      _ _ (g.order D d i atD) (capAt g X) _ ij same only equal
  · intro p _ h
    exact lt_of_not_ge (fun le => (not_le_of_gt h) (g.mono le))
  · intro p hp h
    have earlier : p < j+1 := lt_of_not_ge (fun le =>
      (not_le_of_gt h) (last.trans (g.mono le)))
    have ne : p ≠ j := fun eq' => no (eq' ▸ hp)
    omega
  · have iff : D ∈ (shade g X).1 ↔ D ∈ (shade g Y).1 := by rw [eq]
    simp only [shade, mem_filter, d, true_and] at iff
    omega

theorem populous {α β : Type} [DecidableEq β] (s : Finset α) (t : Finset β)
    (f : α → β) (map : ∀ a ∈ s, f a ∈ t) (ht : t.Nonempty) :
    ∃ b ∈ t, s.card ≤ t.card * (s.filter (fun a => f a = b)).card := by
  by_contra bad
  have fall : ∀ b ∈ t, t.card * (s.filter (fun a => f a = b)).card < s.card := by
    intro b hb
    exact lt_of_not_ge (fun ge => bad ⟨b,hb,ge⟩)
  obtain ⟨b,hb⟩ := ht
  have strict := sum_lt_sum (s := t)
    (f := fun v => t.card * (s.filter (fun a => f a = v)).card)
    (g := fun _ => s.card)
    (fun v hv => (fall v hv).le) ⟨b,hb,fall b hb⟩
  have total := card_eq_sum_card_fiberwise (f := f) (s := s) (t := t) map
  rw [← mul_sum, ← total, sum_const, nsmul_eq_mul, Nat.cast_id] at strict
  omega

/-- Apply at T = 3*f(k). The list is a set of words, each represented
by a subset of the k positions. No rounding assumption on its size. -/
theorem capacity (k f : ℕ) (g : Layout M (3*f)) :
    ∃ S ⊆ (range k).powerset, Legal M S ∧ 2^k ≤ 2^(24*f) * S.card := by
  obtain ⟨w,_,h⟩ := populous (range k).powerset (colors g) (shade g)
    (fun x _ => maps g x) ⟨_,maps g ∅⟩
  rw [card_powerset, card_range] at h
  refine ⟨_,filter_subset _ _,legalShade g _ w, h.trans ?_⟩
  exact Nat.mul_le_mul_right _ (by rw [show 24*f = 8*(3*f) by omega]; exact colorCount g)

#print axioms midInj
#print axioms slots
#print axioms maps
#print axioms colorCount
#print axioms legalShade
#print axioms populous
#print axioms capacity
end PrescribedLoss
