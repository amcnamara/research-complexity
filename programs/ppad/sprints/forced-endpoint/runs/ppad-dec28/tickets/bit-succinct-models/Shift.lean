import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

/- R indexes both the shifts and the address words. The zero cell contains
   every probe, so it is hit in model r exactly at address r. -/
namespace ShiftedCells
open Finset

variable {n : ℕ} {R : Type} [DecidableEq R]
variable (e : Fin n → R) (a : R → Fin n → R)
variable (first : ∀ r i, (∀ j : Fin n, j.val < i.val → a r j ≠ r) → a r i = e i)

include first

theorem until_last (r : R)
    (hr : ∀ j : Fin n, j.val+1 < n → e j ≠ r) :
    ∀ i, a r i = e i := by
  have h : ∀ k : ℕ, ∀ i : Fin n, i.val < k → a r i = e i := by
    intro k
    induction k with
    | zero => intro i hi; omega
    | succ k ih =>
      intro i hi
      apply first
      intro j hj he
      exact hr j (by omega) ((ih j (by omega)).symm.trans he)
  exact fun i => h n i i.isLt

theorem unchanged (r : R) (hr : r ∉ univ.image e) :
    ∀ i, a r i = e i :=
  until_last e a first r (fun j _ he => hr (mem_image.mpr ⟨j, mem_univ _, he⟩))

theorem zero_price (Q : Finset R) (cov : ∀ r ∈ Q, ∃ i, a r i = r) :
    Q.card ≤ n := by
  have sub : Q ⊆ univ.image e := by
    intro r hr
    by_contra h
    obtain ⟨i, hi⟩ := cov r hr
    exact h (mem_image.mpr ⟨i, mem_univ _, (unchanged e a first r h i).symm.trans hi⟩)
  exact (card_le_card sub).trans (by simpa using (card_image_le (s := univ) (f := e)))

/-- For a fixed cell the required probe address is an injection in the shift. -/
theorem cell_price (Q : Finset R) (f : R → R) (hf : Function.Injective f)
    (cov : ∀ r ∈ Q, ∃ i, a r i = f r) : Q.card ≤ n + (n-1) := by
  let E := univ.image e
  let P := univ.filter (fun j : Fin n => j.val+1 < n)
  let B := P.image e
  have sub : (Q \ B).image f ⊆ E := by
    intro x hx
    obtain ⟨r, hr, rfl⟩ := mem_image.mp hx
    obtain ⟨hrQ, hrB⟩ := mem_sdiff.mp hr
    obtain ⟨i, hi⟩ := cov r hrQ
    have early : ∀ j : Fin n, j.val+1 < n → e j ≠ r := by
      intro j hj he
      exact hrB (mem_image.mpr ⟨j, mem_filter.mpr ⟨mem_univ _, hj⟩, he⟩)
    exact mem_image.mpr ⟨i, mem_univ _, (until_last e a first r early i).symm.trans hi⟩
  have b := card_le_card sub
  rw [card_image_of_injective _ hf] at b
  have b' : (Q ∩ B).card ≤ P.card :=
    (card_le_card inter_subset_right).trans card_image_le
  have ps : P.card ≤ n-1 := by
    have inc : P.image Fin.val ⊆ range (n-1) := by
      intro x hx
      obtain ⟨j, hj, rfl⟩ := mem_image.mp hx
      have := (mem_filter.mp hj).2
      exact mem_range.mpr (by omega)
    have bound := card_le_card inc
    rwa [card_image_of_injective _ Fin.val_injective, card_range] at bound
  have es : E.card ≤ n := by simpa [E] using (card_image_le (s := univ) (f := e))
  have eq := card_sdiff_add_card_inter Q B
  omega

/-- For an unspoiled shift, at most n different cells have a local violation. -/
theorem hit_count (r : R) (h : r ∉ univ.image e)
    (cells : Finset R) (f : R → R) (hf : Function.Injective f)
    (hit : ∀ c ∈ cells, ∃ i, a r i = f c) : cells.card ≤ n := by
  have sub : cells.image f ⊆ univ.image e := by
    intro x hx
    obtain ⟨c, hc, rfl⟩ := mem_image.mp hx
    obtain ⟨i, hi⟩ := hit c hc
    exact mem_image.mpr ⟨i, mem_univ _, (unchanged e a first r h i).symm.trans hi⟩
  have b := (card_le_card sub).trans card_image_le
  rw [card_image_of_injective _ hf] at b
  simpa using b

#print axioms unchanged
#print axioms zero_price
#print axioms cell_price
#print axioms hit_count
end ShiftedCells
