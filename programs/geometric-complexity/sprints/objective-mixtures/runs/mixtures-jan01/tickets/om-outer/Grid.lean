import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Field.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The digits and the loss isolation in grid.md.
Common positions are tested before any subset bits are discarded. -/
namespace OuterGrid

variable {D U I : Type*} {K : I → Type*} [∀ i, Field (K i)]

def point (x : D → (i : I) → K i) (a b : (i : I) → K i) (j : D) (i : I) :=
  b i + x j i * a i

/-- Two shared positions force equality in every digit. -/
theorem two (x : D → (i : I) → K i) (each : ∀ i, Function.Injective (fun j => x j i))
    (a b c e : (i : I) → K i) {j l : D} (hne : j ≠ l)
    (hj : point x a b j = point x c e j)
    (hl : point x a b l = point x c e l) : a = c ∧ b = e := by
  have ac : a = c := by
    funext i
    have h := congrArg₂ (· - ·) (congrFun hj i) (congrFun hl i)
    simp only [point, add_sub_add_left_eq_sub, ← sub_mul] at h
    exact mul_left_cancel₀ (sub_ne_zero.mpr ((each i).ne hne)) h
  subst c
  refine ⟨rfl, ?_⟩
  funext i
  exact add_right_cancel (congrFun hj i)

theorem clash (x : D → (i : I) → K i) (a b c e : (i : I) → K i)
    (j : D) (h : point x a b j = point x c e j) (i : I)
    (hi : b i ≠ e i) : a i ≠ c i := by
  intro he
  have eq := congrFun h i
  simp only [point, he, add_left_inj] at eq
  exact hi eq

open Finset

/-- The second guard fires only at the first differing digit of the
intercept and only if the slope digit agrees. -/
def second {s : ℕ} {L : Fin s → Type*} (a b c e : (i : Fin s) → L i) : Prop :=
  ∃ i, (∀ j, j < i → b j = e j) ∧ b i ≠ e i ∧ a i = c i

theorem first_unique {s : ℕ} {L : Fin s → Type*} (b e : (i : Fin s) → L i)
    {i j : Fin s} (hi : ∀ k, k < i → b k = e k) (ei : b i ≠ e i)
    (hj : ∀ k, k < j → b k = e k) (ej : b j ≠ e j) : i = j := by
  exact le_antisymm (le_of_not_gt (fun h => ej (hi j h)))
    (le_of_not_gt (fun h => ei (hj i h)))

theorem first_exists {s : ℕ} {L : Fin s → Type*} (a b e : (i : Fin s) → L i)
    (ne : b ≠ e) : second a b a e := by
  classical
  let S := univ.filter (fun i => b i ≠ e i)
  have ex : S.Nonempty := by
    obtain ⟨i, hi⟩ := Function.ne_iff.mp ne
    exact ⟨i, mem_filter.mpr ⟨mem_univ i, hi⟩⟩
  refine ⟨S.min' ex, ?_, (mem_filter.mp (S.min'_mem ex)).2, rfl⟩
  intro j hj
  by_contra h
  exact (not_le.mpr hj) (S.min'_le j (mem_filter.mpr ⟨mem_univ j, h⟩))

open Classical in
/-- Any selected subset of the actually shared payload positions works. -/
theorem off_block {s : ℕ} {L : Fin s → Type*} [∀ i, Field (L i)]
    (x : D → (i : Fin s) → L i) (each : ∀ i, Function.Injective (fun j => x j i))
    (a b c e : (i : Fin s) → L i) (diff : ¬(a = c ∧ b = e))
    (S : Finset D) (share : ∀ j ∈ S, point x a b j = point x c e j) :
    let h : ℤ := (if a = c then 0 else 1) + (if second a b c e then 1 else 0)
      + (S.card : ℤ)
    (h - 1) * (h - 2) = 0 := by
  have small : S.card ≤ 1 := Finset.card_le_one.mpr (by
    intro j hj l hl
    by_contra hn
    exact diff (two x each a b c e hn (share j hj) (share l hl)))
  have clear (h : second a b c e) : S.card = 0 := by
    obtain ⟨i, _, hi, he⟩ := h
    by_contra hn
    obtain ⟨j, hj⟩ := Finset.card_pos.mp (Nat.pos_of_ne_zero hn)
    exact clash x a b c e j (share j hj) i hi he
  by_cases ha : a = c
  · subst c
    have hb := first_exists a b e (fun h => diff ⟨rfl, h⟩)
    simp [hb, clear hb]
  by_cases hb : second a b c e
  · simp [ha, hb, clear hb]
  have h : S.card = 0 ∨ S.card = 1 := by omega
  rcases h with h | h <;> simp [ha, hb, h]

/-- Compare a primary mask with the opposite choice in an auxiliary mask. -/
theorem balance (chosen : Bool) :
    (if chosen then 1 else 0 : ℕ) + (if chosen then 0 else 1) = 1 := by
  cases chosen <;> decide

/-- Summed four-entry inequality, after dividing all masses by 5/4.
The totals at disjoint entries may differ. -/
theorem gain {a x y z J K : ℝ} (hx : 4/5 ≤ x) (hy : 4/5 ≤ y) (ha : a ≤ 1)
    (hz : z ≤ 1/5) (corner : x + y - a - z ≤ 4 * (J + K)) :
    1/20 ≤ (J + K)/2 := by linarith

/-- A family of boxes in the product of block choices. -/
theorem boxes [Fintype I] [Fintype D] [Fintype U] (allowed : U → I → Finset D)
    (B : ℕ) (bound : ∀ u i, (allowed u i).card ≤ B)
    (cover : ∀ p : I → D, ∃ u, ∀ i, p i ∈ allowed u i) :
    Fintype.card D ^ Fintype.card I ≤ Fintype.card U * B ^ Fintype.card I := by
  classical
  let box (u : U) := Fintype.piFinset (allowed u)
  have size (u : U) : (box u).card ≤ B ^ Fintype.card I := by
    unfold box
    rw [Fintype.card_piFinset]
    calc
      _ ≤ ∏ _ : I, B := prod_le_prod' (fun i _ => bound u i)
      _ = _ := by simp
  have covers : (univ : Finset (I → D)) ⊆ univ.biUnion box := by
    intro p _
    obtain ⟨u, hu⟩ := cover p
    exact mem_biUnion.mpr ⟨u, mem_univ _, Fintype.mem_piFinset.mpr hu⟩
  calc
    _ = (univ : Finset (I → D)).card := by simp [Fintype.card_fun]
    _ ≤ _ := card_le_card covers
    _ ≤ _ := card_biUnion_le
    _ ≤ ∑ _ : U, B ^ Fintype.card I := sum_le_sum fun u _ => size u
    _ = _ := by simp

#print axioms two
#print axioms clash
#print axioms first_unique
#print axioms first_exists
#print axioms off_block
#print axioms balance
#print axioms gain
#print axioms boxes
end OuterGrid
