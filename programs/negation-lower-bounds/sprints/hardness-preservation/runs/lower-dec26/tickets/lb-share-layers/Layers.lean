import Mathlib.Combinatorics.SetFamily.KruskalKatona
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Local lemmas for changing the middle layer. -/
namespace LayerChange
open Finset Finset.Colex
open scoped FinsetFamily

-- Use the same DecidableEq on Fin as in mathlib's KruskalKatona.lean.
attribute [-instance] instDecidableEqFin in
/-- Downward closure across two adjacent compressed zero layers. -/
theorem shadow_step {n k : ℕ} {A B C D : Finset (Finset (Fin n))}
    (sized : (A : Set (Finset (Fin n))).Sized (k+1))
    (below : ∂ A ⊆ B) (hc : IsInitSeg C (k+1)) (hd : IsInitSeg D k)
    (ac : #C = #A) (bd : #D = #B) : ∂ C ⊆ D := by
  have size : #(∂ C) ≤ #D := by
    rw [bd]
    have h₁ : #(∂ A) ≤ #B := Finset.card_le_card (s := ∂ A) (t := B) below
    have h₂ := Finset.kruskal_katona (𝒜 := A) (𝒞 := C) (r := k+1) sized ac.le hc
    exact Nat.le_trans h₂ h₁
  have hs : IsInitSeg (∂ C) k := hc.shadow
  rcases hs.total hd with sub | sub
  · exact sub
  · rw [eq_of_subset_of_card_le sub size]

section
open scoped Classical
variable {X : Type*} (f g : X → Prop) (rank code : X → ℕ) (h lo hi : ℕ)

def edit (x : X) : Prop :=
  if rank x = h ∧ lo ≤ code x ∧ code x < hi then g x else f x

/-- No reversal on a cover, using only the two adjacent margins. -/
theorem cover (down : ∀ x, rank x + 1 = h → code x < hi → ¬ f x)
    (up : ∀ y, rank y = h+1 → lo ≤ code y → f y)
    {x y : X} (step : rank y = rank x + 1) (le : code x ≤ code y)
    (old : f x → f y) :
    edit f g rank code h lo hi x → edit f g rank code h lo hi y := by
  unfold edit
  split
  · rename_i hx
    rw [if_neg (by omega)]
    exact fun _ => up y (by omega) (by omega)
  · split
    · rename_i hy
      exact fun hx => False.elim (down x (by omega) (by omega) hx)
    · exact old

/-- Comparability with every unchanged section on either side. -/
theorem sandwich (a b : X → Prop) (below : ∀ x, a x → f x)
    (above : ∀ x, f x → b x)
    (left : ∀ x, rank x = h → code x < hi → ¬ a x)
    (right : ∀ x, rank x = h → lo ≤ code x → b x) (x : X) :
    (a x → edit f g rank code h lo hi x) ∧ (edit f g rank code h lo hi x → b x) := by
  unfold edit
  split
  · rename_i hx
    exact ⟨fun ha => (left x hx.1 hx.2.2 ha).elim, fun _ => right x hx.1 hx.2.1⟩
  · exact ⟨below x, above x⟩

/-- Pairing the affected cells preserves the count on each *whole* layer.
The involution fixes all untouched cells. -/
theorem counts [Fintype X] (flip : X → X) (inv : Function.Involutive flip)
    (same : ∀ x, rank (flip x) = rank x)
    (pairs : ∀ x, let w := fun y => rank y = h ∧ lo ≤ code y ∧ code y < hi
      (w (flip x) ↔ w x) ∧ (w x → (g (flip x) ↔ ¬g x) ∧ (f (flip x) ↔ ¬f x)))
    (k : ℕ) :
    (∑ x, if rank x = k ∧ edit f g rank code h lo hi x then 1 else 0 : ℕ) =
    (∑ x, if rank x = k ∧ f x then 1 else 0 : ℕ) := by
  let sumPair (F : X → Prop) (x : X) := if rank x = k ∧ F x then 1 else 0
  have dbl (F : X → Prop) :
      ∑ x, (sumPair F x + sumPair F (flip x)) = (∑ x, sumPair F x) + ∑ x, sumPair F x := by
    rw [sum_add_distrib]
    exact congrArg ((∑ x, sumPair F x) + ·)
      (Equiv.sum_comp (Function.Involutive.toPerm flip inv) (sumPair F))
  let new := edit f g rank code h lo hi
  have per (x : X) :
      sumPair new x + sumPair new (flip x) = sumPair f x + sumPair f (flip x) := by
    obtain ⟨window, pol⟩ := pairs x
    by_cases hit : rank x = h ∧ lo ≤ code x ∧ code x < hi
    · obtain ⟨hg, hf⟩ := pol hit
      have hy := window.mpr hit
      change rank (flip x) = h ∧ lo ≤ code (flip x) ∧ code (flip x) < hi at hy
      have nx : new x ↔ g x := by simp only [new, edit, if_pos hit]
      have ny : new (flip x) ↔ ¬g x := by simp only [new, edit, if_pos hy, hg]
      unfold sumPair
      simp only [same, nx, ny, hf]
      by_cases a : rank x = k <;> by_cases b : f x <;> by_cases c : g x <;> simp [a, b, c]
    · have hy : ¬ (rank (flip x) = h ∧ lo ≤ code (flip x) ∧ code (flip x) < hi) :=
        fun hw => hit (window.mp hw)
      simp only [sumPair, new, edit, if_neg hit, if_neg hy]
  have eq := Finset.sum_congr (s₁ := univ) rfl (fun x _ => per x)
  rw [dbl, dbl] at eq
  change (∑ x, sumPair new x) = ∑ x, sumPair f x
  omega
end

#print axioms shadow_step
#print axioms cover
#print axioms sandwich
#print axioms counts
end LayerChange
