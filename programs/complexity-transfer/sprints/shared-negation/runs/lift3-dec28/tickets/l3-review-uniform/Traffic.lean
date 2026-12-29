import Paths
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Count pairs by the unobserved half of each endpoint.
A failed directed change may pessimistically mark every path through
its tail at its level, even paths taking the other exit. -/
namespace Traffic
open Finset
abbrev Word (h : ℕ) := Fin h → Bool

variable {h : ℕ}

def atLevel (x y : Word h) (k : ℕ) : Word h :=
  fun i => if i.val < k then y i else x i

def through (a : ℕ × Word h) (y : Word h) :=
  univ.filter fun x => atLevel x y a.1 = a.2

theorem congestion (a : ℕ × Word h) :
    (∑ y : Word h, (through a y).card) ≤ Fintype.card (Word h) := by
  let P : Finset (Word h × Word h) := (univ ×ˢ univ).filter
    fun z => atLevel z.2 z.1 a.1 = a.2
  have count : P.card = ∑ y : Word h, (through a y).card := by
    unfold P through
    simp_rw [card_filter]
    rw [sum_product]
  rw [← count, ← card_univ]
  apply card_le_card_of_injOn (fun z => atLevel z.1 z.2 a.1) (fun _ _ => mem_univ _)
  intro z hz w hw agree
  have known : atLevel z.2 z.1 a.1 = atLevel w.2 w.1 a.1 :=
    (mem_filter.mp hz).2.trans (mem_filter.mp hw).2.symm
  apply Prod.ext
  · funext i
    by_cases t : i.val < a.1
    · simpa [atLevel, t] using congrFun known i
    · simpa [atLevel, t] using congrFun agree i
  · funext i
    by_cases t : i.val < a.1
    · simpa [atLevel, t] using congrFun agree i
    · simpa [atLevel, t] using congrFun known i

def lost (A : Finset (ℕ × Word h)) (y : Word h) :=
  A.biUnion fun a => through a y

theorem marked (A : Finset (ℕ × Word h)) :
    (∑ y : Word h, (lost A y).card) ≤ A.card * Fintype.card (Word h) := by
  have step (y : Word h) : (lost A y).card ≤ ∑ a ∈ A, (through a y).card :=
    card_biUnion_le
  refine le_trans (sum_le_sum (fun y _ => step y)) ?_
  rw [sum_comm]
  have bound := sum_le_sum (s := A) (fun a _ => congestion a)
  rw [sum_const] at bound
  exact bound

def crowded (s : ℕ) (A : Finset (ℕ × Word h)) :=
  univ.filter fun y => s ≤ 4 * (lost A y).card

theorem load (s : ℕ) (A : Finset (ℕ × Word h)) :
    (crowded s A).card * s ≤ 4 * (∑ y : Word h, (lost A y).card) := by
  have lower : ∑ _i ∈ crowded s A, s ≤ ∑ y ∈ crowded s A, 4 * (lost A y).card :=
    sum_le_sum fun i hi => (mem_filter.mp hi).2
  rw [sum_const, ← mul_sum] at lower
  exact le_trans lower (Nat.mul_le_mul_left 4
    (sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ => Nat.zero_le _)))

/-- Sufficient even if every path through each failed tail is lost. -/
def avoid (bad : Finset (ℕ × Word h)) (broken : Finset (Word h)) :=
  (range (h+1) ×ˢ broken) ∪ bad

theorem persist (s B : ℕ) (pos : 0 < s)
    (scale : 256 * B * (h+1) * Fintype.card (Word h) ≤ s^2)
    (bad : Finset (ℕ × Word h)) (few : bad.card ≤ B)
    (broken : Finset (Word h) → Finset (Word h)) (rise : Monotone broken)
    (sampler : ∀ S, 4*S.card ≤ s → (broken S).card ≤ 3*B) :
    ∃ S, 4*S.card ≤ s ∧ crowded s (avoid bad (broken S)) = S ∧
      ∀ y ∉ S, (S ∪ lost (avoid bad (broken S)) y).card < s := by
  let failed := fun S => avoid bad (broken S)
  have mono : Monotone failed := by
    intro S T incl e he
    rcases mem_union.mp he with hab | outside
    · obtain ⟨lev, hv⟩ := mem_product.mp hab
      exact mem_union_left _ (mem_product.mpr ⟨lev, rise incl hv⟩)
    · exact mem_union_right _ outside
  refine JointPaths.reliable s (fun S => lost (failed S))
    (fun S => crowded s (failed S)) ?_ ?_ ?_
  · intro S T incl y hy
    have sub : lost (failed S) y ⊆ lost (failed T) y := by
      intro x hx
      obtain ⟨a, ha, throughA⟩ := mem_biUnion.mp hx
      exact mem_biUnion.mpr ⟨a, mono incl ha, throughA⟩
    exact mem_filter.mpr ⟨mem_univ _, le_trans (mem_filter.mp hy).2
      (Nat.mul_le_mul_left _ (card_le_card sub))⟩
  · intro S size
    have cap : (failed S).card ≤ 3*B*(h+1)+B := by
      refine le_trans (card_union_le _ _) (Nat.add_le_add ?_ few)
      rw [card_product, card_range, Nat.mul_comm]
      exact Nat.mul_le_mul_right _ (sampler S size)
    have routes := le_trans (marked (failed S))
      (Nat.mul_le_mul_right (Fintype.card (Word h)) cap)
    have bound := JointPaths.exposure s B _ h _ _ pos scale (load s (failed S)) routes
    dsimp
    omega
  · intro S y hy
    exact lt_of_not_ge (fun hmem => hy (mem_filter.mpr ⟨mem_univ _, hmem⟩))

#print axioms congestion
#print axioms marked
#print axioms load
#print axioms persist
end Traffic
