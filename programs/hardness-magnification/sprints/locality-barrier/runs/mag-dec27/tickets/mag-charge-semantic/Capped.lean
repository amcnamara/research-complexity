import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators

/-! Packing cuts in one fixed path family, relative to the one-batch lemma.
The ineligible set changes. The paths from each source never change. -/
namespace SemanticCharge

open Finset

variable {X P V : Type} [Fintype X] [Fintype P] [DecidableEq X]
    [DecidableEq P] [DecidableEq V]

/-- Each path is represented by the set of vertices it visits. -/
def Hits (path : X → Finset V → Prop) (I : Finset X) (J : Finset V) : Prop :=
  ∀ x ∈ I, ∀ p, path x p → ∃ v ∈ p, v ∈ J

def part (b : X → P) (I : Finset X) (a : P) := I.filter fun x => b x = a

def blocked (b : X → P) (I : Finset X) (h : ℕ) : Finset X :=
  univ.filter fun x => x ∈ I ∨ h ≤ (part b I (b x)).card

omit [Fintype X] [DecidableEq X] in
lemma countParts (b : X → P) (I : Finset X) :
    ∑ a, (part b I a).card = I.card := by
  simpa [part] using sum_card_fiberwise_eq_card_filter I univ b

/-- h = t - R + 1. Count the inputs removed from eligibility at each step. -/
theorem blocked_bound (b : X → P) (I : Finset X) (B h : ℕ) (leB : h ≤ B)
    (size : ∀ a, (part b univ a).card ≤ B) :
    h * (blocked b I h).card ≤ B * I.card := by
  have each (a : P) : h * (part b (blocked b I h) a).card ≤ B * (part b I a).card := by
    by_cases full : h ≤ (part b I a).card
    · have ub : (part b (blocked b I h) a).card ≤ B :=
        (card_le_card (filter_subset_filter _ (subset_univ _))).trans (size a)
      rw [Nat.mul_comm h]
      exact Nat.mul_le_mul ub full
    · have sub : part b (blocked b I h) a ⊆ part b I a := by
        intro x hx
        obtain ⟨hf, hb⟩ := mem_filter.mp hx
        have cases' := (mem_filter.mp hf).2
        rw [hb] at cases'
        exact mem_filter.mpr ⟨cases'.resolve_right full, hb⟩
      exact Nat.mul_le_mul leB (card_le_card sub)
  simpa only [← mul_sum, countParts] using sum_le_sum (s := univ) (fun a _ => each a)

/-- There is no disjointness requirement on the cuts or the paths. -/
theorem pack (b : X → P) (path : X → Finset V → Prop)
    (B h R K : ℕ) (hp : 0 < h) (leB : h ≤ B)
    (size : ∀ a, (part b univ a).card ≤ B)
    (single : ∀ F : Finset X, h * F.card ≤ B * (R * (K - 1)) →
      ∃ I : Finset X, ∃ J : Finset V, Disjoint I F ∧ I.card ≤ R ∧
        J.card < I.card ∧ Hits path I J) :
    ∃ I : Finset X, ∃ J : Finset V, I.card ≤ R * K ∧
      (∀ a, (part b I a).card < h + R) ∧ J.card + K ≤ I.card ∧ Hits path I J := by
  suffices aux : ∀ j ≤ K,
      ∃ I : Finset X, ∃ J : Finset V, I.card ≤ R * j ∧
        (∀ a, (part b I a).card < h + R) ∧ J.card + j ≤ I.card ∧ Hits path I J from
    aux K le_rfl
  intro j
  induction j with
  | zero =>
    intro _
    refine ⟨∅, ∅, by simp, ?_, by simp, ?_⟩
    · intro a
      simp only [part, filter_empty, card_empty]
      omega
    · simp [Hits]
  | succ j ih =>
    intro hj
    obtain ⟨I, J, len, cap, gain, meet⟩ := ih (by omega)
    have budget : h * (blocked b I h).card ≤ B * (R * (K - 1)) :=
      (blocked_bound b I B h leB size).trans (Nat.mul_le_mul_left B
        (len.trans (Nat.mul_le_mul_left R (by omega))))
    obtain ⟨U, W, free, small, strict, hit⟩ := single _ budget
    have fresh {x : X} (hu : x ∈ U) : x ∉ I ∧ (part b I (b x)).card < h := by
      have hf := disjoint_left.mp free hu
      simp [blocked] at hf
      exact hf
    have disj : Disjoint I U := disjoint_left.mpr (fun _ hi hu => (fresh hu).1 hi)
    have add := card_union_of_disjoint disj
    refine ⟨I ∪ U, J ∪ W, ?_, ?_, ?_, ?_⟩
    · rw [add, Nat.mul_succ]
      omega
    · intro a
      have eq : part b (I ∪ U) a = part b I a ∪ part b U a := filter_union _ _ _
      rw [eq]
      by_cases none : part b U a = ∅
      · simpa [none] using cap a
      · obtain ⟨x, hx⟩ := nonempty_iff_ne_empty.mpr none
        obtain ⟨hu, hb⟩ := mem_filter.mp hx
        have occ := (fresh hu).2
        rw [hb] at occ
        have lim : (part b U a).card ≤ R := (card_filter_le _ _).trans small
        exact (card_union_le _ _).trans_lt (by omega)
    · have bound := card_union_le J W
      omega
    · intro x hx p hpath
      rcases mem_union.mp hx with old | new
      · obtain ⟨v, hv, inside⟩ := meet x old p hpath
        exact ⟨v, hv, mem_union_left _ inside⟩
      · obtain ⟨v, hv, inside⟩ := hit x new p hpath
        exact ⟨v, hv, mem_union_right _ inside⟩

/-- Single-batch excess after treating ineligible inputs as passive sources. -/
theorem excess (A D S S' a b r E e v : ℕ) (owners : A = a + b) (sinks : a ≤ D)
    (prune : S' ≤ S) (pins : A + S' + b + r + E ≤ 2 * S' + D)
    (light : b ≤ e + E) (vertices : v = r + D + 1) :
    3 * A + v ≤ e + S + 4 * D + 1 := by
  omega

/-- Points of the face vary freely on I, and vanish elsewhere. -/
def face (I : Finset X) (x : ↥I → Bool) (a : X) :=
  if h : a ∈ I then x ⟨a, h⟩ else false

omit [Fintype X] in
/-- A separating path cut and L bits of ambiguity suffice to name every face point.
The trace hypothesis is the usual backwards propagation of a differing output. -/
theorem face_cost {O : Type} (I : Finset X) (J : Finset V)
    (path : X → Finset V → Prop) (hit : Hits path I J)
    (obs : (X → Bool) → O) (wire : (X → Bool) → V → Bool)
    (extra : (X → Bool) → P → Bool)
    (trace : ∀ x y, obs x ≠ obs y → ∃ a, x a ≠ y a ∧
      ∃ p, path a p ∧ ∀ v ∈ p, wire x v ≠ wire y v)
    (recovers : ∀ x y, obs (face I x) = obs (face I y) →
      extra (face I x) = extra (face I y) → x = y) :
    I.card ≤ J.card + Fintype.card P := by
  let enc : (↥I → Bool) → ((↥J → Bool) × (P → Bool)) :=
    fun x => (fun v => wire (face I x) v.val, extra (face I x))
  have inj : Function.Injective enc := by
    intro x y eq
    apply recovers x y _ (congrArg Prod.snd eq)
    by_contra different
    obtain ⟨a, ha, p, hp, change⟩ := trace _ _ different
    have hi : a ∈ I := by
      by_contra outside
      exact ha (by simp [face, outside])
    obtain ⟨v, hv, hj⟩ := hit a hi p hp
    exact change v hv (congrFun (congrArg Prod.fst eq) ⟨v, hj⟩)
  have bound := Fintype.card_le_of_injective enc inj
  have bits : 2 ^ I.card ≤ 2 ^ (J.card + Fintype.card P) := by
    simpa [Fintype.card_fun, Fintype.card_prod, pow_add] using bound
  by_contra! lt
  exact (Nat.not_lt_of_le bits) (Nat.pow_lt_pow_right (by decide) lt)

/-- The single-batch hypothesis cannot hold with K = number of blocks + 1. -/
theorem cap_contradiction {O : Type} (b : X → P) (path : X → Finset V → Prop)
    (B h R : ℕ) (hp : 0 < h) (leB : h ≤ B)
    (size : ∀ a, (part b univ a).card ≤ B)
    (single : ∀ F : Finset X, h * F.card ≤ B * (R * Fintype.card P) →
      ∃ I : Finset X, ∃ J : Finset V, Disjoint I F ∧ I.card ≤ R ∧
        J.card < I.card ∧ Hits path I J)
    (obs : (X → Bool) → O) (wire : (X → Bool) → V → Bool)
    (extra : (X → Bool) → P → Bool)
    (trace : ∀ x y, obs x ≠ obs y → ∃ a, x a ≠ y a ∧
      ∃ p, path a p ∧ ∀ v ∈ p, wire x v ≠ wire y v)
    (recovers : ∀ I : Finset X, (∀ a, (part b I a).card < h + R) →
      ∀ x y, obs (face I x) = obs (face I y) →
        extra (face I x) = extra (face I y) → x = y) :
    False := by
  obtain ⟨I, J, _, fits, loss, cut⟩ :=
    pack b path B h R (Fintype.card P + 1) hp leB size single
  have lb := face_cost I J path cut obs wire extra trace (recovers I fits)
  omega

#print axioms cap_contradiction
#print axioms face_cost
#print axioms blocked_bound
#print axioms pack
#print axioms excess
end SemanticCharge
