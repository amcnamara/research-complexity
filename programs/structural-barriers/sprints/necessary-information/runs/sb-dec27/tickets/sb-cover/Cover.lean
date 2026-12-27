import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

/-! Count a fractional rectangle cover with a common denominator.
For each row take all colorings with 2d colors and each color class.
The column side ignores the comparison table. -/

namespace ExclusionCover

open Finset

abbrev Paint (n d : ℕ) := Fin n → Fin (2*d)
abbrev Index (t n d : ℕ) := Fin t × Paint n d × Fin (2*d)

variable {t n d : ℕ}

def left (a : Index t n d) (x : Fin t → Fin n) := a.2.1 (x a.1) = a.2.2

def right (a : Index t n d) (v : Fin t) (S : Finset (Fin n)) :=
  v = a.1 ∧ ∀ j ∈ S, a.2.1 j ≠ a.2.2

theorem complete (a : Index t n d) (x : Fin t → Fin n) (v : Fin t)
    (S : Finset (Fin n)) (l : left a x) (r : right a v S) : x v ∉ S := by
  obtain ⟨rfl, outside⟩ := r
  exact fun inside => outside _ inside l

/-- Each indexed rectangle has weight two divided by the number of paints. -/
theorem total (t n d : ℕ) (hd : 0 < d) :
    0 < Fintype.card (Paint n d) ∧
    2 * Fintype.card (Index t n d) = 4 * t * d * Fintype.card (Paint n d) := by
  constructor
  · rw [Fintype.card_fun, Fintype.card_fin]
    exact Nat.pow_pos (by omega)
  · simp only [Index, Fintype.card_prod, Fintype.card_fin]
    ring

private def clash (d : ℕ) (i j : Fin n) : Finset (Paint n d) :=
  univ.filter fun h => h j = h i

/-- On a collision at distinct positions, forgetting one color loses no information. -/
private theorem clash_bound (d : ℕ) (i j : Fin n) (ne : j ≠ i) :
    #(clash d i j) ≤ (2*d)^(n-1) := by
  let drop : ↥(clash d i j) → (↥({i}ᶜ : Finset (Fin n)) → Fin (2*d)) :=
    fun h k => h.val k.val
  have inj : Function.Injective drop := by
    intro a b e
    apply Subtype.ext
    funext k
    have away (l : Fin n) (hl : l ≠ i) : a.val l = b.val l :=
      congrFun e ⟨l, by simpa using hl⟩
    by_cases h : k = i
    · subst k
      exact (mem_filter.mp a.property).2.symm.trans
        ((away j ne).trans (mem_filter.mp b.property).2)
    · exact away k h
  simpa only [Fintype.card_coe, Fintype.card_fun, Fintype.card_fin, card_compl,
    card_singleton] using Fintype.card_le_of_injective drop inj

open scoped Classical in
noncomputable def hits (d : ℕ) (x : Fin t → Fin n) (v : Fin t) (S : Finset (Fin n)) :
    Finset (Index t n d) := univ.filter fun a => left a x ∧ right a v S

/-- A legal supplier and question meet at least half as many rectangles
as there are paints. This checks each such pair, with no domain-size loss. -/
theorem coverage (x : Fin t → Fin n) (v : Fin t) (S : Finset (Fin n))
    (size : #S ≤ d) (ok : x v ∉ S) :
    Fintype.card (Paint n d) ≤ 2 * #(hits d x v S) := by
  classical
  let bad := S.biUnion (clash d (x v))
  have few : #bad ≤ d * (2*d)^(n-1) := by
    refine (card_biUnion_le_card_mul S (clash d (x v)) _ ?_).trans
      (Nat.mul_le_mul_right _ size)
    intro j hj
    exact clash_bound _ _ _ (fun e => ok (e ▸ hj))
  have many : #badᶜ ≤ #(hits d x v S) := by
    let paint : Paint n d → Index t n d := fun h => (v, h, h (x v))
    have inj : Function.Injective paint := fun _ _ e =>
      congrArg (fun a : Index t n d => a.2.1) e
    rw [← card_image_of_injective badᶜ inj]
    apply card_le_card
    intro a ha
    obtain ⟨h, hh, rfl⟩ := mem_image.mp ha
    refine mem_filter.mpr ⟨mem_univ _, rfl, rfl, ?_⟩
    intro j hj same
    exact (mem_compl.mp hh) (mem_biUnion.mpr
      ⟨j, hj, mem_filter.mpr ⟨mem_univ _, same⟩⟩)
  have eq : Fintype.card (Paint n d) = 2 * (d * (2*d)^(n-1)) := by
    have pos := (x v).isLt
    rw [Fintype.card_fun, Fintype.card_fin, Fintype.card_fin, ← Nat.mul_assoc,
      ← pow_succ', Nat.sub_add_cancel (by omega : 1 ≤ n)]
  have split := card_add_card_compl bad
  omega

#print axioms complete
#print axioms total
#print axioms coverage

end ExclusionCover
