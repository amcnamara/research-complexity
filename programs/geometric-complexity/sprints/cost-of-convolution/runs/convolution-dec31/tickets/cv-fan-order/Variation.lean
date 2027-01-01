import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card

/- Section 5 of order.md. Zero-based ranks, positions in ℕ.
   upper is a fixed upper bound on each adjacent log loss. A varying
   cutoff uses only finite intervals of width at most one. No claim
   here that the geometric subdivision or the separated letters exist. -/

namespace FanOrder

open Finset

/-- A cutoff that varies across nonblank points at rank i has
    threshold d*k between the lower and upper suffix losses. -/
def Cross (upper start : ℕ → ℕ) (d k i : ℕ) : Prop :=
  (∑ j ∈ Ico (start k) i, (upper j - 1)) ≤ d * k ∧
    d * k < ∑ j ∈ Ico (start k) i, upper j

theorem narrow {upper start : ℕ → ℕ} {d k i : ℕ}
    (hi : i < d) (h : Cross upper start d k i) :
    (∑ j ∈ Ico (start k) i, upper j) < d * (k + 1) := by
  calc
    _ ≤ ∑ j ∈ Ico (start k) i, ((upper j - 1) + 1) :=
      sum_le_sum (fun j _ => by omega)
    _ = (∑ j ∈ Ico (start k) i, (upper j - 1)) + (i - start k) := by
      simp [sum_add_distrib]
    _ < d * (k + 1) := by
      rw [Nat.mul_add, Nat.mul_one]
      have := h.1
      omega

/-- Later sums are suffixes. The same rank cannot cross twice. -/
theorem unique {upper start : ℕ → ℕ} {d k l i : ℕ}
    (hs : Monotone start) (hi : i < d)
    (hk : Cross upper start d k i) (hl : Cross upper start d l i) :
    k = l := by
  have noPair {a b : ℕ} (ha : Cross upper start d a i)
      (hb : Cross upper start d b i) (hlt : a < b) : False := by
    have sub : Ico (start b) i ⊆ Ico (start a) i := by
      intro j hj
      exact mem_Ico.mpr ⟨(hs hlt.le).trans (mem_Ico.mp hj).1, (mem_Ico.mp hj).2⟩
    have hsum : (∑ j ∈ Ico (start b) i, upper j) ≤
        ∑ j ∈ Ico (start a) i, upper j := sum_le_sum_of_subset sub
    exact (Nat.not_lt_of_ge (Nat.mul_le_mul_left d hlt))
      (hb.2.trans (hsum.trans_lt (narrow hi ha)))
  exact le_antisymm (le_of_not_gt (noPair hl hk)) (le_of_not_gt (noPair hk hl))

/-- If every discrepant position can be masked by the union of other
    names at that position, inject these positions into varying ranks.
    possible lists only the nonblank letters of the larger cone.
    different is the set of mismatches of the two points. -/
theorem masked {Letter Bit : Type} (name : Letter → Set Bit)
    (faithful : ∀ x y, name x ⊆ name y → x = y)
    (x y : ℕ → Letter) (possible : ℕ → Set Letter)
    (different ranks : Finset ℕ) (upper start : ℕ → ℕ) (d : ℕ)
    (hs : Monotone start) (hr : ∀ i ∈ ranks, i < d)
    (diff : ∀ k ∈ different, x k ≠ y k)
    (variation : ∀ k ∈ different, ∀ z ∈ possible k, z ≠ y k →
      ∃ i ∈ ranks, Cross upper start d k i)
    (covered : ∀ k ∈ different, ∀ b ∈ name (x k),
      ∃ z ∈ possible k, b ∈ name z) :
    different.card ≤ ranks.card := by
  classical
  have hit (k : ℕ) (hk : k ∈ different) : ∃ i ∈ ranks, Cross upper start d k i := by
    by_contra none
    apply diff k hk
    apply faithful
    intro b hb
    obtain ⟨z, hz, hbz⟩ := covered k hk b hb
    have eq : z = y k := by
      by_contra ne
      exact none (variation k hk z hz ne)
    exact eq ▸ hbz
  let pick (k : ℕ) : ℕ := if hk : k ∈ different then (hit k hk).choose else 0
  have spec (k : ℕ) (hk : k ∈ different) :
      pick k ∈ ranks ∧ Cross upper start d k (pick k) := by
    simpa only [pick, dif_pos hk] using (hit k hk).choose_spec
  apply card_le_card_of_injOn pick (fun k hk => (spec k hk).1)
  intro k hk l hl eq
  have hkl : Cross upper start d l (pick k) := eq.symm ▸ (spec l hl).2
  exact unique hs (hr _ (spec k hk).1) (spec k hk).2 hkl

#print axioms narrow
#print axioms unique
#print axioms masked

end FanOrder
