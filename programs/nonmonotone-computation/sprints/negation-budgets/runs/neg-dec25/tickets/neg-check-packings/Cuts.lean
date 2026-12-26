import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith

/-! Cut checks for the simultaneous packing question. -/
open Finset
namespace PackingCuts

variable {V : Type} [DecidableEq V]

/-- An ordered pair of sets (block, piece). Count directed edges from
the piece to the rest of the block. Use both arcs of every host edge. -/
def arcs (E : Finset (V × V)) (p : Finset V × Finset V) :=
  E.filter fun e => e.1 ∈ p.2 ∧ e.2 ∈ p.1 ∧ e.2 ∉ p.2

/-- If all pieces have size at most half a block and no earlier internal
edge leaves one of them inside that block, expansion charges distinct arcs.
Equal sizes may have multiple disjoint blocks and pieces. -/
theorem earlier (E : Finset (V × V)) (P : Finset (Finset V × Finset V)) (s t : ℕ)
    (part : ∀ p ∈ P, p.2 ⊆ p.1 ∧ 2 * #p.2 ≤ #p.1)
    (same : ∀ p ∈ P, ∀ q ∈ P, #p.1 = #q.1 → p ≠ q → Disjoint p.2 q.2)
    (closed : ∀ p ∈ P, ∀ q ∈ P, #q.1 < #p.1 → ∀ e ∈ E,
      e.1 ∈ q.1 → e.2 ∈ q.1 → e.1 ∈ p.2 → e.2 ∈ p.1 → e.2 ∈ p.2)
    (expands : ∀ p ∈ P, ∀ A ⊆ p.1, 2 * #A ≤ #p.1 →
      s * #A ≤ t * #(arcs E (p.1,A))) :
    s * (∑ p ∈ P, #p.2) ≤ t * #E := by
  have fresh (p) (hp : p ∈ P) (q) (hq : q ∈ P) (lt : #q.1 < #p.1) :
      Disjoint (arcs E p) (arcs E q) := by
    apply disjoint_left.mpr
    intro e h k
    obtain ⟨he,hx,hy,hn⟩ := mem_filter.mp h
    obtain ⟨_,hx',hy',_⟩ := mem_filter.mp k
    exact hn (closed p hp q hq lt e he ((part q hq).1 hx') hy' hx hy)
  have dj : (P : Set (Finset V × Finset V)).PairwiseDisjoint (arcs E) := by
    intro p hp q hq ne
    rcases Nat.lt_trichotomy (#p.1) (#q.1) with lt | eq | gt
    · exact (fresh q hq p hp lt).symm
    · exact disjoint_left.mpr fun _ h k =>
        disjoint_left.mp (same p hp q hq eq ne) (mem_filter.mp h).2.1 (mem_filter.mp k).2.1
    · exact fresh p hp q hq gt
  have incl : P.biUnion (arcs E) ⊆ E := biUnion_subset.mpr fun p _ => filter_subset _ _
  calc
    _ = ∑ p ∈ P, s * #p.2 := mul_sum _ _ _
    _ ≤ ∑ p ∈ P, t * #(arcs E p) :=
      sum_le_sum fun p hp => expands p hp p.2 (part p hp).1 (part p hp).2
    _ = t * #(P.biUnion (arcs E)) := by rw [card_biUnion dj, mul_sum]
    _ ≤ _ := Nat.mul_le_mul_left t (card_le_card incl)

/-- A selected label and a base vertex form a state. The whole selected
transport is one permutation. Rounding colors changes at most two directed
disagreements per edited state, even if there are repeated base motions. -/
theorem edit (states : Finset V) (π : V ≃ V) (f g : V → Bool) :
    #(states.filter fun x => g x ≠ g (π x)) ≤
      #(states.filter fun x => f x ≠ f (π x)) +
      2 * #((states ∪ states.image π).filter fun x => f x ≠ g x) := by
  let bad := (states ∪ states.image π).filter fun x => f x ≠ g x
  let cut := states.filter fun x => f x ≠ f (π x)
  have h : (states.filter fun x => g x ≠ g (π x)) ⊆ (cut ∪ bad) ∪ bad.image π.symm := by
    intro x hx
    obtain ⟨mem, diff⟩ := mem_filter.mp hx
    by_cases a : f x = g x
    · by_cases b : f (π x) = g (π x)
      · exact mem_union_left _ (mem_union_left _ (mem_filter.mpr ⟨mem, by rwa [a,b]⟩))
      · apply mem_union_right
        exact mem_image.mpr ⟨π x,mem_filter.mpr
          ⟨mem_union_right _ (mem_image_of_mem π mem),b⟩, π.symm_apply_apply x⟩
    · exact mem_union_left _ (mem_union_right _ (mem_filter.mpr ⟨mem_union_left _ mem,a⟩))
  have h₁ := card_le_card h
  have h₂ := card_union_le (cut ∪ bad) (bad.image π.symm)
  have h₃ := card_union_le cut bad
  have h₄ : #(bad.image π.symm) ≤ #bad := card_image_le
  change _ ≤ #cut + 2 * #bad
  omega

variable {R : Type} [Field R] [LinearOrder R] [IsStrictOrderedRing R]

/-- u is minority size, m the number edited. a is minority size after
rounding whole fibers. P is simple edge boundary and z the base gap times
the fraction of labels retained. -/
theorem transport (u m a P z : R)
    (hz : 0 < z) (hz' : z ≤ 1) (hm : 0 ≤ m)
    (loc : m ≤ 48 * P) (rounded : u ≤ a + m)
    (base : z * a ≤ 2 * P + 2 * m) :
    z * u ≤ 146 * P := by
  have h₁ := mul_le_mul_of_nonneg_left rounded hz.le
  have h₂ := mul_le_mul_of_nonneg_right hz' hm
  linarith

/-- Each split clique contributes an internal crossing. The representative
cut uses a disjoint class of edges. -/
theorem replace (u B a p P h : R) (hb : 0 < B) (hh : 0 < h) (h1 : h ≤ 1)
    (hp : 0 ≤ p) (fill : u ≤ B * (a + p)) (cross : p + h * a ≤ P) :
    h * u ≤ B * P := by
  have h₂ := mul_le_mul_of_nonneg_right h1 hp
  have h₃ : h * (a + p) ≤ P := by linarith
  rw [mul_comm h u]
  calc
    _ ≤ B * (a+p) * h := mul_le_mul_of_nonneg_right fill hh.le
    _ = B * (h * (a+p)) := by ac_rfl
    _ ≤ B * P := mul_le_mul_of_nonneg_left h₃ hb.le

#print axioms earlier
#print axioms edit
#print axioms transport
#print axioms replace
end PackingCuts
