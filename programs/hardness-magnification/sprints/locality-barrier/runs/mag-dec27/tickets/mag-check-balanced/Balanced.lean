import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Algebra.Group.Basic
import Mathlib.Data.Fintype.Card

/-!
A suffix with bit false and one with bit true make a balanced swap.
Q indexes exterior prefixes, T indexes suffixes, G models the pair
of affine coefficients under bitwise addition.
-/

namespace BalancedCheck
open Finset

variable {Q T G : Type*} [AddCommGroup G]

omit [AddCommGroup G] in
private theorem twin [Fintype G] (color : T → G) (side : T → Bool) (b : Bool)
    (S : Finset T) (size : Fintype.card G < S.card)
    (same : ∀ x ∈ S, side x = b) :
    ∃ x, side x = b ∧ ∃ y, y ≠ x ∧ side y = b ∧ color y = color x := by
  classical
  by_contra no
  have inj : Set.InjOn color ↑S := by
    intro x hx y hy eq
    by_contra ne
    exact no ⟨y, same y hy, x, ne, same x hx, eq⟩
  have bound := card_le_card_of_injOn color (fun _ _ => mem_univ _) inj
  exact (not_le_of_gt size) (by simpa using bound)

/-- Keep only pairs with at least one endpoint of the anchor color on its side. -/
private def offered (c : Q → T → G) (side : T → Bool) (a b : Q → T) (g : G) : Prop :=
  ∃ q l r, side l = false ∧ side r = true ∧
    (c q l = c q (a q) ∨ c q r = c q (b q)) ∧ c q l + c q r = g

/-- All differences lie in any set closed under addition that contains the offers. -/
private theorem span (dbl : ∀ g : G, g + g = 0) (c : Q → T → G)
    (side : T → Bool) (a b : Q → T)
    (ha : ∀ q, side (a q) = false) (hb : ∀ q, side (b q) = true)
    (P : G → Prop) (plus : ∀ x y, P x → P y → P (x + y))
    (ok : ∀ g, offered c side a b g → P g) :
    ∀ q i j, P (c q i + c q j) := by
  intro q i j
  have join (x y z : G) (h : P (x+y)) (k : P (y+z)) : P (x+z) := by
    have p := plus _ _ h k
    rw [add_assoc, ← add_assoc y y, dbl, zero_add] at p
    exact p
  have linked (x : T) : P (c q x + c q (a q)) := by
    cases h : side x with
    | false =>
      apply join _ (c q (b q))
      · exact ok _ ⟨q, x, b q, h, hb q, Or.inr rfl, rfl⟩
      · rw [add_comm]
        exact ok _ ⟨q, a q, b q, ha q, hb q, Or.inl rfl, rfl⟩
    | true =>
      rw [add_comm]
      exact ok _ ⟨q, a q, x, ha q, h, Or.inl rfl, rfl⟩
  exact join _ _ _ (linked i) (by rw [add_comm]; exact linked j)

/-- Within one prefix, any shared endpoint of two different offers has
the repeated color on its side. Replace the endpoint on the second edge. -/
private theorem separate (c : T → G) (side : T → Bool) {a b l r s t : T}
    (ha : side a = false ∧ ∃ y, y ≠ a ∧ side y = false ∧ c y = c a)
    (hb : side b = true ∧ ∃ y, y ≠ b ∧ side y = true ∧ c y = c b)
    (hlr : c l = c a ∨ c r = c b) (hst : c s = c a ∨ c t = c b)
    (hs : side s = false) (ht : side t = true)
    (diff : c l + c r ≠ c s + c t) :
    ∃ s' t', side s' = false ∧ side t' = true ∧ l ≠ s' ∧ r ≠ t' ∧
      c s' + c t' = c s + c t := by
  have alt {x y u : T} {k : Bool}
      (h : side u = k ∧ ∃ v, v ≠ u ∧ side v = k ∧ c v = c u)
      (hy : side y = k) (forced : x = y → c y = c u) :
      ∃ z, side z = k ∧ x ≠ z ∧ c z = c y := by
    by_cases e : x = y
    · by_cases same : x = u
      · obtain ⟨v, ne, hv, eq⟩ := h.2
        exact ⟨v, hv, fun ev => ne (ev.symm.trans same), eq.trans (forced e).symm⟩
      · exact ⟨u, h.1, same, (forced e).symm⟩
    · exact ⟨y, hy, e, rfl⟩
  obtain ⟨s', hs', ne, es⟩ := alt (x := l) ha hs (by
    intro e
    subst l
    by_contra bad
    exact diff (by rw [hlr.resolve_left bad, hst.resolve_left bad]))
  obtain ⟨t', ht', nf, et⟩ := alt (x := r) hb ht (by
    intro e
    subst r
    by_contra bad
    exact diff (by rw [hlr.resolve_right bad, hst.resolve_right bad]))
  exact ⟨s', t', hs', ht', ne, nf, by rw [es, et]⟩

/-- For two bits, either every swap effect vanishes, one balanced pair
spans all effects, or two disjoint balanced pairs have different nonzero
effects. Opposite sides cannot share a suffix. -/
theorem pivots [Fintype G] [Fintype T] (four : Fintype.card G = 4)
    (dbl : ∀ g : G, g + g = 0) (c : Q → T → G) (side : T → Bool)
    (large : ∀ b, 4 < (univ.filter (fun i => side i = b)).card) :
    (∀ q i j, c q i + c q j = 0) ∨
    (∃ q l r, side l = false ∧ side r = true ∧ c q l + c q r ≠ 0 ∧
      ∀ v i j, c v i + c v j = 0 ∨ c v i + c v j = c q l + c q r) ∨
    (∃ q l r v s t, side l = false ∧ side r = true ∧ side s = false ∧ side t = true ∧
      c q l + c q r ≠ 0 ∧ c v s + c v t ≠ 0 ∧ c q l + c q r ≠ c v s + c v t ∧
      (q = v → l ≠ s ∧ r ≠ t)) := by
  classical
  have dup (k : Bool) (q : Q) :=
    twin (c q) side k (univ.filter fun i => side i = k)
      (four.symm ▸ large k) (fun _ h => (mem_filter.mp h).2)
  choose a ha using dup false
  choose b hb using dup true
  have gen := span dbl c side a b (fun q => (ha q).1) (fun q => (hb q).1)
  by_cases one : ∃ g, offered c side a b g ∧ g ≠ 0
  · right
    obtain ⟨g, ⟨q, l, r, hl, hr, first, rfl⟩, nz⟩ := one
    by_cases two : ∃ f, offered c side a b f ∧ f ≠ 0 ∧ c q l + c q r ≠ f
    · right
      obtain ⟨f, ⟨v, s, t, hs, ht, second, rfl⟩, nz', diff⟩ := two
      by_cases e : q = v
      · subst v
        obtain ⟨s', t', hs', ht', ne, nf, eq⟩ :=
          separate (c q) side (ha q) (hb q) first second hs ht diff
        exact ⟨q, l, r, q, s', t', hl, hr, hs', ht', nz, by rwa [eq], by rwa [eq],
          fun _ => ⟨ne, nf⟩⟩
      · exact ⟨q, l, r, v, s, t, hl, hr, hs, ht, nz, nz', diff, fun h => (e h).elim⟩
    · left
      refine ⟨q, l, r, hl, hr, nz, gen (fun g => g = 0 ∨ g = c q l + c q r) ?_ ?_⟩
      · intro x y hx hy
        rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;> simp [dbl]
      · intro f h
        by_cases z : f = 0
        · exact Or.inl z
        · exact Or.inr (by_contra fun ne => two ⟨f, h, z, Ne.symm ne⟩)
  · left
    apply gen (fun g => g = 0)
    · intro x y hx hy
      rw [hx, hy, zero_add]
    · intro g h
      exact by_contra fun ne => one ⟨g, h, ne⟩

#print axioms BalancedCheck.pivots

section Walk

variable {L X : Type*} [AddCommGroup X]

/-- A translated affine condition has been written as a linear equation
with right side u i. At a legal step, add the representative of i. -/
def legal (test : L → (X →+ G)) (u : L → G) (rep : L → X) :
    List L → X → Prop
  | [], _ => True
  | i :: tail, x => test i x = u i ∧ legal test u rep tail (x + rep i)

/-- Targets on the original start for a fixed ordered list. -/
def targets (test : L → (X →+ G)) (u : L → G) (rep : L → X) :
    List L → List (L × G)
  | [] => []
  | i :: tail => (i, u i) :: (targets test u rep tail).map
      (fun p => (p.1, p.2 - test p.1 (rep i)))

theorem fixedList (test : L → (X →+ G)) (u : L → G) (rep : L → X) (ls : List L) :
    (targets test u rep ls).length = ls.length ∧
    ∀ x, legal test u rep ls x ↔ ∀ p ∈ targets test u rep ls, test p.1 x = p.2 := by
  induction ls with
  | nil => simp [targets, legal]
  | cons i tail ih =>
    refine ⟨by simp [targets, ih.1], ?_⟩
    intro x
    rw [legal, ih.2]
    simp only [targets, List.forall_mem_cons, List.forall_mem_map, map_add, eq_sub_iff_add_eq]

theorem propagate (test : L → (X →+ G)) (u : L → G) (rep : L → X) (Y : X → Prop)
    (step : ∀ i x, test i x = u i → Y x → Y (x + rep i))
    (ls : List L) (x : X) (start : Y x) (ok : legal test u rep ls x) :
    Y (ls.foldl (fun y i => y + rep i) x) := by
  induction ls generalizing x with
  | nil => exact start
  | cons i tail ih =>
    rw [legal] at ok
    exact ih _ (step i x ok.1 start) ok.2

end Walk

#print axioms BalancedCheck.fixedList
#print axioms BalancedCheck.propagate

/-- Sum per-list comparisons before choosing a starting point. Sampling
seeds are uniform and draw may map different seeds to the same table. -/
theorem transfer {U S L : Type*}
    (states : Finset U) (seeds : Finset S) (lists : Finset L)
    (draw : S → U) (score : L → U → ℕ) (loss : ℕ) (ne : seeds.Nonempty)
    (compare : ∀ i ∈ lists,
      seeds.card * (∑ x ∈ states, score i x) ≤
        loss * states.card * (∑ s ∈ seeds, score i (draw s))) :
    ∃ s ∈ seeds, (∑ x ∈ states, ∑ i ∈ lists, score i x) ≤
      loss * states.card * (∑ i ∈ lists, score i (draw s)) := by
  let count (s : S) := ∑ i ∈ lists, score i (draw s)
  obtain ⟨s, hs, top⟩ := exists_max_image seeds count ne
  have summ := sum_le_sum compare
  rw [← mul_sum, ← mul_sum, sum_comm (s := lists) (t := states),
    sum_comm (s := lists) (t := seeds)] at summ
  have upper : (∑ r ∈ seeds, count r) ≤ seeds.card * count s := by
    simpa using sum_le_sum top
  have bound := summ.trans (Nat.mul_le_mul_left (loss * states.card) upper)
  rw [← Nat.mul_assoc, Nat.mul_comm (loss * states.card), Nat.mul_assoc] at bound
  exact ⟨s, hs, Nat.le_of_mul_le_mul_left bound (card_pos.mpr ne)⟩

#print axioms BalancedCheck.transfer

end BalancedCheck
