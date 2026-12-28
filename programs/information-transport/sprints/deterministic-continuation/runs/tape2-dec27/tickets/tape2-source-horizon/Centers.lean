import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/- The persistent two-neighbor count (3).
   C indexes later centers, A the old neighbors, B the old centers,
   X the selected later neighbors. -/
namespace Horizon
open Finset

variable {A B C X : Type} [DecidableEq A] [DecidableEq B] [DecidableEq X]

private theorem slices {n z : ℕ} (h : z ≤ n) :
    (∑ i ∈ range n, if i < z then 1 else 0 : ℕ) = z := by
  have he : (range n).filter (· < z) = range z := by
    ext i
    simp only [mem_filter, mem_range]
    omega
  rw [← sum_filter, he]
  simp

/-- Each later center has chosen two witnesses. The endpoint with smaller
    projected multiplicity supplies a distinct later neighbor within its
    old incidence, by matching. Every charge appears at a layer where
    both endpoints are still present. -/
theorem charge
    (s : Finset C) (parents : Finset A) (above : A → Finset X)
    (y : C → B) (u v : C → A) (witness : C → X)
    (n bound : ℕ) (pairs : ℕ → Finset (B × A))
    (limit : ∀ x, (above x).card ≤ n)
    (belongs : ∀ c ∈ s, witness c ∈ above (u c))
    (matched : ∀ c ∈ s, ∀ d ∈ s, y c = y d → u c = u d →
      witness c = witness d → c = d)
    (smaller : ∀ c ∈ s, (above (u c)).card ≤ (above (v c)).card)
    (admit : ∀ c ∈ s, ∀ i, i < (above (u c)).card →
      i < (above (v c)).card → (y c, u c) ∈ pairs i)
    (localBound : ∀ i < n, (pairs i).card ≤
      bound * ∑ x ∈ parents, if i < (above x).card then 1 else 0) :
    s.card ≤ bound * ∑ x ∈ parents, (above x).card := by
  let key : C → B × A := fun c => (y c, u c)
  let used := s.image key
  have fiber : ∀ p ∈ used, (s.filter (fun c => key c = p)).card ≤
      (above p.2).card := by
    intro p _
    let t := s.filter (fun c => key c = p)
    have inj : Set.InjOn witness t := by
      intro c hc d hd eq
      obtain ⟨cs, cp⟩ := mem_filter.mp hc
      obtain ⟨ds, dp⟩ := mem_filter.mp hd
      exact matched c cs d ds (congrArg Prod.fst (cp.trans dp.symm))
        (congrArg Prod.snd (cp.trans dp.symm)) eq
    have subset : t.image witness ⊆ above p.2 := by
      intro x hx
      obtain ⟨c, hc, rfl⟩ := mem_image.mp hx
      obtain ⟨cs, cp⟩ := mem_filter.mp hc
      rw [← cp]
      exact belongs c cs
    exact (card_image_of_injOn inj).symm.le.trans (card_le_card subset)
  have layers : ∀ i, (used.filter (fun p => i < (above p.2).card)) ⊆ pairs i := by
    intro i p hp
    obtain ⟨hu, hi⟩ := mem_filter.mp hp
    obtain ⟨c, hc, rfl⟩ := mem_image.mp hu
    exact admit c hc i hi (lt_of_lt_of_le hi (smaller c hc))
  have splitCount : s.card = ∑ p ∈ used, (s.filter fun c => key c = p).card := by
    have H := sum_fiberwise_of_maps_to (s := s) (t := used) (g := key)
      (fun c hc => mem_image_of_mem key hc) (fun _ => (1 : ℕ))
    simpa using H.symm
  calc
    s.card = _ := splitCount
    _ ≤ ∑ p ∈ used, (above p.2).card := sum_le_sum fiber
    _ = ∑ i ∈ range n, ∑ p ∈ used, if i < (above p.2).card then 1 else 0 := by
      rw [sum_comm]
      exact sum_congr rfl (fun p _ => (slices (limit p.2)).symm)
    _ = ∑ i ∈ range n, (used.filter fun p => i < (above p.2).card).card := by
      refine sum_congr rfl fun i _ => ?_
      rw [← sum_filter]
      simp
    _ ≤ ∑ i ∈ range n, bound * ∑ x ∈ parents,
        if i < (above x).card then 1 else 0 :=
      sum_le_sum (fun i hi => (card_le_card (layers i)).trans (localBound i (mem_range.mp hi)))
    _ = _ := by
      rw [← mul_sum, sum_comm]
      simp_rw [slices (limit _)]

#print axioms charge
end Horizon
