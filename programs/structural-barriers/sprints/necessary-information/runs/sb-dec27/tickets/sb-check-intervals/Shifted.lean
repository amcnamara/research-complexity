import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Data.Finset.Range
import Mathlib.Data.Finset.Max

/-! A family of shifted time grids for pathwise bounds. -/
namespace Shifted
open Finset

/-- Layer t belongs to a slab with a boundary at residue r. -/
def slab (D r t : ℕ) := (t+D-r)/D

def starts (A : Finset ℕ) := A.filter fun t => t = 0 ∨ t-1 ∉ A

lemma same {D r t : ℕ} (hr : r < D) (ht : 0 < t) (h : t % D ≠ r) :
    slab D r t = slab D r (t-1) := by
  have hn : ¬ D ∣ t+D-r := by
    intro hd
    have eq : (t+D-r+r) % D = r := by
      rw [Nat.add_mod, Nat.mod_eq_zero_of_dvd hd, zero_add, Nat.mod_eq_of_lt hr,
        Nat.mod_eq_of_lt hr]
    rw [Nat.sub_add_cancel (by omega), Nat.add_mod_right] at eq
    exact h eq
  have ht' : t+D-r = (t-1+D-r)+1 := by omega
  rw [ht'] at hn
  unfold slab
  rw [ht', Nat.succ_div, if_neg hn, add_zero]

/-- Width of a slab including the possibly shorter first one. -/
theorem span {D r t u : ℕ} (hr : r < D) (h : slab D r t = slab D r u) :
    t < u + D := by
  have ht := Nat.mod_add_div (t+D-r) D
  have hu := Nat.mod_add_div (u+D-r) D
  have small := Nat.mod_lt (t+D-r) (by omega : 0 < D)
  unfold slab at h
  rw [h] at ht
  omega

/-- For each address pattern A one of D phases works. No common
phase for different paths is assumed. -/
theorem goodPhase (A : Finset ℕ) (D : ℕ) (pos : 0 < D) (size : A.card ≤ D) :
    ∃ r < D, (A.image (slab D r)).card ≤ (starts A).card := by
  let interior := A.filter fun t => t ≠ 0 ∧ t-1 ∈ A
  have small : interior.card < D := by
    by_cases ne : A.Nonempty
    · refine lt_of_lt_of_le (card_lt_card (filter_ssubset.mpr ?_)) size
      refine ⟨A.min' ne, A.min'_mem ne, ?_⟩
      rintro ⟨hn, prev⟩
      have h := A.min'_le _ prev
      omega
    · have empty := not_nonempty_iff_eq_empty.mp ne
      simpa [interior, empty] using pos
  let bad := interior.image fun t => t % D
  have ex : ∃ r < D, r ∉ bad := by
    by_contra! cover
    have sub : range D ⊆ bad := fun _ h => cover _ (mem_range.mp h)
    have h := card_le_card sub
    rw [card_range] at h
    exact (not_le.mpr small) (h.trans card_image_le)
  obtain ⟨r, hr, avoid⟩ := ex
  have lift (t : ℕ) (ht : t ∈ A) : slab D r t ∈ (starts A).image (slab D r) := by
    induction t using Nat.strong_induction_on with
    | h t ih =>
      by_cases first : t = 0 ∨ t-1 ∉ A
      · exact mem_image_of_mem _ (mem_filter.mpr ⟨ht, first⟩)
      · push_neg at first
        have hin : t ∈ interior := mem_filter.mpr ⟨ht, first⟩
        have dif : t % D ≠ r := fun e => avoid (mem_image.mpr ⟨t, hin, e⟩)
        rw [same hr (by omega : 0 < t) dif]
        exact ih (t-1) (by omega) first.2
  refine ⟨r, hr, le_trans (card_le_card ?_) (card_image_le (f := slab D r))⟩
  intro y hy
  obtain ⟨t, ht, rfl⟩ := mem_image.mp hy
  exact lift t ht

/-- If each phase captures its eligible paths using at most C slabs,
then all address times on the entire family occupy at most D * (C * D)
layers. Membership in the family may depend on the input. -/
theorem cover (paths : Finset (Finset ℕ)) (D b C : ℕ) (pos : 0 < D)
    (steps : ∀ A ∈ paths, A.card ≤ D)
    (blocks : ∀ A ∈ paths, (starts A).card ≤ b)
    (hits : ℕ → Finset ℕ) (rooms : ∀ r < D, (hits r).card ≤ C)
    (capture : ∀ r < D, ∀ A ∈ paths, (A.image (slab D r)).card ≤ b →
      A.image (slab D r) ⊆ hits r) :
    (paths.biUnion id).card ≤ D * (C * D) := by
  let cells (r j : ℕ) := (range D).image (fun u => D*j+u+r-D)
  let times (r : ℕ) := (hits r).biUnion (cells r)
  have step (r : ℕ) (hr : r ∈ range D) : (times r).card ≤ C * D := by
    refine le_trans (card_biUnion_le_card_mul (hits r) (cells r) D ?_)
      (Nat.mul_le_mul_right D (rooms r (mem_range.mp hr)))
    intro j _
    exact le_trans card_image_le (le_of_eq (card_range D))
  have subset : paths.biUnion id ⊆ (range D).biUnion times := by
    intro t ht
    obtain ⟨A, ha, h⟩ := mem_biUnion.mp ht
    obtain ⟨r, hr, few⟩ := goodPhase A D pos (steps A ha)
    have hit : slab D r t ∈ hits r :=
      capture r hr A ha (few.trans (blocks A ha)) (mem_image_of_mem _ h)
    refine mem_biUnion.mpr ⟨r, mem_range.mpr hr, mem_biUnion.mpr ⟨_, hit, ?_⟩⟩
    refine mem_image.mpr ⟨(t+D-r) % D, mem_range.mpr (Nat.mod_lt _ pos), ?_⟩
    change D*((t+D-r)/D)+(t+D-r)%D+r-D = t
    rw [Nat.div_add_mod]
    omega
  exact (card_le_card subset).trans (by
    simpa only [card_range] using card_biUnion_le_card_mul (range D) times (C*D) step)

#print axioms span
#print axioms goodPhase
#print axioms cover
end Shifted
