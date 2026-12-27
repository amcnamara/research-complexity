import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/- A term specifies positions it needs to be one and positions it needs to be
   zero. A family is a disjunction of terms, one for each feasible path. The
   combinatorial lemma needs no disjointness hypothesis within a term. -/
namespace Signed
open Finset
variable {X ι : Type*} [DecidableEq X]

abbrev Term (X : Type*) := Finset X × Finset X
abbrev Row (X : Type*) := Finset (Term X)

def free (z : Finset X) (p : Term X) := (p.1 ∪ p.2) \ z

def size (z : Finset X) (p : Term X) : ℕ :=
  if Disjoint p.1 z then (free z p).card else 0

def height (r : Row X) (z : Finset X) := r.sup (size z)

def hit (r : Row X) (z f : Finset X) : Prop :=
  (∃ p ∈ r, Disjoint p.1 z) ∧
  ∀ p ∈ r, Disjoint p.1 z → ∃ x ∈ free z p, x ∈ f

theorem decrease (r : Row X) {z u : Finset X} (inc : z ⊆ u) :
    height r u ≤ height r z := by
  refine Finset.sup_le (fun p hp => le_trans ?_ (le_sup (f := size z) hp))
  by_cases h : Disjoint p.1 u
  · rw [size, if_pos h, size, if_pos (disjoint_of_subset_right inc h)]
    exact card_le_card (sdiff_subset_sdiff (fun _ hx => hx) inc)
  · rw [size, if_neg h]
    exact Nat.zero_le _

theorem strictDrop {r : Row X} {z f : Finset X} (h : hit r z f) :
    height r (z ∪ f) < height r z := by
  have pos : 0 < height r z := by
    obtain ⟨p, hp, ok⟩ := h.1
    obtain ⟨x, hx, _⟩ := h.2 p hp ok
    refine lt_of_lt_of_le ?_ (le_sup (f := size z) hp)
    rw [size, if_pos ok]
    exact card_pos.mpr ⟨x, hx⟩
  refine (Finset.sup_lt_iff pos).mpr ?_
  intro p hp
  by_cases ok : Disjoint p.1 (z ∪ f)
  · have live := disjoint_of_subset_right (subset_union_left (s₁ := z) (s₂ := f)) ok
    obtain ⟨x, hx, hf⟩ := h.2 p hp live
    refine lt_of_lt_of_le ?_ (le_sup (f := size z) hp)
    rw [size, if_pos ok, size, if_pos live]
    have inc : free (z ∪ f) p ⊆ free z p :=
      sdiff_subset_sdiff (fun _ hy => hy) subset_union_left
    exact card_lt_card ((ssubset_iff_of_subset inc).mpr
      ⟨x, hx, fun hz => (mem_sdiff.mp hz).2 (mem_union_right _ hf)⟩)
  · rw [size, if_neg ok]
    exact pos

def stable (I : Finset ι) (r : ι → Row X) (b : ℕ) (z : Finset X) : Prop :=
  ∀ i ∈ I, ∀ f : Finset X, f.card ≤ b → ¬ hit (r i) z f

theorem avoid {I : Finset ι} {r : ι → Row X} {b : ℕ} {z : Finset X}
    (done : stable I r b z) {i : ι} (hi : i ∈ I) (live : ∃ p ∈ r i, Disjoint p.1 z)
    {f : Finset X} (hf : f.card ≤ b) :
    ∃ p ∈ r i, Disjoint p.1 z ∧ Disjoint (free z p) f := by
  by_contra h
  apply done i hi f hf
  refine ⟨live, ?_⟩
  intro p hp ok
  by_contra empty
  exact h ⟨p, hp, ok, disjoint_left.mpr (fun x hx fx => empty ⟨x, hx, fx⟩)⟩

theorem settle (I : Finset ι) (r : ι → Row X) (b t : ℕ) (z : Finset X)
    (width : ∀ i ∈ I, ∀ p ∈ r i, (p.1 ∪ p.2).card ≤ t) :
    ∃ u : Finset X, z ⊆ u ∧ u.card ≤ z.card + I.card*t*b ∧ stable I r b u := by
  let W := fun v => ∑ i ∈ I, height (r i) v
  have aux : ∀ (a : ℕ) (v : Finset X), W v ≤ a →
      ∃ u : Finset X, v ⊆ u ∧ u.card ≤ v.card + a*b ∧ stable I r b u := by
    intro a
    induction a using Nat.strong_induction_on with
    | h a ih =>
      intro v hw
      by_cases ok : stable I r b v
      · exact ⟨v, fun _ hx => hx, Nat.le_add_right _ _, ok⟩
      unfold stable at ok
      push_neg at ok
      obtain ⟨i, hi, f, hf, h⟩ := ok
      have drop : W (v ∪ f) < W v :=
        sum_lt_sum (fun j _ => decrease (r j) subset_union_left) ⟨i, hi, strictDrop h⟩
      obtain ⟨u, inc, bound, done⟩ :=
        ih (W (v ∪ f)) (lt_of_lt_of_le drop hw) (v ∪ f) (le_refl _)
      refine ⟨u, Subset.trans subset_union_left inc, ?_, done⟩
      have credit := Nat.mul_le_mul_right b (show W (v ∪ f) + 1 ≤ a by omega)
      rw [Nat.add_mul, Nat.one_mul] at credit
      have hv := card_union_le v f
      omega
  apply aux (I.card*t) z
  have ub : ∀ i ∈ I, height (r i) z ≤ t := by
    intro i hi
    refine Finset.sup_le (fun p hp => ?_)
    unfold size
    split
    · exact (card_le_card sdiff_subset).trans (width i hi p hp)
    · exact Nat.zero_le _
  simpa only [sum_const, nsmul_eq_mul] using sum_le_sum ub

#print axioms strictDrop
#print axioms settle
#print axioms avoid
end Signed
